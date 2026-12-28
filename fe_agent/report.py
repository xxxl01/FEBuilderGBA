"""The observation handed back after a command.

level "full":  map, every unit with its stats, and options       (look, new chapter)
level "turn":  map, units without stats, and options             (a new turn)
level "brief": only what each unit that can still act may do     (after an action within the turn)
"""
from actions import HEALING, IDLE, runs
from fe import read_state, render

LORD_CLASSES = (1, 2, 3, 4)
SEIZABLE, VISITABLE = ("Gate", "Throne"), ("Village", "House")
RECOVERY_ITEMS = (0x6C, 0x6D)  # Vulnerary, Elixir

def reached_by(threats, tile, skip=None):
    return [tag for tag, hit in threats.items() if tile in hit and tag != skip]


def attacks(game, s, u, tiles, threats):
    """One line per enemy and set of weapons: every tile to strike it from. Who else reaches a tile is
    listed with it; working out how the fight would go is left to the player."""
    out = []
    for e in (o for o in s["units"] if o["side"] == "enemy"):
        by_tiles = {}
        for item in u["items"]:
            reach = game.can_wield(u, item) and game.weapon_range(item)
            spots = tuple(t for t in tiles if reach and reach[0] <= abs(t[0] - e["x"]) + abs(t[1] - e["y"]) <= reach[1])
            if spots and item["name"] not in by_tiles.setdefault(spots, []):
                by_tiles[spots].append(item["name"])
        for spots, names in by_tiles.items():
            if not names:
                continue
            where = []
            for t in spots:
                others = reached_by(threats, t, skip=e["tag"])
                where.append(f"{t[0]},{t[1]}" + (f"({' '.join(others)})" if others else ""))
            out.append(f"attack {e['tag']} (HP {e['hp']}) with {'/'.join(names)} from {' '.join(where)}")
    return out


def open_tiles(game, s, u):
    taken = {(o["x"], o["y"]) for o in s["units"] if o["tag"] != u["tag"]}
    return sorted(game.movement(s, u) - taken, key=lambda t: (t[1], t[0]))


def options(game, s, u, tiles, threats):
    """Lines describing what unit u could do this turn."""
    danger = {t for hit in threats.values() for t in hit}
    near = lambda o, lo, hi: [t for t in tiles if lo <= abs(t[0] - o["x"]) + abs(t[1] - o["y"]) <= hi]
    safest = lambda spots: min(spots, key=lambda t: (t in danger, abs(t[0] - u["x"]) + abs(t[1] - u["y"])))
    where = lambda t: f"{t[0]},{t[1]}"
    out = attacks(game, s, u, tiles, threats)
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
    here = reached_by(threats, (u["x"], u["y"]))
    if here:
        out.append(f"in reach of {' '.join(here)} where it stands")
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
        out.append(render(s, stats=level == "full", names=game.names))
    if not waiting:
        return "\n".join(out)
    todo = [u for u in s["units"] if u["side"] == "player" and not u["acted"]]
    out.append("Units that can still act (on move rows, ! marks tiles an enemy can attack next turn; "
               "(E2 E5) after an attack tile: those enemies also reach it):"
               if todo else "No unit can act; use end_turn.")
    threats = game.threats(s)
    for u in todo:
        out.append(f"{u['tag']} {u['name']} @({u['x']},{u['y']}) HP {u['hp']}/{u['max_hp']}")
        out += ["  " + line for line in options(game, s, u, open_tiles(game, s, u), threats)]
    return "\n".join(out)
