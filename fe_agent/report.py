"""The observation handed back after a command.

level "full":  map, every unit with its stats, and options       (look, new chapter)
level "turn":  map, units without stats, and options             (a new turn)
level "brief": only what each unit that can still act may do     (after an action within the turn)
"""
import os
import queue
import tempfile
from concurrent.futures import ThreadPoolExecutor

from actions import HEALING, IDLE, ActionError, Game, runs
from fe import Emu, read_state, render

LORD_CLASSES = (1, 2, 3, 4)
SEIZABLE, VISITABLE = ("Gate", "Throne"), ("Village", "House")
RECOVERY_ITEMS = (0x6C, 0x6D)  # Vulnerary, Elixir
GOOD_GROUND = ("Forest", "Fort", "Gate", "Throne", "Pillar", "Mountain")

_forecasts = {}  # the server process lives as long as the AI plays; the same matchup gives the same forecast
_helpers = {}


def signature(u):
    return (u["name"], u["cls"], u["x"], u["y"], u["hp"], u["lv"], u["str"], u["skl"], u["spd"], u["deff"],
            u["lck"], u["status"], tuple((i["id"], i["uses"]) for i in u["items"]))


def helpers(game, count):
    """Extra emulators that work out forecasts side by side; they are kept for the next call."""
    rom = game.emu.rom_path
    pool = _helpers.setdefault(rom, [])
    pool[:] = [g for g in pool if g.emu.p.poll() is None]
    while len(pool) < count:
        pool.append(Game(Emu(rom, frameskip=1000), game.names))
    return pool[:count]


def run_forecasts(game, snapshot, jobs):
    """Fill the cache for jobs = {key: (attacker, target, weapon, tile)}: the game's own forecast, opened
    for real in a helper emulator, read, and rewound."""
    todo = [key for key in jobs if key not in _forecasts]
    if not todo:
        return
    free = queue.Queue()
    for g in helpers(game, min(len(todo), os.cpu_count() or 1, 8)):
        free.put(g)

    def one(key):
        attacker, target, weapon, tile = jobs[key]
        helper = free.get()
        try:
            helper.emu.cmd(f"load {snapshot}")
            _forecasts[key] = helper.attack(attacker, target, tile, weapon, preview=True)[1]
        except ActionError:
            _forecasts[key] = None  # e.g. a weapon this unit cannot wield
        finally:
            free.put(helper)

    with ThreadPoolExecutor(free.qsize()) as pool:
        list(pool.map(one, todo))


def strike(h):
    return f"{h['dmg']}{'x' + str(h['hits']) if h['hits'] > 1 else ''} hit{h['hit']}" + (f" crit{h['crit']}" if h["crit"] else "")


def incoming(game, s, u, threats, tile, skip=None, weapon=None):
    """(enemy tags that can reach the tile, the most they could take off u there)."""
    enemies = {o["tag"]: o for o in s["units"] if o["side"] == "enemy"}
    tags = [tag for tag, hit in threats.items() if tile in hit and tag != skip]
    if weapon:  # attacking equips it
        u = dict(u, items=sorted(u["items"], key=lambda i: i["name"] != weapon))
    return tags, sum(game.damage(enemies[t], u) for t in tags)


def warning(tags, total, u):
    text = f"{' '.join(tags)} (up to {total} damage"
    return text + (", CAN KILL YOU)" if total >= u["hp"] else ")")


def plan(game, s, u, tiles, threats):
    """Which forecasts to ask for: every enemy in reach, every weapon, from the best tile for it."""
    out = []
    for e in (o for o in s["units"] if o["side"] == "enemy"):
        dist = lambda t: abs(t[0] - e["x"]) + abs(t[1] - e["y"])
        foe = [r for r in map(game.weapon_range, e["items"]) if r]
        seen = set()
        for item in u["items"]:
            reach = game.weapon_range(item)
            spots = [t for t in tiles if reach and reach[0] <= dist(t) <= reach[1]]
            if not spots or item["name"] in seen:
                continue
            seen.add(item["name"])
            # no counter, then fewer enemies able to reach the tile, then terrain
            tile = min(spots, key=lambda t: (any(lo <= dist(t) <= hi for lo, hi in foe),
                                             sum(t in hit for hit in threats.values()),
                                             s["terrain_kinds"][s["terrain"][t[1]][t[0]]] not in GOOD_GROUND,
                                             abs(t[0] - u["x"]) + abs(t[1] - u["y"])))
            key = (signature(u), signature(e), item["name"], tile)
            out.append((key, e, item["name"], tile))
    return out


def attacks(game, s, u, planned, threats):
    """One line per enemy in reach, from the cached forecasts."""
    lines = {}
    for key, e, weapon, tile in planned:
        f = _forecasts.get(key)
        if f is None:
            continue
        exposed, total = incoming(game, s, u, threats, tile, skip=e["tag"], weapon=weapon)
        text = f"{weapon} from {tile[0]},{tile[1]}: {strike(f['attack'])}"
        if f["attack"]["dmg"] * f["attack"]["hits"] >= e["hp"]:
            text += " CAN KILL"
        text += f", back {strike(f['counter'])}" if f["counter"] else ", no counter"
        if exposed:
            text += f", then in reach of {warning(exposed, total, u)}"
        lines.setdefault((e["tag"], e["hp"]), []).append(text)
    return [f"attack {tag} (HP {hp}): " + " / ".join(texts) for (tag, hp), texts in lines.items()]


def open_tiles(game, s, u):
    taken = {(o["x"], o["y"]) for o in s["units"] if o["tag"] != u["tag"]}
    return sorted(game.movement(s, u) - taken, key=lambda t: (t[1], t[0]))


def options(game, s, u, tiles, planned, threats):
    """Lines describing what unit u could do this turn."""
    danger = {t for hit in threats.values() for t in hit}
    near = lambda o, lo, hi: [t for t in tiles if lo <= abs(t[0] - o["x"]) + abs(t[1] - o["y"]) <= hi]
    safest = lambda spots: min(spots, key=lambda t: (t in danger, abs(t[0] - u["x"]) + abs(t[1] - u["y"])))
    where = lambda t: f"{t[0]},{t[1]}"
    out = attacks(game, s, u, planned, threats)
    other = []
    for item in u["items"]:
        if item["id"] in HEALING:
            for o in s["units"]:
                if o["side"] != "enemy" and o["tag"] != u["tag"] and o["hp"] < o["max_hp"]:
                    spots = near(o, *game.staff_reach(u, item["id"]))
                    if spots:
                        other.append(f"staff {o['tag']} (HP {o['hp']}/{o['max_hp']}) from {where(safest(spots))}")
        if item["id"] in RECOVERY_ITEMS and u["hp"] < u["max_hp"]:
            other.append(f"use {item['name']}")
    kind = lambda t: s["terrain_kinds"][s["terrain"][t[1]][t[0]]]
    if u["class_id"] in LORD_CLASSES:
        other += [f"seize at {where(t)}" for t in tiles if kind(t) in SEIZABLE]
    other += [f"visit at {where(t)}" for t in tiles if kind(t) in VISITABLE]
    if u["carrying"]:
        other.append(f"drop {u['carrying']}")
    if other:
        out.append("also: " + "; ".join(dict.fromkeys(other)))
    deadly = {t for t in tiles if incoming(game, s, u, threats, t)[1] >= u["hp"]}
    out.append(f"move {runs(tiles, danger, deadly)}")
    here, total = incoming(game, s, u, threats, (u["x"], u["y"]))
    if here:
        out.append(f"IN DANGER where it stands: {warning(here, total, u)}")
    return out


def situation(game, level="full"):
    s = read_state(game.emu, game.names)
    if s is None:
        return ("STATUS: no map on screen (chapter cleared, game over, title or a menu). "
                "After clearing a chapter use next_chapter; otherwise take a screenshot.")
    waiting = s["phase"] == "player" and s["turn"] >= 1 and game.player_step() == IDLE
    out = ["STATUS: your turn, waiting for a command" if waiting else
           "STATUS: not waiting for a map command (a prompt or scene is up; take a screenshot)"]
    if level != "brief" or not waiting:
        out.append(render(s, stats=level == "full"))
    if not waiting:
        return "\n".join(out)
    todo = [u for u in s["units"] if u["side"] == "player" and not u["acted"]]
    out.append("Units that can still act (on move rows, ! marks tiles an enemy can attack next turn, !! tiles where those enemies together can kill):"
               if todo else "No unit can act; use end_turn.")
    threats = game.threats(s)
    snapshot = os.path.join(tempfile.mkdtemp(), "idle.ss")
    game.emu.cmd(f"save {snapshot}")
    try:
        tiles = {u["tag"]: open_tiles(game, s, u) for u in todo}
        planned = {u["tag"]: plan(game, s, u, tiles[u["tag"]], threats) for u in todo}
        run_forecasts(game, snapshot, {key: (u["tag"], e["tag"], weapon, tile) for u in todo
                                       for key, e, weapon, tile in planned[u["tag"]]})
        for u in todo:
            out.append(f"{u['tag']} {u['name']} @({u['x']},{u['y']}) HP {u['hp']}/{u['max_hp']}")
            out += ["  " + line for line in options(game, s, u, tiles[u["tag"]], planned[u["tag"]], threats)]
    finally:
        game.emu.cmd(f"load {snapshot}")
        os.remove(snapshot)
        os.rmdir(os.path.dirname(snapshot))
    return "\n".join(out)
