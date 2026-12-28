"""The observation handed back after a command.

level "full":  map, every unit with its stats, and options       (look, new chapter)
level "turn":  map, units without stats, and options             (a new turn)
level "brief": only what each unit that can still act may do     (after an action within the turn)
"""
import os
import tempfile

from actions import HEALING, IDLE, ActionError, runs
from fe import read_state, render

LORD_CLASSES = (1, 2, 3, 4)
SEIZABLE, VISITABLE = ("Gate", "Throne"), ("Village", "House")
RECOVERY_ITEMS = (0x6C, 0x6D)  # Vulnerary, Elixir
GOOD_GROUND = ("Forest", "Fort", "Gate", "Throne", "Pillar", "Mountain")

_forecasts = {}  # the server process lives as long as the AI plays; the same matchup gives the same forecast


def signature(u):
    return (u["name"], u["cls"], u["x"], u["y"], u["hp"], u["lv"], u["str"], u["skl"], u["spd"], u["deff"],
            u["lck"], u["status"], tuple((i["id"], i["uses"]) for i in u["items"]))


def forecast(game, snapshot, u, e, weapon, tile):
    """The game's own forecast: open it for real, read it, and rewind."""
    key = (signature(u), signature(e), weapon, tile)
    if key not in _forecasts:
        try:
            _forecasts[key] = game.attack(u["tag"], e["tag"], tile, weapon, preview=True)[1]
        except ActionError:
            _forecasts[key] = None  # e.g. a weapon this unit cannot wield
        finally:
            game.emu.cmd(f"load {snapshot}")
    return _forecasts[key]


def strike(h):
    return f"{h['dmg']}{'x' + str(h['hits']) if h['hits'] > 1 else ''} hit{h['hit']}" + (f" crit{h['crit']}" if h["crit"] else "")


def attacks(game, s, snapshot, u, tiles, threats):
    """One line per enemy in reach: every weapon, from the best tile for it."""
    out = []
    for e in (o for o in s["units"] if o["side"] == "enemy"):
        dist = lambda t: abs(t[0] - e["x"]) + abs(t[1] - e["y"])
        foe = [r for r in map(game.weapon_range, e["items"]) if r]
        options = {}
        for item in u["items"]:
            reach = game.weapon_range(item)
            spots = [t for t in tiles if reach and reach[0] <= dist(t) <= reach[1]]
            if not spots or item["name"] in options:
                continue
            # no counter, then fewer enemies able to reach the tile, then terrain
            tile = min(spots, key=lambda t: (any(lo <= dist(t) <= hi for lo, hi in foe),
                                             sum(t in hit for hit in threats.values()),
                                             s["terrain_kinds"][s["terrain"][t[1]][t[0]]] not in GOOD_GROUND,
                                             abs(t[0] - u["x"]) + abs(t[1] - u["y"])))
            f = forecast(game, snapshot, u, e, item["name"], tile)
            if f is None:
                continue
            exposed = [tag for tag, hit in threats.items() if tile in hit and tag != e["tag"]]
            text = f"{item['name']} from {tile[0]},{tile[1]}: {strike(f['attack'])}"
            if f["attack"]["dmg"] * f["attack"]["hits"] >= e["hp"]:
                text += " CAN KILL"
            text += f", back {strike(f['counter'])}" if f["counter"] else ", no counter"
            if exposed:
                text += f", then in reach of {' '.join(exposed)}"
            options[item["name"]] = text
        if options:
            out.append(f"attack {e['tag']} (HP {e['hp']}): " + " / ".join(options.values()))
    return out


def options(game, s, snapshot, u, threats):
    """Lines describing what unit u could do this turn."""
    taken = {(o["x"], o["y"]) for o in s["units"] if o["tag"] != u["tag"]}
    tiles = sorted(game.movement(s, u) - taken, key=lambda t: (t[1], t[0]))
    danger = {t for hit in threats.values() for t in hit}
    near = lambda o, lo, hi: [t for t in tiles if lo <= abs(t[0] - o["x"]) + abs(t[1] - o["y"]) <= hi]
    safest = lambda spots: min(spots, key=lambda t: (t in danger, abs(t[0] - u["x"]) + abs(t[1] - u["y"])))
    where = lambda t: f"{t[0]},{t[1]}"
    out = attacks(game, s, snapshot, u, tiles, threats)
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
    out.append(f"move {runs(tiles, danger)}")
    here = [tag for tag, hit in threats.items() if (u["x"], u["y"]) in hit]
    if here:
        out.append(f"IN DANGER where it stands: {' '.join(here)}")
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
    out.append("Units that can still act (on move rows, ! marks tiles an enemy can attack next turn):"
               if todo else "No unit can act; use end_turn.")
    threats = game.threats(s)
    snapshot = os.path.join(tempfile.mkdtemp(), "idle.ss")
    game.emu.cmd(f"save {snapshot}")
    try:
        for u in todo:
            out.append(f"{u['tag']} {u['name']} @({u['x']},{u['y']}) HP {u['hp']}/{u['max_hp']}")
            out += ["  " + line for line in options(game, s, snapshot, u, threats)]
    finally:
        game.emu.cmd(f"load {snapshot}")
        os.remove(snapshot)
        os.rmdir(os.path.dirname(snapshot))
    return "\n".join(out)
