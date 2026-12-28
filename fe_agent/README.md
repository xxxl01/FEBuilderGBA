# fe_agent — 用命令行玩 FE8U（原型）

让 AI 不靠看图就能知道战场状态：无界面模拟器（libmgba）直接读游戏内存，打印成文本。

```bash
apt-get install -y libmgba-dev
gcc -O2 -o gbaserv gbaserv.c -lmgba
./fe.py new                 # 新游戏，默认 Normal（--mode easy 会强制走教程，动作命令用不了）
./fe.py skip                # 跳过开场到我方回合，并关掉战斗动画、调快游戏速度
./fe.py state               # 地图 + 单位（--json 输出结构化数据）
```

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
./fe.py staff P6 P5                   # 用法杖；远程法杖要自己给 --from
./fe.py rescue P5 P2                  # 救出（背起）相邻单位
./fe.py drop P5 10,5                  # 把背着的单位放到某一格
./fe.py trade P1 P2 --give "Silver Lance" --take Vulnerary   # 交换后该单位待机
./fe.py end                           # 结束回合，跑完敌方回合
```

单位可以写编号（`P2`）或不重名的名字（`Eirika`）。执行后会列出发生的变化（移动、HP、阵亡、经验、回合）。
所有单位行动完时游戏会自动结束回合，命令会一直跑到下一个我方回合。

- 全部通过按键完成，不写游戏内存；每一步读内存确认。
- 命令报 `error: ... (nothing changed)` 时进度没有保存，可以直接重试别的走法。
- 不指定 `--from` 时，优先选敌人无法反击的格子，其次是有地形加成的格子；不考虑其他敌人的威胁。
- `range` 还会标出哪些落点下回合会被哪些敌人打到。这是上限估计：守门 Boss 这类原地不动的敌人也按会移动算。
  射程按单位带的武器计算，不含增援。
- 骑兵等用完道具后的“再移动”会原地结束，不能利用剩下的移动力。

其他命令：`press A B UP ...`（按键）、`run 600`（让游戏跑若干帧）、`shot screen.png`（截图）。

默认 ROM 是 `../zh_cli/roms/FE8U.gba`（`--rom` 可改），进度存在 `session.ss`（`--session` 可改）。
`new` 会覆盖已有进度。

## state 输出

- `P/E/N` + 数字：我方/敌方/友军，数字是游戏内单位序号，阵亡后不会重排。
- 其他字符是地形，含义见输出里的 `Terrain:` 行。
- 迷雾章节只列出看得见的敌人和友军。

## 现状

目标是在一个关卡内打完。过关后停住，大地图和出击准备不做。

在游戏里实际执行过：移动、攻击、待机、结束回合、用道具、占领（序章和第 1 章整章打通），
访问、交换、救出、放下（第 1 章），法杖、对话（第 2 章）。

还没做或没验证：
- `chest`、`door` 写了但没跑过（前三关没有宝箱和门）。
- 商店、竞技场、运输队、盗取、舞蹈/演奏、变身。
- 对话中的选项、升职选择、道具栏满时的丢弃等弹窗（需要用 `press` / `shot` 处理）。
- 原版 FE8U 以外的 ROM。
- 迷雾过滤只按代码逻辑实现，还没在迷雾章节里测过；`range` 的威胁计算也只考虑看得见的敌人。
