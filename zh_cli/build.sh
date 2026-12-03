#!/bin/bash
# 用法: ./build.sh            把 work/fe8u/accepted 里已通过校验的译文合并，从干净的 roms/FE8U.gba 构建 work/fe8u/out.gba
# 依赖: python3, Pillow, 字体 wqy-zenhei (apt install fonts-wqy-zenhei)
set -e
cd "$(dirname "$0")"
W=work/fe8u
python3 -I scripts/trk.py merge $W/src.jsonl $W/accepted $W/merged.jsonl
python3 -I fegba.py build roms/FE8U.gba $W/merged.jsonl $W/out.gba --tbl $W/project.tbl \
  --font /usr/share/fonts/truetype/wqy/wqy-zenhei.ttc --font-index 1 --size 12 --width 12 --dy 1
python3 -I fegba.py check $W/out.gba $W/merged.jsonl --tbl $W/project.tbl --max-width 193 | tail -3
