"""The observation handed back after every command: the board plus what each unit can still do."""
from actions import HEALING, IDLE
from fe import read_state, render

LORD_CLASSES = (1, 2, 3, 4)
SEIZABLE, VISITABLE = ("Gate", "Throne"), ("Village", "House")
RECOVERY_ITEMS = (0x6C, 0x6D)  # Vulnerary, Elixir


def tiles_text(tiles, limit=4):
    more = f" (+{len(tiles) - limit} more)" if len(tiles) > limit else ""
    return " ".join(f"{x},{y}" for x, y in tiles[:limit]) + more


def options(game, s, u, threats):
    """What unit u could do this turn, worked out from memory without touching the game."""
    taken = {(o["x"], o["y"]) for o in s["units"] if o["tag"] != u["tag"]}
    tiles = sorted(game.movement(s, u) - taken)
    danger = lambda t: sum(t in hit for hit in threats.values())
    tiles.sort(key=danger)  # safest tiles are listed first
    near = lambda o, lo, hi: [t for t in tiles if lo <= abs(t[0] - o["x"]) + abs(t[1] - o["y"]) <= hi]
    out = []
    ranges = [r for r in (game.weapon_range(i["name"]) for i in u["items"]) if r]
    for e in (o for o in s["units"] if o["side"] == "enemy"):
        spots = [t for t in tiles if any(lo <= abs(t[0] - e["x"]) + abs(t[1] - e["y"]) <= hi for lo, hi in ranges)]
        if spots:
            out.append(f"attack {e['tag']} from {tiles_text(spots)}")
    for i in u["items"]:
        if i["id"] in HEALING:
            for o in s["units"]:
                if o["side"] != "enemy" and o["tag"] != u["tag"] and o["hp"] < o["max_hp"]:
                    spots = near(o, *game.staff_reach(u, i["id"]))
                    if spots:
                        out.append(f"staff {i['name']} on {o['tag']} from {tiles_text(spots)}")
        if i["id"] in RECOVERY_ITEMS and u["hp"] < u["max_hp"]:
            out.append(f"use {i['name']}")
    kind = lambda t: s["terrain_kinds"][s["terrain"][t[1]][t[0]]]
    if u["class_id"] in LORD_CLASSES:
        out += [f"seize at {x},{y}" for x, y in tiles if kind((x, y)) in SEIZABLE]
    visits = [t for t in tiles if kind(t) in VISITABLE]
    if visits:
        out.append(f"visit at {tiles_text(visits)}")
    beside = [o["tag"] for o in s["units"] if o["side"] == "player" and o["tag"] != u["tag"] and near(o, 1, 1)]
    if beside:
        out.append("trade/rescue with " + " ".join(beside))
    if u["carrying"]:
        out.append(f"drop {u['carrying']}")
    here = [tag for tag, hit in threats.items() if (u["x"], u["y"]) in hit]
    safe = [t for t in tiles if not danger(t)]
    out.append(f"can move to {len(tiles)} tiles, safe ones: {tiles_text(safe, 8) or 'none'}")
    if here:
        out.append(f"IN DANGER where it stands: {' '.join(here)}")
    return out


def situation(game):
    s = read_state(game.emu, game.names)
    if s is None:
        return ("STATUS: no map on screen (chapter cleared, game over, title or a menu). "
                "Look at a screenshot before doing anything else.")
    waiting = s["phase"] == "player" and s["turn"] >= 1 and game.player_step() == IDLE
    out = ["STATUS: your turn, waiting for a command" if waiting else
           "STATUS: not waiting for a map command (a prompt or scene is up; look at a screenshot)"]
    if s["objective"]:
        out.append(f"Objective: {s['objective']}")
    out.append(render(s))
    if waiting:
        threats = game.threats(s)
        out.append("Units that can still act:")
        todo = [u for u in s["units"] if u["side"] == "player" and not u["acted"]]
        for u in todo:
            out.append(f"  {u['tag']} {u['name']}: " + "; ".join(options(game, s, u, threats)))
        if not todo:
            out.append("  none (use end)")
    return "\n".join(out)
