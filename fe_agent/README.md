# fe_agent — 用命令行玩 FE8U（原型）

让 AI 不靠看图就能知道战场状态：无界面模拟器（libmgba）直接读游戏内存，打印成文本。

```bash
apt-get install -y libmgba-dev
gcc -O2 -o gbaserv gbaserv.c -lmgba
./fe.py new                 # 开机并开始新游戏
./fe.py skip                # 跳过开场，直到我方回合
./fe.py press A             # 按键
./fe.py state               # 地图 + 单位（--json 输出结构化数据）
./fe.py shot screen.png     # 截图（state 描述不了的界面用它看）
```

默认 ROM 是 `../zh_cli/roms/FE8U.gba`（`--rom` 可改），进度存在 `session.ss`（`--session` 可改）。
`new` 会覆盖已有进度。

## state 输出

- `P/E/N` + 数字：我方/敌方/友军，数字是游戏内单位序号，阵亡后不会重排。
- 其他字符是地形，含义见输出里的 `Terrain:` 行。
- 迷雾章节只列出看得见的敌人和友军。

## 现状

已做：读地图、地形、单位（坐标、能力值、道具、是否已行动）、回合和阶段；发按键；截图。

还没做：
- 语义动作（移动、攻击、待机、结束回合），目前只能按键。
- 判断当前界面（对话、菜单、动画）。
- 可移动范围、攻击范围、战斗预测。
- 原版 FE8U 以外的 ROM。
- 迷雾过滤只按代码逻辑实现，还没在迷雾章节里测过。
