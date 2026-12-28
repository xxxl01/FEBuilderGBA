"""Semantic actions (move / attack / wait / end turn) driven purely by key presses, verified against RAM.

Nothing here writes game memory. The caller saves the savestate only when an action returns normally,
so a failed step (ActionError) leaves the game exactly as it was.
"""
import heapq
import struct

from fe import read_rows, read_state, read_units
from versions import COMMANDS, R

PROC_POOL, PROC_SIZE, PROC_COUNT = 0x02024E68, 0x6C, 64
CONFIG_ANIMATION = 0x42                         # offset in PlaySt; bits 1-2: 1 means battle animations are off
# label index of the running instruction inside the E_PLAYERPHASE proc script (observed)
IDLE, SELECTING = 16, 25


PHYSIC, FORTIFY, WARP, TORCH, HAMMERNE, UNLOCK = 0x4E, 0x4F, 0x54, 0x56, 0x57, 0x58
HEALING = (0x4B, 0x4C, 0x4D, PHYSIC)


def parse_tile(text):
    try:
        x, y = text.split(",")
        return int(x), int(y)
    except ValueError:
        raise ActionError(f"'{text}' is not a tile; write X,Y") from None


class ActionError(Exception):
    pass


def runs(tiles, mark=frozenset(), deadly=frozenset()):
    """Tiles as compact rows: "y3: 0-4 6! | y4: 1-2". A run followed by ! is within enemy reach."""
    rows = {}
    for x, y in sorted(tiles, key=lambda t: (t[1], t[0])):
        row = rows.setdefault(y, [])
        flag = "!!" if (x, y) in deadly else "!" if (x, y) in mark else ""
        if row and row[-1][1] == x - 1 and row[-1][2] == flag:
            row[-1][1] = x
        else:
            row.append([x, x, flag])
    text = lambda a, b, f: (str(a) if a == b else f"{a}-{b}") + f
    return " | ".join(f"y{y}: " + " ".join(text(*r) for r in row) for y, row in rows.items()) or "nowhere"


class Game:
    def __init__(self, emu, names):
        self.emu, self.names = emu, names
        self.then = None          # where to go with the movement left after an action (mounted units)
        self.stayed = False
        self.send = None          # item to hand to the convoy when a sixth one arrives (default: the new one)
        self.battles = []         # fights the other sides start while we wait
        self.last_action = None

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
        for name, _, _, addr, p in self.procs():
            if name != "E_Menu":
                continue
            items = []
            for i in range(min(p[0x60], 11)):
                ip = struct.unpack_from("<I", p, 0x34 + 4 * i)[0]
                if not 0x02000000 <= ip < 0x02040000:
                    break
                # a closed menu keeps pointers to item slots that a newer menu reuses: check the parent link
                script, parent = struct.unpack("<I16xI", self.emu.read(ip, 0x18))
                if not script or parent != addr:
                    break
                idef = self.emu.u32(ip + 0x30)
                if not 0x08000000 <= idef < 0x0A000000:
                    break
                rom, at = self.names.rom, idef - 0x08000000
                # weapon/item list entries have no message; commands are told apart by id, not by their text
                text = COMMANDS.get(rom.u8(at + 9), "other") if rom.u16(at + 4) else ""
                items.append((text, self.emu.read(ip + 0x3C, 1)[0]))
            labels = [l for l, _ in items]
            if items and len(items) == p[0x60] and (label in labels if label else not any(labels)):
                return labels, [s for _, s in items], p[0x61]
        return None

    def cursor(self):
        return tuple(struct.unpack("<hh", self.emu.read(R.cursor, 4)))

    def state(self):
        s = read_state(self.emu, self.names)
        if s is None:
            raise ActionError("no map loaded")
        return s

    def unit(self, s, ref, side=None):
        hits = [u for u in s["units"] if ref.lower() in (u["tag"].lower(), u["name"].lower())
                and (side is None or u["side"] == side)]
        if len(hits) != 1:
            raise ActionError(f"'{ref}' matches {len(hits)} {side or ''} units; use a tag from the board")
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
        quiet = closed = selecting = 0
        for tick in range(limit // 30):
            closed = 0 if self.map_open() else closed + 1
            if closed >= 20:  # ~10 s without the map engine: game over, or the chapter's ending
                return False
            step = self.player_step()
            if step != IDLE and tick % 4 == 0 and self.send_to_convoy():
                continue
            selecting = selecting + 1 if step == SELECTING else 0
            self.watch()
            if selecting >= 12:
                # B cannot leave this: a mounted unit's extra move after using an item etc.
                self.move_after()
                selecting = 0
            if step == IDLE:
                quiet += 1
                if quiet == 3:
                    return True
            else:
                quiet = 0
                if tick % 2:  # nobody reads the dialogue: START skips a whole scene, B clears popups
                    self.emu.press("START" if tick % 4 == 1 and not closed else "B", 0)
            self.run(30)
        return False

    def send_to_convoy(self):
        """A sixth item: the game lists all six and one of them has to go to the convoy."""
        m = self.menu()
        if not m or len(m[1]) != 6:
            return False
        slot = 5
        if self.send:
            u = next((u for u in read_units(self.emu, self.names) if u["id"] == self.emu.read(R.action + 0x0C, 1)[0]), None)
            have = [i["name"].lower() for i in u["items"]] if u else []
            if self.send.lower() not in have:
                raise ActionError(f"cannot send '{self.send}'; the unit holds: {', '.join(have)}")
            slot, self.send = have.index(self.send.lower()), None
        print("inventory full: " + ("the new item" if slot == 5 else "the chosen item") + " went to the convoy")
        self.choose(slot=slot)
        self.run(60)
        return True

    def move_after(self):
        if self.then:
            s = self.state()
            move = read_rows(self.emu, R.map_movement, s["width"], s["height"])
            taken = {(u["x"], u["y"]) for u in s["units"]}
            left = [(x, y) for y, row in enumerate(move) for x, v in enumerate(row) if v < 0x78 and (x, y) not in taken]
            if self.then not in left and self.then != self.cursor():
                raise ActionError(f"cannot move on to {self.then}; with the movement left it can go to: {runs(left)}")
            self.goto(*self.then)
            self.then = None
        else:
            self.stayed = True
        self.emu.press("A", 60)
        if self.menu("Wait"):
            self.choose("Wait")

    def watch(self):
        """Note each fight as it starts (the game's action record names both sides)."""
        d = self.emu.read(R.action, 0x12)
        now = (d[0x0C], d[0x0D], d[0x11])
        if now == self.last_action:
            return
        # the record is filled field by field: take it only once the battle itself names the same two units
        if d[0x11] == 2 and (self.emu.read(R.battle_actor + 0x0B, 1)[0], self.emu.read(R.battle_target + 0x0B, 1)[0]) != now[:2]:
            return
        self.last_action = now
        if d[0x11] != 2 or d[0x0C] < 0x40:  # not a fight, or one of ours (already reported by the command)
            return
        units = {u["id"]: u for u in read_units(self.emu, self.names)}
        a, t = units.get(d[0x0C]), units.get(d[0x0D])
        if a and t:
            self.battles.append(dict(ids=(d[0x0C], d[0x0D]), a=a, t=t))

    def battle_report(self):
        """One line per fight, with each side's HP before and after it."""
        now = {u["id"]: u for u in read_units(self.emu, self.names)}
        out = []
        for n, b in enumerate(self.battles):
            sides = []
            for key in ("a", "t"):
                u = b[key]
                later = next((c[k] for c in self.battles[n + 1:] for k in ("a", "t") if c[k]["id"] == u["id"]), None)
                after = later or now.get(u["id"])
                alive = after is not None and after["name"] == u["name"] and after["cls"] == u["cls"]
                sides.append(f"{u['tag']} {u['name']} " + (
                    "DIED" if not alive else f"HP {u['hp']}->{after['hp']}" if after["hp"] != u["hp"] else "unhurt"))
            out.append(f"fight: {b['a']['tag']} attacked {b['t']['tag']} -> {sides[0]}, {sides[1]}")
        return out

    def ready(self):
        d = self.emu.read(R.action, 0x12)
        self.last_action = (d[0x0C], d[0x0D], d[0x11])  # what happened before this command is old news
        if self.player_step() != IDLE and not self.settle(60 * 30):
            raise ActionError("the game is not waiting for a command (cutscene or unknown screen); take a screenshot")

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
        try:
            _, slots, _ = self.until(lambda: self.menu(label), "a menu", 300)
        except ActionError:
            raise ActionError(f"the menu has no '{label}' here" if label else "no item list opened") from None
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
        move = read_rows(self.emu, R.map_movement, s["width"], s["height"])
        taken = {(o["x"], o["y"]) for o in s["units"] if o["tag"] != u["tag"]}
        return [(x, y) for y, row in enumerate(move) for x, v in enumerate(row) if v < 0x78 and (x, y) not in taken]

    def move_and_open_menu(self, s, u, dest):
        self.select(u)
        if dest not in self.reachable(s, u):
            raise ActionError(f"{u['tag']} cannot end a move on {dest}; it can go to: {runs(self.reachable(s, u))}")
        self.goto(*dest)
        self.emu.press("A", 10)
        self.until(lambda: self.player_step() != SELECTING and self.menu("Wait"), "the unit menu")
        self.run(10)

    # ------------------------------------------------------------------ item data
    def weapon_range(self, item):
        rom, e = self.names.rom, self.names.items + item["id"] * 36
        if not rom.u32(e + 8) & 1:  # IA_WEAPON
            return None
        r = rom.u8(e + 0x19)
        return r >> 4, r & 15

    def pick_target(self, wanted, what):
        """In the map target picker, cycle until wanted(x, y, unit index) is true, then confirm."""
        def current():
            for _, start, _, _, p in self.procs():
                if start == R.target_select:
                    entry = struct.unpack_from("<I", p, 0x30)[0]
                    return tuple(struct.unpack("<bbB", self.emu.read(entry, 3)))

        self.until(current, "the target picker")
        self.run(10)
        seen = set()
        for _ in range(40):
            t = current()
            if wanted(*t):
                self.emu.press("A", 20)
                return
            if t in seen:
                break
            seen.add(t)
            self.emu.press("RIGHT", 12)
        raise ActionError(f"{what} is not a valid target from there")

    def source_near(self, s, u, tile, lo=1, hi=1):
        """A reachable tile at distance lo..hi of `tile`, preferring ones fewest enemies can attack."""
        self.select(u)
        spots = [t for t in self.reachable(s, u) if lo <= abs(t[0] - tile[0]) + abs(t[1] - tile[1]) <= hi]
        self.emu.press("B", 30)
        self.ready()
        if not spots:
            raise ActionError(f"{u['tag']} cannot get close enough to {tile} this turn")
        danger = self.threats(s).values()
        return min(spots, key=lambda t: (sum(t in hit for hit in danger), abs(t[0] - u["x"]) + abs(t[1] - u["y"])))

    # ------------------------------------------------------------------ interactions
    def interact(self, command, ref, other, src=None):
        """Rescue / Talk: walk next to another unit, pick the command, then pick that unit."""
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        t = self.unit(s, other)
        self.move_and_open_menu(s, u, src or self.source_near(s, u, (t["x"], t["y"])))
        self.choose(command)
        self.pick_target(lambda x, y, uid: uid == t["id"], f"{t['tag']} {t['name']}")
        self.finish()
        return s

    def drop(self, ref, dest, src=None):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        if not u["carrying"]:
            raise ActionError(f"{u['tag']} is not carrying anyone")
        self.move_and_open_menu(s, u, src or self.source_near(s, u, dest))
        self.choose("Drop")
        self.pick_target(lambda x, y, uid: (x, y) == dest, f"tile {dest}")
        self.finish()
        return s

    def at_place(self, command, ref, dest=None):
        """Visit / Chest / Door: commands the unit menu offers on (or beside) certain tiles."""
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        if dest is None:
            kinds = {"Visit": ("Village", "House"), "Chest": ("Chest",), "Door": ("Door",)}[command]
            places = {(x, y) for y, row in enumerate(s["terrain"]) for x, t in enumerate(row)
                      if s["terrain_kinds"][t] in kinds}
            self.select(u)
            beside = 1 if command == "Door" else 0
            spots = [t for t in self.reachable(s, u)
                     if any(abs(t[0] - p[0]) + abs(t[1] - p[1]) == beside for p in places)]
            self.emu.press("B", 30)
            self.ready()
            if not spots:
                raise ActionError(f"{u['tag']} cannot reach anywhere to use {command} this turn")
            dest = spots[0]
        self.move_and_open_menu(s, u, dest)
        self.choose(command)
        self.finish()
        return s

    def staff_reach(self, u, item_id):
        """(min, max) distance of a staff. A maximum of 0 in the item data means it grows with magic."""
        r = self.names.rom.u8(self.names.items + item_id * 36 + 0x19)
        return r >> 4, (r & 15) or max(5, u["str"] // 2)

    def staff(self, ref, target=None, staff=None, src=None, to=None, repair=None):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        staves = [(n, i) for n, i in enumerate(u["items"]) if self.names.rom.u32(self.names.items + i["id"] * 36 + 8) & 4]
        if staff:
            staves = [(n, i) for n, i in staves if i["name"].lower() == staff.lower()]
        if not staves:
            raise ActionError(f"{u['tag']} has no {staff or 'staff'}; items: {', '.join(i['name'] for i in u['items'])}")
        slot, item = staves[0]
        kind = item["id"]

        # check the arguments before touching the game
        t = tile = None
        if kind == UNLOCK:
            tile = parse_tile(target) if target else None
        elif kind not in (FORTIFY, TORCH):
            if not target:
                raise ActionError(f"{item['name']} needs a target unit")
            t = self.unit(s, target)
        if kind in (WARP, TORCH) and not to:
            raise ActionError(f"{item['name']} needs --to X,Y")
        if kind == HAMMERNE:
            owned = [i["name"].lower() for i in t["items"]]
            if not repair or repair.lower() not in owned:
                raise ActionError(f"{item['name']} needs --item, one of: {', '.join(i['name'] for i in t['items'])}")

        if src is None:
            where = (t["x"], t["y"]) if t else tile
            src = self.source_near(s, u, where, *self.staff_reach(u, kind)) if where else (u["x"], u["y"])
        self.move_and_open_menu(s, u, src)
        self.choose("Staff")
        self.run(20)
        _, slots, _ = self.until(self.menu, "the staff list")
        if slot not in slots:
            raise ActionError(f"{item['name']} cannot be used from {src}")
        self.choose(slot=slot)
        self.run(30)
        if t:
            self.pick_target(lambda x, y, uid: uid == t["id"] or (x, y) == (t["x"], t["y"]), t["tag"])
        elif kind == UNLOCK:
            self.pick_target(lambda x, y, uid: tile is None or (x, y) == tile, f"door {tile}")
        if kind in (WARP, TORCH):  # then a free map cursor for the destination
            self.run(40)
            self.goto(*to)
            self.emu.press("A", 30)
        if kind == HAMMERNE:
            self.run(30)
            self.choose(slot=owned.index(repair.lower()))
        self.finish()
        after = read_state(self.emu, self.names)
        if after and any(v["tag"] == u["tag"] and v["items"] == u["items"] for v in after["units"]):
            raise ActionError(f"the game refused {item['name']} (invalid target or destination)")
        return s

    def trade(self, ref, other, give=(), take=(), src=None):
        """Move items between two adjacent units, then Wait."""
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        t = self.unit(s, other, "player")
        have = [[i["name"].lower() for i in u["items"]], [i["name"].lower() for i in t["items"]]]
        for side, wanted, who in ((0, give, u), (1, take, t)):  # check everything before touching the game
            pool = list(have[side])
            for name in wanted:
                if name.lower() not in pool:
                    raise ActionError(f"{who['tag']} has no '{name}'; items: {', '.join(have[side]) or 'none'}")
                pool.remove(name.lower())
        self.move_and_open_menu(s, u, src or self.source_near(s, u, (t["x"], t["y"])))
        self.choose("Trade")
        self.pick_target(lambda x, y, uid: uid == t["id"], f"{t['tag']} {t['name']}")
        screen = self.until(lambda: self.trade_screen(), "the trade screen")
        self.run(30)
        # make room first when the receiver is full: alternate between the two directions
        queue = [(0, n.lower()) for n in give] + [(1, n.lower()) for n in take]
        while queue:
            for i, (side, name) in enumerate(queue):
                if len(have[1 - side]) < 5:
                    break
            else:
                raise ActionError("both inventories are full; free a slot first")
            queue.pop(i)
            self.trade_cursor(side, have[side].index(name))
            self.emu.press("A", 20)
            self.emu.press("A", 30)
            have[side].remove(name)
            have[1 - side].append(name)
        self.emu.press("B", 40)
        self.choose("Wait")
        self.finish()
        return s

    def trade_screen(self):
        return next((p for name, *_, p in self.procs() if name == "GENS"), None)

    def trade_cursor(self, side, row):
        for _ in range(16):
            p = self.trade_screen()
            col, cur = p[0x41], p[0x42]
            if (col, cur) == (side, row):
                return
            self.emu.press("RIGHT" if col < side else "LEFT" if col > side else "DOWN" if cur < row else "UP", 12)
        raise ActionError("could not move the trade cursor")

    # ------------------------------------------------------------------ enemy threat
    def movement(self, s, u):
        """Tiles u can walk to, computed like the game does: class terrain costs, blocked by the other side."""
        rom, table = self.names.rom, u["cost_ptr"] - 0x08000000
        blocked = {(o["x"], o["y"]) for o in s["units"] if (o["side"] == "enemy") != (u["side"] == "enemy")}
        best, todo = {(u["x"], u["y"]): 0}, [(0, u["x"], u["y"])]
        while todo:
            d, x, y = heapq.heappop(todo)
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if not (0 <= nx < s["width"] and 0 <= ny < s["height"]) or (nx, ny) in blocked:
                    continue
                cost = rom.u8(table + s["terrain"][ny][nx])
                nd = d + cost
                if cost < 0x80 and nd <= u["mov"] and nd < best.get((nx, ny), 999):
                    best[(nx, ny)] = nd
                    heapq.heappush(todo, (nd, nx, ny))
        return set(best)

    def triangle(self, attacker_kind, defender):
        """+1 / -1 attack from the weapon triangle against the weapon the defender holds."""
        held = next((i for i in defender["items"] if self.weapon_range(i)), None)
        if not held:
            return 0
        kind = self.names.rom.u8(self.names.items + held["id"] * 36 + 7)
        beats = {0: 2, 2: 1, 1: 0, 5: 6, 6: 7, 7: 5}  # sword>axe>lance>sword, anima>light>dark>anima
        return 1 if beats.get(attacker_kind) == kind else -1 if beats.get(kind) == attacker_kind else 0

    def damage(self, e, u):
        """The most e can take off u in one fight if every blow lands (no crits, triangle or terrain)."""
        rom, worst = self.names.rom, 0
        for item in e["items"]:
            if not self.weapon_range(item):
                continue
            at = self.names.items + item["id"] * 36
            kind, might, weight = rom.u8(at + 7), rom.u8(at + 0x15), rom.u8(at + 0x17)
            effective = rom.u32(at + 0x10)
            if effective:
                p = effective - 0x08000000
                while rom.u8(p):
                    if rom.u8(p) == u["class_id"]:
                        might *= 3
                        break
                    p += 1
            magic = kind in (5, 6, 7)
            blow = max(0, e["str"] + might + self.triangle(kind, u) - (u["res"] if magic else u["deff"]))
            mine = min((rom.u8(self.names.items + i["id"] * 36 + 0x17) for i in u["items"] if self.weapon_range(i)), default=0)
            speed = e["spd"] - max(0, weight - e["con"]) - (u["spd"] - max(0, mine - u["con"]))
            worst = max(worst, blow * (2 if speed >= 4 else 1))
        return worst

    def threats(self, s):
        """{enemy tag: tiles it could attack next enemy phase, assuming it may move}.

        An upper bound: enemies that are scripted to hold position (bosses on gates) are listed as if mobile."""
        out = {}
        for e in s["units"]:
            if e["side"] != "enemy":
                continue
            ranges = [r for r in (self.weapon_range(i) for i in e["items"]) if r]
            taken = {(o["x"], o["y"]) for o in s["units"] if o["side"] == "enemy" and o is not e}
            hit = set()
            for x, y in self.movement(s, e) - taken:
                for lo, hi in ranges:
                    for dx in range(-hi, hi + 1):
                        for dy in range(-hi, hi + 1):
                            if lo <= abs(dx) + abs(dy) <= hi and 0 <= x + dx < s["width"] and 0 <= y + dy < s["height"]:
                                hit.add((x + dx, y + dy))
            out[e["tag"]] = hit
        return out

    # ------------------------------------------------------------------ commands
    def range(self, ref):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        self.select(u)
        tiles = self.reachable(s, u)
        ranges = [r for r in (self.weapon_range(i) for i in u["items"]) if r]
        targets = {}
        for e in s["units"]:
            if e["side"] != "enemy":
                continue
            spots = [t for t in tiles
                     if any(lo <= abs(t[0] - e["x"]) + abs(t[1] - e["y"]) <= hi for lo, hi in ranges)]
            if spots:
                targets[e["tag"]] = spots
        heals = {}
        for i in u["items"]:
            if i["id"] not in HEALING:
                continue
            lo, hi = self.staff_reach(u, i["id"])
            for o in s["units"]:
                if o["side"] != "enemy" and o["tag"] != u["tag"] and o["hp"] < o["max_hp"]:
                    spots = [t for t in tiles if lo <= abs(t[0] - o["x"]) + abs(t[1] - o["y"]) <= hi]
                    if spots:
                        heals[(i["name"], o["tag"])] = spots
        return u, tiles, targets, self.threats(s), heals

    def wait(self, ref, dest=None):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        self.move_and_open_menu(s, u, dest or (u["x"], u["y"]))
        self.choose("Wait")
        self.finish()
        return s

    def seize(self, ref, dest=None):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        if dest is None:
            self.select(u)
            spots = [(x, y) for x, y in self.reachable(s, u)
                     if s["terrain_kinds"][s["terrain"][y][x]] in ("Gate", "Throne")]
            self.emu.press("B", 30)
            self.ready()
            if not spots:
                raise ActionError(f"{u['tag']} cannot reach a gate or throne this turn")
            dest = spots[0]
        self.move_and_open_menu(s, u, dest)
        self.choose("Seize")
        self.finish(ends_chapter=True)
        return s

    def use(self, ref, item, dest=None):
        self.ready()
        s = self.state()
        u = self.unit(s, ref, "player")
        names = [i["name"] for i in u["items"]]
        lower = [n.lower() for n in names]
        if item.lower() not in lower:
            raise ActionError(f"{u['tag']} has no '{item}'; items: {', '.join(names)}")
        self.move_and_open_menu(s, u, dest or (u["x"], u["y"]))
        self.choose("Item")
        self.run(20)
        self.choose(slot=lower.index(item.lower()))
        self.run(20)
        try:
            self.choose("Use")
        except ActionError:
            raise ActionError(f"'{item}' is not something that can be used") from None
        try:  # a refused use (full HP, not usable) leaves the Use menu open behind a help bubble
            self.until(lambda: self.menu("Use") is None, "the item to be used", 120)
        except ActionError:
            raise ActionError(f"{u['tag']} cannot use {names[lower.index(item.lower())]} right now") from None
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
        else:  # the first listed weapon that reaches from there
            d = abs(src[0] - e["x"]) + abs(src[1] - e["y"])
            ranges = {i: self.weapon_range(u["items"][i]) for i in slots}
            slot = next((i for i in slots if ranges[i] and ranges[i][0] <= d <= ranges[i][1]), slots[0])
        self.choose(slot=slot)
        in_forecast = lambda: any(n == "BKSEL" for n, *_ in self.procs())
        self.until(in_forecast, "the battle forecast")
        self.run(20)
        for _ in range(12):
            if self.emu.read(R.battle_target + 0x0B, 1)[0] == e["id"]:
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
        wanted = [i for i in u["items"] if not weapon or i["name"].lower() == weapon.lower()]
        ranges = [r for r in map(self.weapon_range, wanted) if r]
        foe = [r for r in (self.weapon_range(i) for i in e["items"]) if r]
        dist = lambda t: abs(t[0] - e["x"]) + abs(t[1] - e["y"])
        spots = [t for t in self.reachable(s, u) if any(lo <= dist(t) <= hi for lo, hi in ranges)]
        if not spots:
            raise ActionError(f"{u['tag']} cannot get into range of {e['tag']} this turn")
        good = {"Forest", "Fort", "Gate", "Throne", "Pillar", "Mountain"}
        return min(spots, key=lambda t: (any(lo <= dist(t) <= hi for lo, hi in foe),
                                         s["terrain_kinds"][s["terrain"][t[1]][t[0]]] not in good,
                                         abs(t[0] - u["x"]) + abs(t[1] - u["y"])))

    def forecast(self, u, e, weapon, src):
        sides = []
        for addr in (R.battle_actor, R.battle_target):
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
        w, h = struct.unpack("<HH", self.emu.read(R.map_size, 4))
        spot = min(((x, y) for y in range(h) for x in range(w) if (x, y) not in taken),
                   key=lambda t: abs(t[0] - cx) + abs(t[1] - cy))
        self.goto(*spot)
        self.emu.press("A", 30)

    def animations_off(self):
        return (self.emu.read(R.play_st + CONFIG_ANIMATION, 1)[0] >> 1) & 3 == 1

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
        for _ in range(8):
            self.run(15)
            self.watch()
        self.finish()
        return s

    def finish(self, ends_chapter=False):
        self.run(30)
        if not self.settle() and not ends_chapter:
            print("note: the game did not return to your turn (chapter over, game over, or an unknown prompt)")
        if self.then and not ends_chapter:
            raise ActionError("the unit has no movement left after that action; leave out 'then'")
        if self.stayed:
            print("note: the unit could still move after that; pass then=X,Y to use it")


def same_unit(a, b):
    """A slot's tag can be taken over by a reinforcement after its owner dies."""
    keys = ("name",) if a["side"] == "player" else ("name", "cls", "lv", "max_hp", "str", "skl", "spd", "deff")
    return all(a[k] == b[k] for k in keys)


def changes(before, after):
    """What happened between two states, as lines for the player."""
    if after is None:
        return ["map closed (chapter ended or game over)"]
    if after["chapter"] != before["chapter"]:
        return [f"chapter {before['chapter']} is over; now on chapter {after['chapter']} "
                f"({after['width']}x{after['height']} map, turn {after['turn']})."]
    now = {u["tag"]: u for u in after["units"]}
    old = {u["tag"]: u for u in before["units"]}
    replaced = {t for t, u in old.items() if t in now and not same_unit(u, now[t])}
    out = []
    for tag, u in old.items():
        v = None if tag in replaced else now.get(tag)
        if v is None and u["side"] == "npc":
            joined = next((o for o in after["units"] if o["side"] == "player" and o["name"] == u["name"]), None)
            if joined:
                out.append(f"{u['name']} joined your side as {joined['tag']}")
                continue
        if v is None and any(o["carrying"] == u["name"] for o in now.values()):
            continue  # picked up, reported on the carrier
        if v is None:
            out.append(f"{tag} {u['name']} is gone (defeated or left the map)")
            continue
        if (u["x"], u["y"]) != (v["x"], v["y"]):
            out.append(f"{tag} {u['name']} moved ({u['x']},{u['y']}) -> ({v['x']},{v['y']})")
        if u["status"] != v["status"]:
            out.append(f"{tag} {u['name']} status: {v['status'] or 'normal'}")
        if u["hp"] != v["hp"]:
            out.append(f"{tag} {u['name']} HP {u['hp']} -> {v['hp']}")
        if u["carrying"] != v["carrying"]:
            out.append(f"{tag} {u['name']} " + (f"is now carrying {v['carrying']}" if v["carrying"]
                                                 else f"put down {u['carrying']}"))
        if u["side"] == "player" and u["items"] != v["items"]:
            out.append(f"{tag} {u['name']} items: " + (", ".join(f"{i['name']}({i['uses']})" for i in v["items"]) or "-"))
        if (u["lv"], u["exp"]) != (v["lv"], v["exp"]) and u["side"] == "player":
            out.append(f"{tag} {u['name']} Lv{v['lv']} Exp {v['exp']}")
    out += [f"{t} {v['name']} appeared at ({v['x']},{v['y']})" + (" (a new unit reusing the tag)" if t in replaced else "")
            for t, v in now.items() if (t not in old or t in replaced)
            and not (v["side"] == "player" and any(u["side"] == "npc" and u["name"] == v["name"] for u in old.values()))]
    out.append(f"now: turn {after['turn']}, {after['phase']} phase; still to act: "
               + (", ".join(u["tag"] for u in after["units"] if u["side"] == "player" and not u["acted"]) or "none"))
    return out
