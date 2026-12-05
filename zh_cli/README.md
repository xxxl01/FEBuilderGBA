# fegba — GBA 火焰纹章三部作（FE6/FE7/FE8）及改版的命令行汉化工具

**不依赖任何现成汉化版、不需要 GUI。** 只要有目标 ROM（原版或改版），就能走完：
识别 → 导出文本 → 翻译 → 打补丁并导入 → 生成字库 → 检查 → 模拟器验证。

逻辑移植自 FEBuilderGBA（GPL3）：`FETextDecode/FETextEncode`、`PatchForm`（BIN/JUMP 补丁）、`FontForm`。
`patches/` 里是从 FEBuilderGBA 拷来的几个 BIN 补丁（Anti-Huffman、DrawMultiByte），同为 GPL3。

> 已在 **FE8U** 上端到端验证（模拟器里中文旁白正确显示、多行、翻页、控制码正常）。
> FE6 / FE7J / FE7U / FE8J 的常量和补丁已内置，但**没有 ROM 可测，未验证**。

## 依赖
Python ≥3.9 + Pillow。字库默认用 Unifont（`/usr/share/fonts/opentype/unifont/unifont.otf`），可用 `--font` 换成任意 TTF/OTF。
模拟器验证（可选）：`apt-get install libmgba-dev`，然后 `gcc -O2 -o emu/gbashot emu/gbashot.c -lmgba`。

## 通用流程（对任意 ROM 都一样）

```bash
# 0. 识别：游戏版本、文本引擎状态、可用空闲空间
python3 -I fegba.py info  ROM.gba

# 1. 导出所有文本：每行一条 {"id":..,"src":"原文","dst":""}
python3 -I fegba.py export ROM.gba work/src.jsonl

# 2. 翻译：只填 dst，其它不动（可以只翻一部分，没填的保持原文）
#    规则见下文「控制码」

# 3. 构建：自动打补丁 + 导入译文 + 生成字库。始终从【干净底包】构建，结果是确定的
python3 -I fegba.py build ROM.gba work/src.jsonl out.gba --tbl work/project.tbl

# 4. 检查：行宽、缺字
python3 -I fegba.py check out.gba work/src.jsonl --tbl work/project.tbl --max-width 224

# 5. 模拟器验证（无界面截图）
emu/shot.sh out.gba "wait 600; press START 5; wait 200; shot a"
```

`project.tbl` 是字符到码位的映射表（FEBuilderGBA 同格式，十六进制键+TAB+字符）。**要和译文一起保存**：
它保证多次构建码位不变，`export --tbl` 能用它把已翻译的 ROM 读回成文本；格式与 FEBuilderGBA 的 tbl 兼容（未实测导入 FEBuilderGBA）。

### `build` 内部做了什么
1. **补丁**：按 ROM 版本应用 `Anti-Huffman`（译文不再受 Huffman 字典限制）；U 版再应用 `DrawMultiByte`（让英文版引擎能画双字节字符）。已打过的自动跳过。
2. **字符集**：扫描所有 `dst` 里的非 ASCII 字符，分配码位（SJIS 形状的 `(lead,trail)`）。
3. **文本**：每条译文编码成「非 Huffman」字节串，写入空闲区，指针改成 `0x88000000+偏移`（最高位=非 Huffman）。
4. **字库**：为每个字符在 *serif*（对话）和 *item*（菜单/道具）两套字库各插入一个 16×16、2bpp 的节点，挂到哈希链上。
5. 输出 ROM 和 tbl。

## 按底包语言分两条路线
| 底包 | 文本 | 路线 |
|---|---|---|
| **U 版**（FE7U、FE8U、绝大多数英文改版） | 单字节拉丁 | 补丁 Anti-Huffman + DrawMultiByte，再加汉字字模 ← **本工具已实现** |
| **J 版**（FE6、FE7J、FE8J） | 本来就是双字节 | 理论上不需要 DrawMultiByte，只补字库并映射码位（`build` 已写成自动跳过 DrawMultiByte，字库沿用同一套哈希链格式）——**这条路线是按 FEBuilder 源码推导的，尚未实测** |

改版几乎都基于这几个底包，文件头 `0xAC` 的 4 字节游戏码决定版本（`BE8E`=FE8U，`BE8J`=FE8J，`AE7E`=FE7U，`AE7J`=FE7J，`AFEJ`=FE6）。
`info` 会告诉你这个改版是否已经打过 Anti-Huffman / DrawMultiByte / UTF-8 补丁。

## 控制码（翻译时必须原样保留）
导出的文本里，不可见的引擎控制字节写成 `@XXXX`（4 位十六进制），真实的 `@` 字符写成 `@0040`。

| 码 | 含义（已在模拟器中观察确认的标 ✔） |
|---|---|
| `@0001` | 换行 ✔ |
| `@0003` | 等待按键后翻页/清屏 ✔ |
| `@0002` `@0004` `@0005` `@001F` | 其他等待/停顿类，按原文位置保留 |
| `@0008`–`@000F` | 说话人位置（头像出现的位置） |
| `@0010@xxxx` | 头像 ID |
| `@0080@xxxx` | 扩展命令 |

做法：**让译文的控制码序列和原文完全一致，只替换控制码之间的文字**。

## 踩过的坑（都已在代码里处理）
- 写文本指针时是 `0x88000000 + 偏移`，不是 `0x88000000 + 0x08000000 + 偏移`。写错会显示成乱码 `1`。
- 码位 `0x8140`（SJIS 全角空格）被引擎当空白处理，**该码位的汉字会不显示**。因此分配从 `0x88xx` 开始，避开 `0x81–0x87` 符号区；可用 6580 个码位。
- 文本里存在真实的 `0x7F` 字节（特殊字形），导出时必须转义成 `@007F`。
- 字库节点必须 4 字节对齐（引擎用 `ldr` 读指针）。
- 对 FE8U 全部 3403 条文本做「导出→导入」往返，字节级完全一致。

## 目前还没做（真正完整汉化还需要）
- 不在文本表里的字符串（ROM 里直接嵌的 C 字符串）。
- 图片里的文字：标题画面、章节标题图、主菜单图标字（需要改图）。
- 菜单/状态界面的排版和宽度调整（`check` 只看对话行宽，不知道每个场景的框宽）。
- 战斗中的技能/特殊文本、改版自带的额外文本（需要按改版逐个看）。
- UTF-8 路线（`DrawUTF8` 补丁）未接入。

## 仓库布局（多人 / 多模型协作都靠这些文件，不依赖任何会话上下文）
```
zh_cli/
  fegba.py            主工具：info / export / build / check
  build.sh            一键：合并已通过的译文 → 从干净底包构建 work/fe8u/out.gba
  roms/FE8U.gba       干净的美版底包（构建永远从它开始）
  work/fe8u/src.jsonl 导出的全部英文原文（{id,src,dst}）
  work/fe8u/accepted/ 已通过校验的译文（acc_*.txt 等，每行 `#id 片段 ¶ 片段…`）
  work/fe8u/batches/  已生成的翻译批次（每个文件自带说明+术语表+条目）
  glossary/fe8u.tsv   术语表
  TRANSLATE.md        给翻译模型的说明
  scripts/trk.py      批次协调：status / batch / check / accept / merge
  patches/            Anti-Huffman、DrawMultiByte 等补丁（取自 FEBuilderGBA，GPL3）
  emu/                mGBA 无界面截图脚本
```

## 翻译步骤（通用流程，不依赖任何现成汉化版）
译文只能从原文逐条翻。在 `zh_cli/` 下：

```bash
python3 -I scripts/trk.py status work/fe8u/src.jsonl work/fe8u/accepted     # 总数 / 已完成 / 剩余
python3 -I scripts/trk.py batch  work/fe8u/src.jsonl work/fe8u/accepted work/fe8u/batches --size 25 --count 4
#  把一个 batch_XXXX.prompt.md 整个交给翻译模型，回复存成 reply.txt
python3 -I scripts/trk.py accept work/fe8u/src.jsonl work/fe8u/accepted reply.txt   # 通过的入库，不通过的写到 reply.txt.rej
./build.sh                                                                   # 合并并构建
git add work/fe8u/accepted && git commit && git push                         # 协作者拉取即可接着做
```

- 校验项：片段数必须与原文一致、红字标记 `@0080@0021` 数量/种类一致、不得出现 `@XXXX`/`⟨⟩`、不得原样抄原文。控制码、换行、翻页由程序按原文模板补回。
- 被 `.rej` 退回的条目，把它们连同 `TRANSLATE.md` 重新交给模型。
- 术语表 `glossary/fe8u.tsv` 只适用于 FE8U；换改版需要重建。
- `work/fe8u/project.tbl`（字符→码位表）构建后会生成；要提交，才能保证多人构建码位一致。
- 模拟器验证：`gcc -O2 -o emu/gbashot emu/gbashot.c -lmgba`（需 libmgba-dev），`emu/story.sh work/fe8u/out.gba 400`。
- 已知未做：开场黑屏序章文字（不在文本表内）、图片文字、ROM 内嵌 C 字符串。

### 已验收对白的润色

润色批次同时列出原文和现译。可以按 ID 范围或文本类型分批，回复格式和验收规则沿用首译的格式。`accept --review` 把通过验收的改动写到 `accepted/reviewed/`，构建时优先采用这里的译文。

```bash
python3 -I scripts/trk.py batch work/fe8u/src.jsonl work/fe8u/accepted work/fe8u/review --review --kind D
python3 -I scripts/trk.py accept work/fe8u/src.jsonl work/fe8u/accepted reply.txt --review
./build.sh
```

`build.sh` 默认用文泉驿正黑点阵版绘制汉字，并启用 `--pixel-punctuation` 生成常用中文标点。标点保留原有全角码位。省略号和破折号使用紧凑字宽，成对排版。

FE8U 的 `--system-outline` 单独生成系统字库，字面用索引 2，描边用索引 3。默认菜单调色板会将它们显示为白字加深色边，其他文本状态仍由游戏选择原来的颜色。
