# 翻译任务说明（给负责翻译的模型）

你在把《火焰纹章 圣魔之光石》（GBA，英文版）的游戏文本翻译成**简体中文**。下面是你要处理的一批条目。
你只需要“看原文，写译文”。控制码、换行、翻页、头像位置都由后续工具按原文自动补回，**你不要写它们**。

## 输入格式
每条形如：

```
#093d [3段] N 片段一 ¶ 片段二 ¶ 片段三
#0954 [4段] D ⟨00090010@0102⟩ 片段一 ¶ ⟨000B⟩ 片段二 ¶ …
```

- `#093d` 是条目编号（十六进制）。**原样抄回**。
- `[3段]` 表示这条有几个片段。你的译文必须**恰好**有这么多个片段。
- 片段之间用 ` ¶ `（空格+¶+空格）分隔。一个片段通常是一句话或一个气泡，**一对一翻译，不要合并、拆分、增删**。
- 类型：`D` = 对话（人物说话，口语、符合人物身份）；`N` = 旁白/教程说明（书面、清晰）；`P` = 菜单/系统短文本（尽量简短，常对应界面里很小的框）。
- `⟨…⟩` 里是控制码，只是给你看上下文（例如谁在说话），**不要写进译文**。
- 片段里如果有 `@0080@0021` 这类标记（成对出现，包住一个词，表示红字高亮），**原样保留，并放在译文里对应词语的前后**，数量和种类都不能变。`@0040` 表示字符 `@`，也原样保留。

## 输出格式（非常重要）
只输出译文行，一条一行，不要任何解释、不要代码块、不要空行：

```
#093d 译文片段一 ¶ 译文片段二 ¶ 译文片段三
```

## 翻译要求
1. 忠实原文，不漏译、不添加原文没有的内容；语气和人物性格要保留（国王威严、少年莽撞、盗贼油滑等）。
2. **术语和人名必须严格按术语表**。术语表里没有的新专有名词：音译或意译后，在你回复的**最后**另起一行写 `# 新词: 英文=中文; 英文=中文`（以 `#` 开头但不要写成条目编号格式），由人来决定是否采用。
3. 用中文全角标点：，。！？：；“”……——。省略号写 `……`，不要写 `...`。数字保留阿拉伯数字。
4. 每个片段长度控制在和原文相当的范围，避免明显拉长；`P` 类短文本越短越好（界面框很小），能用 2–6 个字就不要更长。
5. 按键、指令用术语表里的叫法（A键、十字键、交换、救出……）。
6. 不要把英文口头禅直译成不自然的中文；要读起来像中文游戏里的话。
7. 遇到原文里的人名首字母缩写、拟声词，按中文习惯处理。

## 示例

输入：
```
#094d [2段] N You can use the @0080@0021vulnerary@0080@0021 you received right away. ¶ Select the @0080@0021vulnerary@0080@0021 from your @0080@0021items@0080@0021 and use it.
#0976 [1段] N Press the A Button and select @0080@0021drop@0080@0021.
#096c [4段] D ⟨000C0010@015A00090010@FFFF000C⟩ Hm? What is it? What's all the ruckus? ¶ What? B-bandits?! ¶ Spread the word, everyone! Close the village gates! ¶ Thank you for your warning. Please, accept this small token.
#0148 [1段] P LV
```
输出：
```
#094d 刚收到的@0080@0021伤药@0080@0021可以立刻使用。 ¶ 从@0080@0021物品@0080@0021中选择@0080@0021伤药@0080@0021并使用吧。
#0976 按下A键，选择@0080@0021放下@0080@0021。
#096c 嗯？怎么了？外面吵什么呢？ ¶ 什么？山、山贼？！ ¶ 大家快通知所有人！关上村门！ ¶ 谢谢你的警告。请收下这点心意。
#0148 等级
```

## 术语表（必须遵守）

```
Eirika	艾瑞珂	人名
Ephraim	伊弗列姆	人名
Seth	塞思	人名
Franz	弗朗茨	人名
Gilliam	吉利安姆	人名
Moulder	摩达	人名
Vanessa	瓦内萨	人名
Ross	罗斯	人名
Neimi	梅米	人名
Colm	科曼	人名
Garcia	加西亚	人名
Innes	希尼亚斯	人名
Lute	露忒	人名
Natasha	娜塔莎	人名
Cormag	库格	人名
Forde	弗鲁迪	人名
Kyle	凯尔	人名
Amelia	阿米莉娅	人名
Artur	阿斯雷	人名
Gerik	杰斯特	人名
Tethys	特缇斯	人名
Marisa	玛莉卡	人名
Saleh	塞勒夫	人名
Ewan	尤恩	人名
L'Arachel	拉切尔	人名
Dozla	多兹拉	人名
Rennac	雷纳克	人名
Duessel	杜塞尔	人名
Myrrh	梅尔	人名
Knoll	诺鲁	人名
Joshua	约书亚	人名
Syrene	西蕾尼	人名
Tana	塔娜	人名
Lyon	利昂	人名
Orson	奥尔森	人名
Glen	格伦	人名
Selena	塞莱娜	人名
Valter	沃尔塔	人名
Riev	阿维	人名
Caellach	凯瑟达	人名
Fado	法德	人名
Ismaire	依修梅娅	人名
Hayden	海登	人名
Morva	穆尔瓦	人名
Breguet	普利肯	人名
Pablo	巴勃罗	人名
Carlyle	卡莱尔	人名
Vigarde	彼加尔德	人名
Fomortiis	弗德斯	人名
Bazba	帕滋帕	人名
Tirado	提拉多	人名
Saar	萨尔	人名
Renais	鲁内斯	地名
Frelia	弗雷利亚	地名
Jehanna	贾哈那	地名
Rausten	罗斯顿	地名
Grado	古拉德	地名
Carcino	卡尔奇诺	地名
Magvel	玛基·维尔	地名
Mulan	缪兰	地名
Serafew	塞雷非尤	地名
Ide	依姆	地名（依姆村）
Port Kiris	基利斯	地名
Renvall	雷巴尔	地名
Za'ha Woods	撒巴古森	地名
Caer Pelyn	珀卡拉之里	地名
Darkling Woods	暗之树海	地名
Hamill Canyon	巴米尔溪谷	地名
Tower of Valni	威鲁尼之塔	地名
Taizel	塔塞尔	地名
Rigwald	里格瓦尔德	地名（要塞）
Sacred Stones	圣石	术语
Dark Stone	暗之石	术语
Fire Emblem	火焰纹章	术语（指古拉德圣石的旧称）
Demon King	魔王	术语
Great Dragon	大龙神	术语
Manakete	龙族	术语
Sacred Twins	圣双子	术语
Lunar Brace	月之腕轮	道具
Solar Brace	太阳之腕轮	道具
Tiger Eye	虎目石	宝石将军称号
Moonstone	月长石	宝石将军称号
Sunstone	日长石	宝石将军称号
Obsidian	黑曜石	宝石将军称号
Hero Crest	英雄之证	道具
Knight Crest	骑士勋章	道具
Vulnerary	伤药	道具
Journeyman	年轻的战士	职业
Fighter	战士	职业
Pirate	海盗	职业
Hero	勇者	职业
Warrior	勇士	职业
storage / supply convoy	运输队	系统
A Button	A键	按键
B Button	B键	按键
R Button	R键	按键
Control Pad	十字键	按键
cursor	光标	系统
seize	占领	指令
Trade	交换	指令
Rescue	救出	指令
Drop	放下	指令
Visit	访问	指令
Talk	交谈	指令
Staff	杖	武器类
Silenced	封印	状态异常（译文写作“封印状态下”）
Refresh	活力	“活力杖”（Refresh 杖，给予再行动）
Sacred Dragon	圣龙	音乐室曲目名
Palace Silezia	西莱西亚宫	音乐室曲目名（宫殿）
Sound Room	音乐室	系统菜单
Traveler	旅人	同行者，救出或交接对象
Treasure	宝物	宝箱中的道具（不可丢弃、出售）
Ballista	大弩	攻城武器
Inventory	物品	统一用“物品”，不用“背包”
unit / character	人物	统一用“人物”，不用“角色”“单位”
```

## 待翻译条目（共 15 条）

#090a [2段] D ⟨00090010@01420009⟩ I am Valter, the Moonstone, Grado's finest general! ¶ ⟨0002⟩ And you're just a corpse who does not know he is dead.
#090b [2段] D ⟨00090010@01040009⟩ Ahhh... ¶ ⟨0002⟩ No!
#090c [4段] D ⟨000C0010@0142000C⟩ Such terrible wounds, and still he holds to his duty? ¶ How entertaining. ¶ Fly away, little man. Fly away. Try to outrun death. ¶ More time to savor the hunt... and the kill.
#090e [2段] D ⟨00090010@01040009⟩ Once we cross that bridge, we will be in Frelia, near Border Mulan. ¶ Let us proceed, Princess Eirika.
#090f [3段] D ⟨00090010@0102000C0010@0104000C⟩ Your Highness, I won't lie to you. This will not be an easy ride. ¶ Please, take this rapier. If something should happen to me, ¶ you must continue to Frelia, alone if need be.
#0910 [6段] D ⟨000C0010@0130000C⟩ You there! Renais dogs! Where do you think you're going? ¶ ⟨000C0011000A0010@010200080010@01040008⟩ Grado's men... ¶ Stand back, Princess Eirika. ¶ ⟨000A⟩ It's all right, Seth. ¶ My brother has taught me something of swordplay. ¶ I will stand with you.
#0911 [3段] D ⟨000C0010@010200090010@01040009⟩ Princess Eirika! ¶ ⟨000C⟩ I'm fine. His axe was slow, and I was quick. ¶ Now it's my turn!
#0912 [1段] D ⟨000C0010@010200090010@01040009⟩ I'll hold the rest of them here. Please, Princess--to Frelia!
#0913 [1段] D ⟨00090010@01040009⟩ All that's left is their leader...
#0914 [2段] D ⟨000C0010@0130000C⟩ What was that? Do you think you can take me, wretched lordling? ¶ Come! It's time you high-and-mighty knights learned to respect a true warrior!
#0915 [5段] D ⟨000C0010@0104000C⟩ Urgh... ¶ ⟨000C001100090010@01020009⟩ Seth! ¶ His wounds must be worse than he let on... ¶ ⟨00090011000C0010@0130000C⟩ Time to die! ¶ ⟨000C001100090010@01020009⟩ Stop! Face me, if you have the steel!
#0916 [1段] D ⟨00090010@01300009⟩ You will be the first to die!
#0917 [1段] D ⟨00090010@01300009⟩ What? How?
#0918 [16段] D ⟨00090010@0104000C0010@01020009⟩ Princess, are you injured? ¶ ⟨000C⟩ What? ¶ Oh, no... ¶ ⟨0005⟩ I'm fine, Seth. ¶ ⟨0009⟩ But you look so pale... ¶ ⟨000C⟩ I'm fine... Fine. ¶ ...This is war, isn't it? ¶ It's not at all like the games I used to play with my brother or Lyon. ¶ I never thought-- I didn't know it would be this...savage. ¶ Are words useless? Is strength all that matters? It's so sad... ¶ Why would the Grado Empire do this? To what end would they start a war? ¶ ⟨0009⟩ Princess... ¶ ⟨000C⟩ ...Don't worry, Seth. I won't give in to sorrow. ¶ Let's get moving. ¶ I'm not broken, and I won't stop until I see Renais restored. ¶ I won't stop until I'm reunited with my father and brother.
#0929 [8段] D ⟨00090010@016A000C0010@012C0009⟩ Princess Tana! Grado's forces are approaching! ¶ ⟨000C⟩ What? So soon? Ah, we've had no time! ¶ ⟨0009⟩ Milady, we lack the arms to defend this place. You must return to Castle Frelia. ¶ ⟨000C⟩ I can't! Not yet. We haven't found Eirika and her companions yet. ¶ Eirika is my friend, and she needs my help. I won't abandon her. ¶ Oh, I know! Go and ask Father-- I mean King Hayden for more troops. ¶ ⟨0009⟩ Yes, Your Highness! ¶ ⟨00090011000C⟩ Eirika, please be safe.
