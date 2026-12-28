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
./fe.py end                           # 结束回合，跑完敌方回合
```

单位可以写编号（`P2`）或不重名的名字（`Eirika`）。执行后会列出发生的变化（移动、HP、阵亡、经验、回合）。
所有单位行动完时游戏会自动结束回合，命令会一直跑到下一个我方回合。

- 全部通过按键完成，不写游戏内存；每一步读内存确认。
- 命令报 `error: ... (nothing changed)` 时进度没有保存，可以直接重试别的走法。
- 不指定 `--from` 时，优先选敌人无法反击的格子，其次是有地形加成的格子；不考虑其他敌人的威胁。
- `range` 只算当前道具里的武器射程。

其他命令：`press A B UP ...`（按键）、`run 600`（让游戏跑若干帧）、`shot screen.png`（截图）。

默认 ROM 是 `../zh_cli/roms/FE8U.gba`（`--rom` 可改），进度存在 `session.ss`（`--session` 可改）。
`new` 会覆盖已有进度。

## state 输出

- `P/E/N` + 数字：我方/敌方/友军，数字是游戏内单位序号，阵亡后不会重排。
- 其他字符是地形，含义见输出里的 `Terrain:` 行。
- 迷雾章节只列出看得见的敌人和友军。

## 现状

用上面的命令实际打通过序章（进入第 1 章）。

还没做：
- 占领（第 1 章的胜利条件）、用道具、法杖、救出、交换、访问村庄、商店、出击准备画面。
- 敌人的威胁范围。
- 对话选项、升职选择、道具栏满时的丢弃等弹窗（需要用 `press` / `shot` 处理）。
- 原版 FE8U 以外的 ROM。
- 迷雾过滤只按代码逻辑实现，还没在迷雾章节里测过。
