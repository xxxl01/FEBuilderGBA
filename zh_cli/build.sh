#!/bin/bash
# 用法: ./build.sh            把 work/fe8u/accepted 里已通过校验的译文合并，从干净的 roms/FE8U.gba 构建 work/fe8u/out.gba
# 依赖: python3, Pillow, 字体 wqy-zenhei (apt install fonts-wqy-zenhei)
set -e
FONT=/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc
# 点阵版"Sharp"在 ttc 里的序号随系统不同，按名字找（用 Mono/普通版会导致笔画残缺）
IDX=$(python3 -I -c "from PIL import ImageFont;import sys
for i in range(6):
  try:
    if 'Sharp' in ImageFont.truetype(sys.argv[1],12,index=i).getname()[0]: print(i);break
  except Exception: break" $FONT)
[ -n "$IDX" ] || { echo "找不到 WenQuanYi Zen Hei Sharp 字体 (apt install fonts-wqy-zenhei)"; exit 1; }
cd "$(dirname "$0")"
W=work/fe8u
FONTX="${FONTX:---shadow 1}"   # 额外字体参数；默认浅灰阴影（--shadow 1），要关闭阴影：FONTX=" " ./build.sh
python3 -I scripts/trk.py merge $W/src.jsonl $W/accepted $W/merged.jsonl
python3 -I fegba.py build roms/FE8U.gba $W/merged.jsonl $W/out.gba --tbl $W/project.tbl \
  --font $FONT --font-index $IDX --size 12 --width 12 --dy 0 --pixel-punctuation --system-outline $FONTX
python3 -I fegba.py check $W/out.gba $W/merged.jsonl --tbl $W/project.tbl --max-width 193 | tail -3
