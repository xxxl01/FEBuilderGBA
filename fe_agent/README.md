# fe_agent — 用命令行玩 FE8（原型）

让 AI 不靠看图就能知道战场状态：无界面模拟器（libmgba）直接读游戏内存，打印成文本。

```bash
apt-get install -y libmgba-dev
gcc -O2 -o gbaserv gbaserv.c -lmgba
./fe.py new                 # 新游戏，默认 Normal（--mode easy 会强制走教程，动作命令用不了）
./fe.py skip                # 跳过开场到我方回合，并关掉战斗动画、调快游戏速度
./fe.py state               # 地图 + 单位（--json 输出结构化数据）
```

## 给 AI 用：MCP 工具

```bash
gcc -O2 -o gbaserv gbaserv.c -lmgba
claude mcp add fe -- python3 $PWD/mcp_server.py      # 汉化版加 -e FE_ROM=/路径/FE8.gba
```

AI 不需要另外查状态。返回内容分三档：

- 动作之后（同一回合内）：发生了什么，以及每个还能行动的单位能做什么；
- 新回合：另加地图和单位列表（含敌方回合的战斗记录 `fight: …`）；
- `look`、新章节：另加完整属性。

工具只给信息，不替 AI 做分析：攻击项列出打谁、用什么武器、能站哪些格子、这些格子还有哪些敌人够得到，
不主动算伤害和命中。`look` 附带单位属性和场上武器的数值（威力、命中、必杀、重量、射程）供 AI 自己算；
要看游戏自己的战斗预测，调 `preview_attack`。
能交谈、开箱、开门时也会列出对象和可站的格子（以游戏菜单实际是否给出为准）；
移动范围按行列出，`!` 表示下回合会被敌人够到；胜利条件带占领点和 Boss 位置。
骑兵/飞行单位用道具、救出、访问等之后还能走，加 `then=X,Y`（攻击和法杖之后不能走）。

工具：`new_game` `next_chapter` `look` `unit_options` `preview_attack` `attack` `move` `wait` `end_turn` `use_item`
`staff` `seize` `rescue` `drop` `talk` `trade` `visit` `chest` `door`，
兜底用的 `screenshot` `press`（只在返回的 STATUS 说看不懂当前画面时用）。
命令行和 MCP 走同一套代码、同一个存档。

## 动作命令

```bash
./fe.py range P2                      # 能走到哪些格子、能打到哪些敌人
./fe.py attack P2 E2 --preview        # 只看游戏算出的战斗预测，不改进度
./fe.py attack P2 E2                  # 攻击；可加 --from 8,5 和 --weapon Rapier
./fe.py move P1 5,5                   # 移动后待机
./fe.py wait P1                       # 原地待机
./fe.py use P2 Vulnerary              # 用道具，可加 --at 8,5 先移动
./fe.py seize P2                      # 主角移动到城门/王座并占领
./fe.py visit P1                      # 访问村庄/民家（chest、door 同理）
./fe.py talk P2 N1                    # 走到旁边对话
./fe.py staff P6 P5                   # 用法杖（见下）
./fe.py rescue P5 P2                  # 救出（背起）相邻单位
./fe.py drop P5 10,5                  # 把背着的单位放到某一格
./fe.py trade P1 P2 --give "Silver Lance" --take Vulnerary   # 交换后该单位待机
./fe.py end                           # 结束回合，跑完敌方回合
```

法杖：`staff 单位 [目标] [--staff 名字] [--from X,Y]`，不给 `--from` 时自动选站位（远程杖按魔力算射程）。

| 法杖 | 写法 |
|---|---|
| 回复、治疗、痊愈、治愈、复原、魔防、援救、沉默、睡眠、狂乱 | `staff P6 目标` |
| 生命之杖 | `staff P6`（不用目标） |
| 传送杖 | `staff P6 目标 --to X,Y` |
| 松明之杖 | `staff P6 --to X,Y` |
| 修理之杖 | `staff P6 目标 --item 道具名` |
| 开锁杖 | `staff P6 X,Y`（门的位置；没测过） |

异常状态（中毒、睡眠、沉默、狂乱）会显示在 `state` 里。对话和剧情自动跳过，不输出内容。

单位可以写编号（`P2`）或不重名的名字（`Eirika`）。执行后会列出发生的变化（移动、HP、阵亡、经验、回合）。
所有单位行动完时游戏会自动结束回合，命令会一直跑到下一个我方回合。

- 全部通过按键完成，不写游戏内存；每一步读内存确认。
- 命令报 `error: ... (nothing changed)` 时进度没有保存，可以直接重试别的走法。
- 不指定 `--from` 时，优先选敌人无法反击的格子，其次是有地形加成的格子；不考虑其他敌人的威胁。
- `range` 还会标出哪些落点下回合会被哪些敌人打到。这是上限估计：守门 Boss 这类原地不动的敌人也按会移动算。
  射程按单位带的武器计算，不含增援。
- 骑兵等用完道具后的“再移动”会原地结束，不能利用剩下的移动力。

其他命令：`press A B UP ...`（按键）、`run 600`（让游戏跑若干帧）、`shot screen.png`（截图）。

默认 ROM 是 `../zh_cli/roms/FE8U.gba`。换 ROM 用 `--rom 路径` 或环境变量 `FE_ROM`：

```bash
export FE_ROM=/path/to/FE8_chinese.gba
./fe.py new
./fe.py skip
./fe.py state
```

支持美版 `BE8E`，以及日版底 `BE8J` 的汉化版（汉字用 `FEBuilderGBA/bin/Debug/config/translate/zh_tbl/FE8.tbl` 解码；
没有翻译过的日版原版没测过）。版本差异集中在 `versions.py`。命令里的道具名、单位名用游戏里显示的文字。

进度按版本分开存（美版 `session.ss`，日版底 `session-BE8J.ss`，`--session` 可改）。`new` 会覆盖已有进度。

## state 输出

- `P/E/N` + 数字：我方/敌方/友军，数字是游戏内单位序号，阵亡后不会重排。
- 其他字符是地形，含义见输出里的 `Terrain:` 行。
- 迷雾章节只列出看得见的敌人和友军。

## 现状

目标是在一个关卡内打完。过关后停住，大地图和出击准备不做。

在游戏里实际执行过：移动、攻击、待机、结束回合、用道具、占领（序章和第 1 章整章打通），
访问、交换、救出、放下（第 1 章），对话（第 2 章），除开锁杖外的全部法杖（汉化版第 2 章；回复之杖以外的杖是测试时改内存塞给单位的）。

还没做或没验证：
- `chest`、`door` 写了但没跑过（前三关没有宝箱和门）。
- 商店、竞技场、运输队、盗取、舞蹈/演奏、变身。
- 对话中的选项、升职选择、道具栏满时的丢弃等弹窗（需要用 `press` / `shot` 处理）。
- FE8 以外的作品，以及改了内存布局或系统的改版。
- 汉化版上跑过：移动、攻击、待机、结束回合、用道具（仅被拒绝的情况）、占领、访问、交换、救出、放下；对话只在美版跑过。
- 迷雾过滤只按代码逻辑实现，还没在迷雾章节里测过；`range` 的威胁计算也只考虑看得见的敌人。
