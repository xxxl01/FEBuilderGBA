#!/usr/bin/env python3
"""fe: play/observe Fire Emblem 8 (US) from the command line. Each call loads a savestate, acts, saves it."""
import argparse, json, os, re, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "zh_cli"))
import fegba  # ROM text decoder

from versions import PROFILES, R, TERRAIN_KINDS, use

KEYS = {k: 1 << i for i, k in enumerate("A B SELECT START RIGHT LEFT UP DOWN R L".split())}

ARMY_SIZES = {"player": 62, "enemy": 50, "npc": 20}
TBL_DIR = os.path.join(HERE, "..", "FEBuilderGBA", "bin", "Debug", "config", "translate")
UNIT_SIZE = 0x48
STATUS = {1: "poisoned", 2: "asleep", 3: "silenced", 4: "berserk"}
PHASES = {0x00: "player", 0x40: "npc", 0x80: "enemy"}
ACTED, DEAD, NOT_DEPLOYED, RESCUING, RESCUED = 2, 4, 8, 16, 32  # unit state bits


class Emu:
    def __init__(self, rom_path):
        self.rom_path = rom_path
        exe = os.path.join(HERE, "gbaserv")
        if not os.path.exists(exe):
            sys.exit("build first: gcc -O2 -o gbaserv gbaserv.c -lmgba")
        self.p = subprocess.Popen([exe, rom_path], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def cmd(self, line):
        self.p.stdin.write(line + "\n")
        self.p.stdin.flush()
        r = self.p.stdout.readline().strip()
        if not r.startswith("ok"):
            sys.exit(f"emulator: {r or 'died'} ({line})")
        return r[3:]

    def press(self, key, wait=20):
        self.cmd(f"key {KEYS[key]} 4 {wait}")

    def read(self, addr, n):
        return bytes.fromhex(self.cmd(f"read {addr:x} {n}"))

    def u16(self, a): return struct.unpack("<H", self.read(a, 2))[0]
    def u32(self, a): return struct.unpack("<I", self.read(a, 4))[0]


class Names:
    def __init__(self, rom_path):
        self.rom = fegba.Rom(rom_path)
        if self.rom.code not in PROFILES:
            sys.exit(f"unsupported ROM {self.rom.code}; supported: {', '.join(PROFILES)}")
        use(self.rom.code)
        self.decode = None
        if R.tbl:  # translated ROMs draw their own character set; FEBuilderGBA ships the code tables
            table = fegba.load_tbl_file(os.path.join(TBL_DIR, R.tbl))
            self.decode = {code: ch for ch, code in table.items()}
        self.items = self.rom.p32(R.item_table)
        self.terrains = self.rom.p32(R.terrain_names)

    def text(self, tid):
        b = self.rom.text_bytes(tid)
        return f"text:{tid:#x}" if b is None else self.chars(b)

    def chars(self, b):
        if self.decode is None:
            return re.sub(r"@[0-9A-F]{4}", "", fegba.bytes_to_str(b)).strip()
        out, i = [], 0
        while i < len(b):
            if b[i] >= 0x81 and i + 1 < len(b):
                pair = (b[i], b[i + 1])
                out.append(self.decode.get(pair) or bytes(pair).decode("shift_jis", "replace"))
                i += 2
            else:
                if b[i] >= 0x20:
                    out.append(chr(b[i]))
                i += 1
        return "".join(out).strip()

    def rom_name(self, ptr):  # character / class struct: u16 name text id at +0
        return self.text(self.rom.u16(ptr - 0x08000000))

    def item(self, iid): return self.text(self.rom.u16(self.items + iid * 36))
    def objective(self, chapter):
        if R.chapter_table is None:
            return None
        return self.text(self.rom.u16(self.rom.p32(R.chapter_table) + chapter * 148 + 0x88))

    def talks(self, chapter):
        """(speaker, listener) character numbers of the chapter's talk events."""
        rom = self.rom
        plist = rom.u8(rom.p32(R.chapter_table) + chapter * 148 + 116)
        entry = rom.p32(rom.p32(rom.p32(R.event_table) + plist * 4) + 4)
        out = []
        while rom.u32(entry):
            out.append((rom.u8(entry + 8), rom.u8(entry + 9)))
            entry += 16
        return out

    def terrain(self, tid):
        if not R.tbl:
            return self.text(self.rom.u16(self.terrains + tid * 2))
        at = self.rom.p32(self.terrains + tid * 4)  # Japanese-based ROMs keep plain strings here
        return self.chars(bytes(self.rom.d[at:self.rom.d.index(0, at)]))


def read_rows(emu, addr, w, h):
    table = emu.u32(addr)
    return [list(emu.read(emu.u32(table + 4 * y), w)) for y in range(h)]


def read_units(emu, names):
    units = []
    for side, base in (("player", R.players), ("enemy", R.enemies), ("npc", R.npcs)):
        count = ARMY_SIZES[side]
        data = emu.read(base, count * UNIT_SIZE)
        for i in range(count):
            u = data[i * UNIT_SIZE:(i + 1) * UNIT_SIZE]
            char, cls, state = struct.unpack_from("<II4xI", u, 0)
            if not char or state & (DEAD | NOT_DEPLOYED):
                continue
            items = [(x & 0xFF, x >> 8) for x in struct.unpack_from("<5H", u, 0x1E)]
            units.append(dict(
                side=side, name=names.rom_name(char), cls=names.rom_name(cls), class_id=names.rom.u8(cls - 0x08000000 + 4),
                x=struct.unpack_from("b", u, 0x10)[0], y=struct.unpack_from("b", u, 0x11)[0],
                lv=u[8], exp=u[9], hp=u[0x13], max_hp=u[0x12],
                str=u[0x14], skl=u[0x15], spd=u[0x16], deff=u[0x17], res=u[0x18], lck=u[0x19],
                items=[dict(id=i_, name=names.item(i_), uses=n) for i_, n in items if i_],
                mov=names.rom.u8(cls - 0x08000000 + 0x12) + u[0x1D],
                ranks=list(u[0x28:0x30]),
                con=names.rom.u8(cls - 0x08000000 + 0x11) + names.rom.u8(char - 0x08000000 + 0x13) + struct.unpack_from("b", u, 0x1A)[0], cost_ptr=names.rom.u32(cls - 0x08000000 + 0x38),
                acted=bool(state & ACTED), rescued=bool(state & RESCUED), id=u[0x0B],
                tag=side[0].upper() + str(u[0x0B] & 0x3F),  # the slot: a later reinforcement can reuse it
                boss=bool(names.rom.u32(char - 0x08000000 + 0x28) & 0x8000),
                pid=names.rom.u8(char - 0x08000000 + 4),
                carried_id=u[0x1B] if state & RESCUING else 0, status=STATUS.get(u[0x30] & 15)))
    return units


def read_state(emu, names):
    w, h = struct.unpack("<HH", emu.read(R.map_size, 4))
    if not (0 < w <= 64 and 0 < h <= 64) or not 0x02000000 <= emu.u32(R.map_terrain) < 0x02040000:
        return None  # no map loaded
    from actions import Game
    if not Game(emu, names).map_open():
        return None  # title screen etc.: RAM still holds the last map
    play = emu.read(R.play_st, 0x14)
    terrain = read_rows(emu, R.map_terrain, w, h)
    everyone = read_units(emu, names)
    for u in everyone:
        u["carrying"] = next((o["name"] for o in everyone if o["id"] == u["carried_id"]), None)
    units = [u for u in everyone if not u["rescued"] and u["x"] >= 0]  # HIDDEN is also set on the selected unit
    if play[0x0D]:  # fog of war: only report what the player can see
        fog = read_rows(emu, R.map_fog, w, h)
        units = [u for u in units if u["side"] == "player" or fog[u["y"]][u["x"]]]
    return dict(chapter=play[0x0E], objective=names.objective(play[0x0E]), turn=struct.unpack_from("<H", play, 0x10)[0], phase=PHASES.get(play[0x0F], hex(play[0x0F])),
                fog=bool(play[0x0D]), width=w, height=h,
                cursor=list(struct.unpack("<hh", emu.read(R.cursor, 4))),
                terrain=terrain, terrain_kinds={t: TERRAIN_KINDS.get(t, "") for t in sorted({c for r in terrain for c in r})},
                terrain_names={t: names.terrain(t) if any(c.isalnum() for c in names.terrain(t)) else "无" for t in sorted({c for r in terrain for c in r})},
                units=units)


# one map character per terrain name; anything not listed is shown as '?'
SYMBOLS = {"Plains": ".", "Road": "=", "Forest": "T", "Thicket": "%", "Mountain": "^", "Peak": "M",
           "River": "~", "Sea": "W", "Lake": "w", "Bridge": "H", "Fort": "F", "Gate": "G", "Throne": "K",
           "Village": "V", "House": "h", "Armory": "a", "Vendor": "v", "Wall": "#", "Cliff": "X",
           "Floor": "_", "Closed": "x", "EmptyChest": "c", "Ruins": "r", "None": "-", "Pillar": "I", "Door": "D", "Stairs": "S", "Sand": ",", "Desert": ":", "Chest": "C"}


def objective_line(s):
    parts = [s["objective"]] if s["objective"] else []
    spots = [f"{x},{y}" for y, row in enumerate(s["terrain"]) for x, t in enumerate(row)
             if s["terrain_kinds"][t] in ("Gate", "Throne")]
    if spots:
        parts.append(f"seize tile: {' '.join(spots)}")
    bosses = [f"{u['tag']} @({u['x']},{u['y']})" for u in s["units"] if u["boss"] and u["side"] == "enemy"]
    if bosses:
        parts.append(f"boss: {' '.join(bosses)}")
    return "Objective: " + (" | ".join(parts) or "unknown")


def unit_line(s, u, stats):
    items = ", ".join(f"{i['name']}({i['uses']})" for i in u["items"]) or "-"
    flags = ((" [boss]" if u["boss"] and u["side"] == "enemy" else "") + (f" [{u['status']}]" if u["status"] else "")
             + (f" [carrying {u['carrying']}]" if u["carrying"] else "") + (" [acted]" if u["acted"] else ""))
    detail = (f" Lv{u['lv']} Str{u['str']} Skl{u['skl']} Spd{u['spd']} Def{u['deff']} Res{u['res']} Lck{u['lck']} "
              f"Con{u['con']} Mov{u['mov']}" if stats else "")
    return (f"{u['tag']:<4}{u['name']} ({u['cls']}) @({u['x']},{u['y']}) on "
            f"{s['terrain_names'][s['terrain'][u['y']][u['x']]]} HP {u['hp']}/{u['max_hp']}{detail} | {items}{flags}")


def weapon_table(names, units):
    """The printed numbers of every weapon on the field, for the player's own arithmetic."""
    out, seen = [], set()
    for u in units:
        for item in u["items"]:
            at = names.items + item["id"] * 36
            enc = names.rom.u8(at + 0x19)
            if item["id"] in seen or not names.rom.u32(at + 8) & 1:  # IA_WEAPON
                continue
            seen.add(item["id"])
            might, hit, weight, crit = (names.rom.u8(at + o) for o in (0x15, 0x16, 0x17, 0x18))
            lo, hi = enc >> 4, enc & 15
            out.append(f"{item['name']} Mt{might} Hit{hit} Crit{crit} Wt{weight} Rng{lo if lo == hi else f'{lo}-{hi}'}"
                       + (" (effective vs some classes)" if names.rom.u32(at + 0x10) else ""))
    return "Weapons: " + "; ".join(out)


def render(s, stats=True, names=None):
    tags = {}
    for u in s["units"]:
        tags[(u["x"], u["y"])] = u["tag"]
    out = [f"Chapter {s['chapter']} | Turn {s['turn']} | {s['phase']} phase | "
           f"map {s['width']}x{s['height']}{' | fog' if s['fog'] else ''}", objective_line(s)]
    if s["turn"] == 0:
        out.append("(turn 0: opening cutscene, units are scripted actors)")
    out.append("    " + "".join(f"{x:<3}" for x in range(s["width"])))
    used = {}
    for y, row in enumerate(s["terrain"]):
        cells = []
        for x, t in enumerate(row):
            name = s["terrain_names"][t]
            sym = SYMBOLS.get(s["terrain_kinds"][t], "?")
            used.setdefault(sym, set()).add(name)
            cells.append(tags.get((x, y), sym).ljust(3))
        out.append(f"{y:>3} " + "".join(cells).rstrip())
    out.append("Terrain: " + "  ".join(f"{k}={'/'.join(sorted(v))}" for k, v in used.items()))
    out += [unit_line(s, u, stats) for u in s["units"]]
    if stats and names:
        out.append(weapon_table(names, s["units"]))
    return "\n".join(out)


def tile(text):
    x, y = text.split(",")
    return int(x), int(y)


def act(a, game):
    """Run a semantic command. Returns True if the game advanced and the session should be saved."""
    from actions import changes, runs
    game.then = getattr(a, "then", None)
    game.send = getattr(a, "send", None)
    if a.command == "range":
        u, tiles, targets, threats, heals = game.range(a.unit)
        danger = {t for hit in threats.values() for t in hit}
        print(f"{u['tag']} {u['name']} at ({u['x']},{u['y']}) can move to (! = an enemy can attack it next turn): "
              + runs(tiles, danger))
        for tag, spots in targets.items():
            print(f"can attack {tag} from: {runs(spots, danger)}")
        for (staff, tag), spots in heals.items():
            print(f"can use {staff} on {tag} from: {runs(spots, danger)}")
        for tag, hit in threats.items():
            inside = [t for t in tiles if t in hit]
            if inside:
                print(f"  {tag} can attack: {runs(inside)}")
        return False
    if not (a.command == "attack" and a.preview):
        game.configure()
    if a.command == "attack":
        before, f = game.attack(a.unit, a.target, a.source, a.weapon, a.preview)
        line = lambda h: f"{h['dmg']} dmg x{h['hits']}, hit {h['hit']}%, crit {h['crit']}%"
        if a.preview:
            print(f"{f['attacker']} -> {f['target']} with {f['weapon']} from {tuple(f['source'])}: {line(f['attack'])}")
            print("counter: " + (line(f["counter"]) if f["counter"] else "none"))
            return False
        print(f"{f['attacker']} attacked {f['target']} with {f['weapon']} from {tuple(f['source'])}")
    elif a.command == "seize":
        before = game.seize(a.unit, a.at)
        print("seized: chapter cleared" if not game.map_open() else "seized (the map is still running; check `state`)")
    elif a.command == "use":
        before = game.use(a.unit, a.item, a.at)
    elif a.command in ("visit", "chest", "door"):
        before = game.at_place(a.command.title(), a.unit, a.at)
    elif a.command in ("talk", "rescue"):
        before = game.interact(a.command.title(), a.unit, a.target, a.source)
    elif a.command == "drop":
        before = game.drop(a.unit, a.dest, a.source)
    elif a.command == "staff":
        before = game.staff(a.unit, a.target, a.staff, a.source, a.to, a.item)
    elif a.command == "trade":
        before = game.trade(a.unit, a.target, a.give, a.take, a.source)
    elif a.command == "end":
        before = game.end_turn()
    else:
        before = game.wait(a.unit, a.dest if a.command == "move" else None)
    for line in game.battle_report():
        print(line)
    print("\n".join(changes(before, read_state(game.emu, game.names))))
    return True


def build_parser():
    ap = argparse.ArgumentParser(prog="fe", description=__doc__)
    ap.add_argument("--rom", default=os.environ.get("FE_ROM") or os.path.join(HERE, "..", "zh_cli", "roms", "FE8U.gba"))
    ap.add_argument("--session", help="savestate file (default: one per game)")
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("new", help="power on, start a new game, stop early in the opening")
    p.add_argument("--mode", choices=["easy", "normal", "hard"], default="normal", help="easy forces the tutorial")
    sub.add_parser("skip", help="skip cutscenes until the first player turn of the chapter")
    sub.add_parser("next", help="from the world map, march to the next battle")
    p = sub.add_parser("state", help="print map and units")
    p.add_argument("--json", action="store_true")
    p = sub.add_parser("press", help="press keys in order: " + " ".join(KEYS))
    p.add_argument("keys", nargs="+", type=str.upper, choices=list(KEYS))
    p.add_argument("--wait", type=int, default=20, help="frames to run after each key (60 = 1s)")
    p = sub.add_parser("range", help="where a unit can move and which enemies it can reach")
    p.add_argument("unit")
    p = sub.add_parser("move", help="move a unit and end its action (Wait)")
    p.add_argument("unit")
    p.add_argument("dest", type=tile, metavar="X,Y")
    p = sub.add_parser("wait", help="end a unit's action where it stands")
    p.add_argument("unit")
    p = sub.add_parser("seize", help="move a lord onto the gate/throne and seize it")
    p.add_argument("unit")
    p.add_argument("--at", type=tile, metavar="X,Y")
    p = sub.add_parser("use", help="use an item from the unit's inventory (e.g. Vulnerary)")
    p.add_argument("unit")
    p.add_argument("item")
    p.add_argument("--at", type=tile, metavar="X,Y", help="move here first")
    p = sub.add_parser("attack", help="move next to an enemy and attack it")
    p.add_argument("unit")
    p.add_argument("target")
    p.add_argument("--from", dest="source", type=tile, metavar="X,Y", help="tile to attack from")
    p.add_argument("--weapon")
    p.add_argument("--preview", action="store_true", help="show the game's battle forecast, change nothing")
    for cmd, text in [("visit", "visit a village or house"), ("chest", "open a chest"), ("door", "open a door")]:
        p = sub.add_parser(cmd, help=text)
        p.add_argument("unit")
        p.add_argument("--at", type=tile, metavar="X,Y")
    for cmd, text in [("talk", "talk to an adjacent unit"), ("rescue", "pick up an adjacent ally")]:
        p = sub.add_parser(cmd, help=text)
        p.add_argument("unit")
        p.add_argument("target")
        p.add_argument("--from", dest="source", type=tile, metavar="X,Y")
    p = sub.add_parser("drop", help="put a carried unit down on a tile")
    p.add_argument("unit")
    p.add_argument("dest", type=tile, metavar="X,Y")
    p.add_argument("--from", dest="source", type=tile, metavar="X,Y")
    p = sub.add_parser("staff", help="use a staff")
    p.add_argument("unit")
    p.add_argument("target", nargs="?", help="unit (or door tile X,Y for Unlock); none for Fortify and Torch")
    p.add_argument("--staff")
    p.add_argument("--to", type=tile, metavar="X,Y", help="destination for Warp, spot to light for Torch")
    p.add_argument("--item", help="item to repair with Hammerne")
    p.add_argument("--from", dest="source", type=tile, metavar="X,Y")
    p = sub.add_parser("trade", help="swap items with an adjacent ally (ends the action)")
    p.add_argument("unit")
    p.add_argument("target")
    p.add_argument("--give", action="append", default=[], metavar="ITEM")
    p.add_argument("--take", action="append", default=[], metavar="ITEM")
    p.add_argument("--from", dest="source", type=tile, metavar="X,Y")
    for cmd in ("use", "visit", "chest", "door", "talk", "rescue", "drop", "trade"):
        sub.choices[cmd].add_argument("--then", type=tile, metavar="X,Y",
                                      help="mounted units: move here with the movement left afterwards")
    for cmd in ("chest", "visit"):
        sub.choices[cmd].add_argument("--send", metavar="ITEM",
                                      help="if the inventory is full, send this to the convoy instead of the new item")
    sub.add_parser("end", help="end your turn and play until your next one")
    p = sub.add_parser("run", help="let the game run")
    p.add_argument("frames", type=int)
    p = sub.add_parser("shot", help="save a PNG screenshot (fallback for screens state can't describe)")
    p.add_argument("path")
    return ap


def session_path(a, names):
    return a.session or os.path.join(HERE, "session.ss" if names.rom.code == "BE8E" else f"session-{names.rom.code}.ss")


def skip_scenes(game):
    from actions import ActionError
    emu, names = game.emu, game.names
    for _ in range(60):
        st = read_state(emu, names)
        if st and st["turn"] >= 1 and st["phase"] == "player":
            break
        emu.press("START", 200)
        emu.press("A", 100)
    else:
        print("still not at a player turn")
        return
    if game.settle(60 * 60):
        try:
            game.configure()
        except ActionError as err:
            print(f"note: {err}")


def travel(game):
    """From the world map, march to the next battle: L jumps the cursor to the destination, A goes there."""
    emu = game.emu
    emu.cmd("run 600")
    emu.press("L", 90)
    emu.press("A", 120)
    for _ in range(60):
        st = read_state(emu, game.names)
        if st and st["turn"] >= 1 and st["phase"] == "player":
            skip_scenes(game)
            return True
        emu.press("START", 200)
        emu.press("A", 100)
    return False


SEMANTIC = ("range", "move", "wait", "attack", "seize", "use", "end",
            "visit", "chest", "door", "talk", "rescue", "drop", "staff", "trade")


def execute(a, emu, names):
    """Run one parsed command on the session savestate. Progress is saved only if the command succeeds."""
    from actions import Game
    from report import situation
    game = Game(emu, names)
    session = session_path(a, names)
    if a.command == "new":
        emu.cmd("run 500")
        for key, wait in R.to_modes:
            emu.press(key, wait)
        for _ in range({"easy": 0, "normal": 1, "hard": 2}[a.mode]):
            emu.press("DOWN", 20)
        emu.press("A", 120)  # mode
        emu.press("A", 200)  # save slot
    else:
        if not os.path.exists(session):
            sys.exit("no session: start a new game first")
        emu.cmd(f"load {session}")

    save = a.command in ("new", "press", "skip", "run", "next")
    level = "full" if a.command in ("new", "skip", "next") else "turn"
    before = read_state(emu, names) if a.command in SEMANTIC else None
    if a.command in SEMANTIC:
        save = act(a, game)
        after = read_state(emu, names)
        if before and after and after["chapter"] == before["chapter"]:
            level = "brief" if after["turn"] == before["turn"] else "turn"
        else:
            level = "full"
    elif a.command == "press":
        for k in a.keys:
            emu.press(k, a.wait)
    elif a.command in ("new", "skip"):
        skip_scenes(game)
    elif a.command == "next":
        from actions import ActionError
        if read_state(emu, names):
            raise ActionError("a map is still in progress")
        save = travel(game)
        if not save:
            raise ActionError("could not reach a next battle from this screen; look at a screenshot")
    elif a.command == "run":
        emu.cmd(f"run {a.frames}")
    elif a.command == "shot":
        from PIL import Image
        emu.cmd("run 2")  # the frame buffer is not part of a savestate; render before grabbing (not saved)
        emu.cmd(f"shot {a.path}.ppm")
        Image.open(a.path + ".ppm").resize((480, 320), 0).save(a.path, "PNG")
        os.remove(a.path + ".ppm")
    elif a.command == "state":
        s = read_state(emu, names)
        if a.json:
            print(json.dumps(s))
        else:
            print(situation(game))

    if save:
        emu.cmd(f"save {session}")
    if a.command in SEMANTIC + ("new", "skip", "press", "run", "next") and save:
        print()
        print(situation(game, level))  # what things look like now, so no separate look is needed


def main():
    a = build_parser().parse_args()
    names = Names(a.rom)
    from actions import ActionError
    try:
        execute(a, Emu(a.rom), names)
    except ActionError as err:
        sys.exit(f"error: {err} (nothing changed)")


if __name__ == "__main__":
    main()
