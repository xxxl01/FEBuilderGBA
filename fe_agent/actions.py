"""Semantic actions (move / attack / wait / end turn) driven purely by key presses, verified against RAM.

Nothing here writes game memory. The caller saves the savestate only when an action returns normally,
so a failed step (ActionError) leaves the game exactly as it was.
"""
import struct

from fe import CURSOR, MAP_SIZE, read_rows, read_state

PROC_POOL, PROC_SIZE, PROC_COUNT = 0x02024E68, 0x6C, 64
MAP_MOVEMENT = 0x0202E4E0                       # u8** rows, valid while a unit is selected; 0xFF = unreachable
CONFIG_ANIMATION = 0x0202BCF0 + 0x42          # bits 1-2: 1 means battle animations are off
BATTLE_ACTOR, BATTLE_TARGET = 0x0203A4EC, 0x0203A56C
# label index of the running instruction inside the E_PLAYERPHASE proc script (observed)
IDLE, SELECTING, IN_MENU = 16, 25, 29


class ActionError(Exception):
    pass


class Game:
    def __init__(self, emu, names):
        self.emu, self.names = emu, names

    # ------------------------------------------------------------------ observing
    def procs(self):
        pool = self.emu.read(PROC_POOL, PROC_COUNT * PROC_SIZE)
        for i in range(PROC_COUNT):
            p = pool[i * PROC_SIZE:(i + 1) * PROC_SIZE]
            start, cur, name_ptr = struct.unpack_from("<II8xI", p, 0)
            if not start:
                continue
            name = ""
            if 0x08000000 <= name_ptr < 0x09000000:
                d, a = self.names.rom.d, name_ptr - 0x08000000
                name = d[a:d.index(0, a)].decode("latin1")
            yield name, start, cur, PROC_POOL + i * PROC_SIZE, p

    def map_open(self):
        return any(name == "E_BMAPMAIN" for name, *_ in self.procs())

    def player_step(self):
        for name, start, cur, _, _ in self.procs():
            if name == "E_PLAYERPHASE":
                return (cur - start) // 8
        return None

    def menu(self, label=None):
        """(labels, slots, selected index) of an open menu, or None.

        With `label`, the menu offering that command; without, the weapon/item list (its entries have no label).
        A closing parent menu can linger in the proc list, so "whichever menu is there" is not enough."""
        for name, _, _, _, p in self.procs():
            if name != "E_Menu":
                continue
            items = []
            for i in range(min(p[0x60], 11)):
                ip = struct.unpack_from("<I", p, 0x34 + 4 * i)[0]
                if not 0x02000000 <= ip < 0x02040000:
                    break
                idef = self.emu.u32(ip + 0x30)
                if not 0x08000000 <= idef < 0x0A000000:
                    break
                label = self.names.text(self.names.rom.u16(idef - 0x08000000 + 4))
                items.append((label, self.emu.read(ip + 0x3C, 1)[0]))
            labels = [l for l, _ in items]
            if items and len(items) == p[0x60] and (label in labels if label else not any(labels)):
                return labels, [s for _, s in items], p[0x61]
        return None

    def cursor(self):
        return tuple(struct.unpack("<hh", self.emu.read(CURSOR, 4)))

    def state(self):
        s = read_state(self.emu, self.names)
        if s is None:
            raise ActionError("no map loaded")
        return s

    def unit(self, s, ref, side=None):
        hits = [u for u in s["units"] if ref.lower() in (u["tag"].lower(), u["name"].lower())
                and (side is None or u["side"] == side)]
        if len(hits) != 1:
            raise ActionError(f"'{ref}' matches {len(hits)} {side or ''} units; use a tag from `state`")
        return hits[0]

    # ------------------------------------------------------------------ driving
    def run(self, frames):
        self.emu.cmd(f"run {frames}")

    def until(self, cond, what, frames=600):
        for _ in range(frames // 5):
            r = cond()
            if r:
                return r
            self.run(5)
        raise ActionError(f"timed out waiting for {what}")

    def settle(self, limit=60 * 60 * 5):
        """Let animations/enemy phase play out until the map waits for input. B advances text and popups."""
        quiet = closed = 0
        for tick in range(limit // 30):
            closed = 0 if self.map_open() else closed + 1
            if closed >= 20:  # ~10 s without the map engine: game over, or the chapter's ending
                return False
            if self.player_step() == IDLE:
                quiet += 1
                if quiet == 3:
                    return True
            else:
                quiet = 0
                if tick % 4 == 3:
                    self.emu.press("B", 0)
            self.run(30)
        return False

    def ready(self):
        if self.player_step() != IDLE and not self.settle(60 * 30):
            raise ActionError("the game is not waiting for a command (cutscene or unknown screen); use `shot`")

    def goto(self, x, y):
        for _ in range(200):
            cx, cy = self.cursor()
            if (cx, cy) == (x, y):
                self.run(4)
                return
            self.emu.press("RIGHT" if cx < x else "LEFT" if cx > x else "DOWN" if cy < y else "UP", 6)
        raise ActionError(f"could not move the cursor to ({x},{y})")

    def choose(self, label=None, slot=None):
        """Pick a command by label, or a weapon/item by inventory slot."""
        _, slots, _ = self.until(lambda: self.menu(label), f"a menu with '{label}'" if label else "the item list")
        want = self.menu(label)[0].index(label) if label else slots.index(slot)
        for _ in range(len(slots) + 2):
            if self.menu(label)[2] == want:
                self.emu.press("A", 20)
                return
            self.emu.press("DOWN", 8)
        raise ActionError("menu cursor did not move")

    def select(self, u):
        if u["side"] != "player":
            raise ActionError(f"{u['tag']} is not yours")
        if u["acted"]:
            raise ActionError(f"{u['tag']} has already acted this turn")
        self.goto(u["x"], u["y"])
        self.emu.press("A", 10)
        self.until(lambda: self.player_step() == SELECTING, f"{u['tag']} to be selected")
        self.run(20)

    def reachable(self, s, u):
        """Tiles the selected unit can end its move on (call after select)."""
        move = read_rows(self.emu, MAP_MOVEMENT, s["width"], s["height"])
        taken = {(o["x"], o["y"]) for o in s["units"] if o["tag"] != u["tag"]}
        return [(x, y) for y, row in enumerate(move) for x, v in enumerate(row) if v < 0x78 and (x, y) not in taken]

    def move_and_open_menu(self, s, u, dest):
        self.select(u)
        if dest not in self.reachable(s, u):
            raise ActionError(f"{u['tag']} cannot end a move on {dest}; see `range {u['tag']}`")
        self.goto(*dest)
        self.emu.press("A", 10)
        self.until(lambda: self.player_step() == IN_MENU and self.menu("Wait"), "the unit menu")
        self.run(10)

    # ------------------------------------------------------------------ item data
    def weapon_range(self, item_name):
        rom, base = self.names.rom, self.names.items
        for iid in range(1, 256):
            if self.names.item(iid) == item_name:
                e = base + iid * 36
                if not rom.u32(e + 8) & 1:  # IA_WEAPON
                    return None
                r = rom.u8(e + 0x19)
                return r >> 4, r & 15
        return None

    # ------------------------------------------------------------------ commands
    def range(self, ref):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        self.select(u)
        tiles = self.reachable(s, u)
        ranges = [r for r in (self.weapon_range(i["name"]) for i in u["items"]) if r]
        targets = {}
        for e in s["units"]:
            if e["side"] != "enemy":
                continue
            spots = [t for t in tiles
                     if any(lo <= abs(t[0] - e["x"]) + abs(t[1] - e["y"]) <= hi for lo, hi in ranges)]
            if spots:
                targets[e["tag"]] = spots
        return u, tiles, targets

    def wait(self, ref, dest=None):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        self.move_and_open_menu(s, u, dest or (u["x"], u["y"]))
        self.choose("Wait")
        self.finish()
        return s

    def attack(self, ref, target, src=None, weapon=None, preview=False):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        e = self.unit(s, target, "enemy")
        names = [i["name"] for i in u["items"]]
        if weapon and weapon.lower() not in [n.lower() for n in names]:
            raise ActionError(f"{u['tag']} has no '{weapon}'; items: {', '.join(names)}")
        if src is None:
            self.select(u)
            src = self.pick_source(s, u, e, weapon)
            self.emu.press("B", 30)
            self.ready()
        self.move_and_open_menu(s, u, src)
        self.choose("Attack")
        self.run(20)
        _, slots, _ = self.until(self.menu, "the weapon list")
        usable = [names[i] for i in slots]
        if weapon:
            match = [i for i in slots if names[i].lower() == weapon.lower()]
            if not match:
                raise ActionError(f"{weapon} cannot reach {e['tag']} from {src}; usable: {', '.join(usable)}")
            slot = match[0]
        else:
            slot = slots[0]
        self.choose(slot=slot)
        in_forecast = lambda: any(n == "BKSEL" for n, *_ in self.procs())
        self.until(in_forecast, "the battle forecast")
        self.run(20)
        for _ in range(12):
            if self.emu.read(BATTLE_TARGET + 0x0B, 1)[0] == e["id"]:
                break
            self.emu.press("RIGHT", 20)
        else:
            raise ActionError(f"{e['tag']} is not in range of {names[slot]} from {src}")
        forecast = self.forecast(u, e, names[slot], src)
        if not preview:
            self.emu.press("A", 30)
            self.finish()
        return s, forecast

    def pick_source(self, s, u, e, weapon):
        """A reachable tile in weapon range of e: prefer one the target cannot counter, then defensive terrain."""
        wanted = [i["name"] for i in u["items"] if not weapon or i["name"].lower() == weapon.lower()]
        ranges = [r for r in map(self.weapon_range, wanted) if r]
        foe = [r for r in (self.weapon_range(i["name"]) for i in e["items"]) if r]
        dist = lambda t: abs(t[0] - e["x"]) + abs(t[1] - e["y"])
        spots = [t for t in self.reachable(s, u) if any(lo <= dist(t) <= hi for lo, hi in ranges)]
        if not spots:
            raise ActionError(f"{u['tag']} cannot get into range of {e['tag']} this turn")
        good = {"Forest", "Fort", "Gate", "Throne", "Pillar", "Mountain"}
        return min(spots, key=lambda t: (any(lo <= dist(t) <= hi for lo, hi in foe),
                                         s["terrain_names"][s["terrain"][t[1]][t[0]]] not in good,
                                         abs(t[0] - u["x"]) + abs(t[1] - u["y"])))

    def forecast(self, u, e, weapon, src):
        sides = []
        for addr in (BATTLE_ACTOR, BATTLE_TARGET):
            b = self.emu.read(addr, 0x70)
            atk, dfn, spd, _, _, hit, _, _, crit = struct.unpack_from("<9h", b, 0x5A)
            sides.append(dict(atk=atk, dfn=dfn, spd=spd, hit=hit, crit=crit,
                              brave=bool(struct.unpack_from("<I", b, 0x4C)[0] & 0x20), counter=bool(b[0x52])))
        a, t = sides

        def strike(me, foe):
            hits = (2 if me["brave"] else 1) * (2 if me["spd"] - foe["spd"] >= 4 else 1)
            return dict(dmg=max(0, me["atk"] - foe["dfn"]), hits=hits, hit=me["hit"], crit=me["crit"])

        return dict(attacker=u["tag"], weapon=weapon, source=list(src), target=e["tag"],
                    attack=strike(a, t), counter=strike(t, a) if t["counter"] else None)

    def open_map_menu(self):
        s = self.state()
        taken = {(u["x"], u["y"]) for u in s["units"]}
        cx, cy = self.cursor()
        w, h = struct.unpack("<HH", self.emu.read(MAP_SIZE, 4))
        spot = min(((x, y) for y in range(h) for x in range(w) if (x, y) not in taken),
                   key=lambda t: abs(t[0] - cx) + abs(t[1] - cy))
        self.goto(*spot)
        self.emu.press("A", 30)

    def animations_off(self):
        return (self.emu.read(CONFIG_ANIMATION, 1)[0] >> 1) & 3 == 1

    def configure(self):
        """Through the game's own Options screen: battle animations off, fast game and text speed."""
        if self.animations_off():
            return
        self.ready()
        self.open_map_menu()
        self.choose("Options")
        self.run(60)
        for _ in range(4):
            if self.animations_off():
                break
            self.emu.press("RIGHT", 30)
        else:
            raise ActionError("could not turn battle animations off")
        for key in ["DOWN", "RIGHT", "DOWN", "RIGHT", "RIGHT", "B"]:
            self.emu.press(key, 30)
        if not self.settle(60 * 30):
            raise ActionError("could not leave the Options screen")

    def end_turn(self):
        self.ready()
        s = self.state()
        self.open_map_menu()
        self.choose("End")
        self.run(120)
        self.finish()
        return s

    def finish(self):
        self.run(30)
        if not self.settle():
            print("note: the game did not return to your turn (chapter over, game over, or an unknown prompt); "
                  "check with `shot`")


def changes(before, after):
    """What happened between two states, as lines for the player."""
    if after is None:
        return ["map closed (chapter ended or game over)"]
    if after["chapter"] != before["chapter"]:
        return [f"chapter {before['chapter']} is over; now on chapter {after['chapter']} "
                f"({after['width']}x{after['height']} map, turn {after['turn']}). Run `state`."]
    now = {u["tag"]: u for u in after["units"]}
    old = {u["tag"]: u for u in before["units"]}
    out = []
    for tag, u in old.items():
        v = now.get(tag)
        if v is None:
            out.append(f"{tag} {u['name']} is gone (defeated or left the map)")
            continue
        if (u["x"], u["y"]) != (v["x"], v["y"]):
            out.append(f"{tag} {u['name']} moved ({u['x']},{u['y']}) -> ({v['x']},{v['y']})")
        if u["hp"] != v["hp"]:
            out.append(f"{tag} {u['name']} HP {u['hp']} -> {v['hp']}")
        if (u["lv"], u["exp"]) != (v["lv"], v["exp"]) and u["side"] == "player":
            out.append(f"{tag} {u['name']} Lv{v['lv']} Exp {v['exp']}")
    out += [f"{t} {v['name']} appeared at ({v['x']},{v['y']})" for t, v in now.items() if t not in old]
    out.append(f"now: turn {after['turn']}, {after['phase']} phase; still to act: "
               + (", ".join(u["tag"] for u in after["units"] if u["side"] == "player" and not u["acted"]) or "none"))
    return out
