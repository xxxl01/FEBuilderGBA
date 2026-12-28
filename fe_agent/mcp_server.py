#!/usr/bin/env python3
"""MCP server (stdio, no dependencies) that lets an AI play: every action returns the resulting board.

    claude mcp add fe -- python3 /path/to/fe_agent/mcp_server.py      (ROM: env FE_ROM, default FE8U)
"""
import base64
import contextlib
import io
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fe
from actions import ActionError, Game
from report import situation

UNIT = ("unit", "string", "unit tag from the board, e.g. P2", True)
TARGET = ("target", "string", "target unit tag, e.g. E1", True)
FROM = ("from", "string", "tile to act from, X,Y; chosen automatically if omitted", False)
AT = ("at", "string", "tile to move to first, X,Y", False)
THEN = ("then", "string", "mounted units only: X,Y to move to afterwards with the movement left", False)
SEND = ("send", "string", "if the unit's 5 slots are full: item to send to the convoy (default: the new one)", False)
FLAGS = {"send": "--send", "then": "--then", "from": "--from", "at": "--at", "weapon": "--weapon", "staff": "--staff", "to": "--to", "item": "--item"}

# tool name -> (command line verb, description, parameters)
TOOLS = {
    "new_game": ("new", "Start a new game (overwrites progress) and skip to the first turn.",
                 [("mode", "string", "normal (default) or hard", False)]),
    "next_chapter": ("next", "After a chapter is cleared, march on the world map to the next battle.", []),
    "look": ("state", "The current board and what each unit can do.", []),
    "unit_options": ("range", "Every tile a unit can move to and which enemies threaten each.", [UNIT]),
    "preview_attack": ("attack", "The game's battle forecast. Changes nothing.",
                       [UNIT, TARGET, FROM, ("weapon", "string", "weapon name", False)]),
    "attack": ("attack", "Move next to an enemy and attack.", [UNIT, TARGET, FROM, ("weapon", "string", "weapon name", False)]),
    "move": ("move", "Move a unit and end its action.", [UNIT, ("dest", "string", "X,Y", True)]),
    "wait": ("wait", "End a unit's action where it stands.", [UNIT]),
    "end_turn": ("end", "End the turn; returns when it is your turn again.", []),
    "use_item": ("use", "Use an item such as a Vulnerary.", [UNIT, ("name", "string", "item name", True), AT, THEN]),
    "staff": ("staff", "Use a staff. Warp needs `to`, Torch only `to`, Fortify no target, Hammerne `item`.",
              [UNIT, ("target", "string", "target unit tag, or door tile X,Y", False),
               ("staff", "string", "staff name", False), FROM, ("to", "string", "X,Y", False),
               ("item", "string", "item to repair", False)]),
    "seize": ("seize", "Move the lord onto the gate or throne and seize it.", [UNIT, AT]),
    "rescue": ("rescue", "Pick up an adjacent ally.", [UNIT, TARGET, FROM, THEN]),
    "drop": ("drop", "Put the carried unit down.", [UNIT, ("dest", "string", "X,Y", True), FROM, THEN]),
    "talk": ("talk", "Talk to a unit (recruiting).", [UNIT, TARGET, FROM, THEN]),
    "trade": ("trade", "Move items between adjacent allies, then wait.",
              [UNIT, TARGET, ("give", "array", "item names to give", False),
               ("take", "array", "item names to take", False), FROM, THEN]),
    "visit": ("visit", "Visit a village or house.", [UNIT, AT, SEND, THEN]),
    "chest": ("chest", "Open a chest.", [UNIT, AT, SEND, THEN]),
    "door": ("door", "Open a door.", [UNIT, AT, THEN]),
    "screenshot": ("shot", "Picture of the screen, only for when STATUS says the board cannot describe it.", []),
    "press": ("press", "Raw buttons (A B START SELECT UP DOWN LEFT RIGHT L R), only for unexpected prompts.",
              [("keys", "array", "buttons in order", True)]),
}


class Server:
    def __init__(self):
        self.rom = os.environ.get("FE_ROM") or os.path.join(HERE, "..", "zh_cli", "roms", "FE8U.gba")
        self.session = os.environ.get("FE_SESSION")
        self.names = self.emu = None

    def argv(self, name, args):
        verb, _, params = TOOLS[name]
        argv = ["--rom", self.rom] + (["--session", self.session] if self.session else []) + [verb]
        positional, flags = [], []
        for key, kind, _, required in params:
            value = args.get(key)
            if value in (None, "", []):
                if required:
                    raise ActionError(f"missing argument '{key}'")
                continue
            if key in ("give", "take"):
                flags += [x for item in value for x in (f"--{key}", str(item))]
            elif key in FLAGS:
                flags.append(f"{FLAGS[key]}={value}")
            elif key == "mode":
                flags.append(f"--mode={value}")
            else:
                positional += [str(v) for v in value] if kind == "array" else [str(value)]
        if name == "preview_attack":
            flags.append("--preview")
        return argv + flags + (["--"] + positional if positional else [])

    def call(self, name, args):
        if name not in TOOLS:
            return [text(f"unknown tool {name}")], True
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                if name == "new_game" and self.emu is not None:
                    self.emu.p.terminate()  # a soft reset would keep the in-game save and change the title menu
                    self.emu = None
                if self.emu is None:
                    self.names = fe.Names(self.rom)
                    self.emu = fe.Emu(self.rom)
                argv = self.argv(name, args)
                shot = None
                if name == "screenshot":
                    shot = os.path.join(tempfile.mkdtemp(), "screen.png")
                    argv += ["--", shot]
                fe.execute(fe.build_parser().parse_args(argv), self.emu, self.names)
            content = [text(out.getvalue().strip())] if out.getvalue().strip() else []
            if shot:
                with open(shot, "rb") as f:
                    content.append({"type": "image", "mimeType": "image/png",
                                    "data": base64.b64encode(f.read()).decode()})
                os.remove(shot)
            return content, False
        except (ActionError, SystemExit) as err:
            # the session file still holds the last good state; say why and show that board
            message = f"error: {err} (nothing changed)\n{out.getvalue()}".strip()
            try:
                game = Game(self.emu, self.names)
                self.emu.cmd(f"load {fe.session_path(fe.build_parser().parse_args(self.argv('look', {})), self.names)}")
                message += "\n\n" + situation(game, "brief")
            except BaseException:
                pass  # no session yet, or the emulator is gone: the error alone is the answer
            if self.emu is not None and self.emu.p.poll() is not None:
                self.emu = None
            return [text(message)], True

    def handle(self, request):
        method, params = request.get("method"), request.get("params") or {}
        if method == "initialize":
            return {"protocolVersion": params.get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}},
                    "serverInfo": {"name": "fe", "version": "0.1"},
                    "instructions": "Play Fire Emblem 8. Call look (or new_game) first. An action returns what changed and "
                                    "what each unit that can still act may do: targets, weapons, tiles and which enemies reach them. It does not "
                                    "estimate damage or odds; reason from the stats, or ask preview_attack. The "
                                    "map comes with each new turn (or call look). Attack options list weapons and tiles: "
                                    "pass them as `weapon` and `from`. Trade and rescue need an adjacent ally. "
                                    "Coordinates are X,Y. The turn ends by itself when every unit has acted."}
        if method == "tools/list":
            tools = []
            for name, (_, description, params_) in TOOLS.items():
                props = {k: {"type": t, "description": d, **({"items": {"type": "string"}} if t == "array" else {})}
                         for k, t, d, _ in params_}
                tools.append({"name": name, "description": description, "inputSchema": {
                    "type": "object", "properties": props, "required": [k for k, _, _, r in params_ if r]}})
            return {"tools": tools}
        if method == "tools/call":
            content, is_error = self.call(params.get("name"), params.get("arguments") or {})
            return {"content": content, "isError": is_error}
        if method == "ping":
            return {}
        raise LookupError(method)


def text(value):
    return {"type": "text", "text": value}


def main():
    server, out = Server(), sys.stdout
    for line in sys.stdin:
        try:
            request = json.loads(line)
        except ValueError:
            continue
        if "id" not in request:  # notification
            continue
        reply = {"jsonrpc": "2.0", "id": request["id"]}
        try:
            reply["result"] = server.handle(request)
        except LookupError as err:
            reply["error"] = {"code": -32601, "message": f"unknown method {err}"}
        except Exception as err:  # keep serving
            reply["error"] = {"code": -32603, "message": repr(err)}
        out.write(json.dumps(reply, ensure_ascii=False) + "\n")
        out.flush()


if __name__ == "__main__":
    main()
