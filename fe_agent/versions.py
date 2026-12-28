"""What differs between the supported ROMs. R holds the profile of the ROM in use (set by fe.Names)."""
from types import SimpleNamespace

_US = dict(
    name="FE8U", play_st=0x0202BCF0, cursor=0x0202BCC4, map_size=0x0202E4D4, map_movement=0x0202E4E0,
    map_terrain=0x0202E4DC, map_fog=0x0202E4E8, players=0x0202BE4C, enemies=0x0202CFBC, npcs=0x0202DDCC,
    battle_actor=0x0203A4EC, battle_target=0x0203A56C, item_table=0x177C0, action=0x0203A958, terrain_names=0x1A254,
    target_select=0x085B655C, tbl=None, chapter_table=0xB5E68, event_table=0x346DC,
    # power-on to "new game, choose a mode" and from there to the opening
    to_modes=[("START", 300), ("START", 200), ("START", 120), ("A", 120), ("A", 120)])

# FE8J and Chinese translations built on it: the work RAM sits 4 bytes lower (addresses as in ROMFE8JP.cs)
_JP = dict(
    _US, name="FE8J", play_st=0x0202BCEC, cursor=0x0202BCC0, map_size=0x0202E4D0, map_movement=0x0202E4DC,
    map_terrain=0x0202E4D8, map_fog=0x0202E4E4, players=0x0202BE48, enemies=0x0202CFB8, npcs=0x0202DDC8,
    battle_actor=0x0203A4E8, battle_target=0x0203A568, item_table=0x17568, action=0x0203A954, terrain_names=0x19F24,
    target_select=0x085E073C, tbl="zh_tbl/FE8.tbl", chapter_table=0x0BAB1C, event_table=0x345E4,
    to_modes=[("START", 300), ("START", 200), ("A", 120)])

PROFILES = {"BE8E": _US, "BE8J": _JP}
R = SimpleNamespace(**_US)


def use(code):
    R.__dict__.update(PROFILES[code])


# command ids of the game's menu entries (MenuItemDef.overrideId): the same in every language
COMMANDS = {
    0x4E: "Seize", 0x4F: "Attack", 0x50: "Attack", 0x51: "Staff", 0x55: "Dance", 0x56: "Steal", 0x5A: "Talk",
    0x5B: "Support", 0x5C: "Visit", 0x5D: "Chest", 0x5E: "Door", 0x5F: "Armory", 0x60: "Vendor", 0x62: "Arena",
    0x63: "Rescue", 0x64: "Drop", 0x65: "Take", 0x66: "Give", 0x67: "Item", 0x68: "Trade", 0x69: "Supply",
    0x6B: "Wait",
    0x34: "Use", 0x35: "Equip", 0x36: "Trade", 0x37: "Discard",
    0x6E: "Unit", 0x6F: "Status", 0x71: "Options", 0x73: "Suspend", 0x74: "Guide", 0x78: "End",
}

# terrain id -> English kind, for the map symbols and rules; names shown to the player come from the ROM
TERRAIN_KINDS = {
    1: "Plains", 2: "Road", 3: "Village", 4: "Closed", 5: "House", 6: "Armory", 7: "Vendor", 8: "Arena",
    10: "Fort", 11: "Gate", 12: "Forest", 13: "Thicket", 14: "Sand", 15: "Desert", 16: "River", 17: "Mountain",
    18: "Peak", 19: "Bridge", 20: "Bridge", 21: "Sea", 22: "Lake", 23: "Floor", 24: "Floor", 26: "Wall",
    27: "Wall", 29: "Pillar", 30: "Door", 31: "Throne", 32: "EmptyChest", 33: "Chest", 35: "Gate", 37: "Ruins", 38: "Cliff",
    45: "Stairs", 46: "None", 52: "Bridge",
}
