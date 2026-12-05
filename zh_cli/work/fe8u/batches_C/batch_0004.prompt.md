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

1. 先顺读同一条的所有片段，弄清人物在命令、求助、质问还是安抚。保留事件、立场、称谓和语气。在每个 `¶` 片段内按中文语序组织句子，可以重排短句、把被动句改成主动句，省略上下文已经交代的主语。源文的断行无需照搬。
2. 对白要能顺口念出来。危急时先说动作和结果，长句拆成短句。上级发令简洁，下属回话看场合保留敬称，熟人之间少用书面套话。避免逐字搬运英语里的代词、连接词、口头禅和重复称呼。禁止给所有人物统一加古风词、语气词或现代网络用语。
3. 按中文语气决定标点。普通陈述用句号，发问用问号，呼喊或强烈情绪才用叹号。句中只有确实停顿、迟疑或话未说完才用 `……`，被打断时可用 `——`。`？！` 留给明确的惊问。吞吐优先用短停顿表达，避免照抄 `W-wait` 一类连字符。标点用中文形式，中文标点前后不加西文空格。
4. 术语、人名、按键和指令按术语表统一。术语表缺项时，在回复末尾用 `# 新词: 英文=中文; 英文=中文` 提交候选。数字保留阿拉伯数字。
5. 对话和旁白写到意思完整为止。菜单和按钮使用短标签，通常 2–6 字。系统提示交代结果，教程先说按键或操作，再交代效果。
6. 如果条目附有 `现译`，逐段核对原文后通读一次，重点改生硬句式、机械停顿、连用标点和口吻问题。现译顺口且准确的片段可以原样交回。交回该条完整内容和原来的片段数。

对白示例（格式以正式输出为准）

| 场景 | 初稿 | 润色 |
|---|---|---|
| 哨兵急报 | 指挥官！我需要告知您，他们正在向大门发起进攻！ | 长官！他们攻到大门了！ |
| 同伴追问 | 等、等等！你打算独自一个人进去吗？！ | 等等。你要一个人进去？ |
| 安抚伤员 | 你必须相信我，我会让你安全地离开这里…… | 放心，我带你出去。 |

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

## 待翻译条目（共 12 条）

#08df [8段] N Once cleared, battle sites become @0080@0021bases@0080@0021.  You can @0080@0021manage items@0080@0021 on any base. ¶ ⟨0002⟩ To manage items, place the cursor on your  character icon. ¶ Then, press the A Button to bring up the @0080@0021Manage Items@0080@0021 command. ¶ Choose Manage Items to trade possessions with your supply convoy or with other units. ¶ ⟨0002⟩ Some map areas have @0080@0021shops@0080@0021 and @0080@0021armories@0080@0021. ¶ To see if a base has a shop or an armory, move the cursor to that base. ¶ For example, in Ide, where Eirika is now, there is an @0080@0021armory@0080@0021. ¶ Check the corner of the screen for the @0080@0021base name@0080@0021 and any @0080@0021shop icons@0080@0021.
#08e0 [4段] N Eirika and company pursue the thief who  stole her bracelet. ¶ ⟨0080@0004⟩ Their chase leads them into the mountains, where Bazba's Bandits pillage at will. ¶ ⟨0080@0004⟩ Eirika cannot ignore her countrymen's pleas  for help. ¶ She leads her group in search of the  bandits' stronghold.
#08e1 [4段] N With her bracelet recovered, Eirika sets out with renewed determination. ¶ ⟨0080@0004⟩ Passing through the ancient forest Za'ha  brings them close to Grado's border. ¶ As they near the town of Serafew, Eirika's fears are assuaged by the lack of troops. ¶ ⟨0080@0004⟩ But never-before-seen terrors crawl in the  shadows of the trees.
#08e2 [7段] N An ominous wave of dark creatures washes  over the continent... ¶ ⟨0080@0004⟩ Eirika's journey to find her brother, Ephraim,  grows ever more perilous. ¶ Still, she presses on despite the danger.  Her will is strong. ¶ ⟨00020080@0004⟩ The town of Serafew, located on the border  of Renais and Grado. ¶ ⟨0080@0004⟩ The people of both countries have long used  the town as a meeting place. ¶ It stands as testimony to the friendship the  two nations have shared these many years. ¶ Now, however, Serafew is teeming with  Grado troops.
#08e3 [6段] N Eirika suppresses her feelings of unease  and continues to search for her brother. ¶ ⟨0080@0004⟩ Passing through Serafew, the group crosses  into the Grado Empire. ¶ ⟨0002⟩ From here forward, there is no doubt that they are walking through hostile territory. ¶ ⟨0080@0004⟩ In hopes of avoiding unnecessary trouble, ¶ Eirika and company head for a sparsely populated region of Grado. ¶ ⟨0080@0004⟩ However, it is too late. Their movements are  already being tracked.
#08e4 [7段] N Rumors say that Ephraim has been defeated  and taken prisoner. ¶ Now Eirika must find a way to rescue her  brother from beneath enemy eyes. ¶ ⟨0080@0004⟩ Eirika's company rushes toward Castle  Renvall, where Ephraim is being held. ¶ ⟨0080@0004⟩ Surrounded by lakes, Renvall is a natural fortress, all but unassailable. ¶ A lone bridge, held by the enemy, is its only entrance. ¶ ⟨0002⟩ Eirika has only one choice. ¶ ⟨0080@0004⟩ Eirika decides to confront Grado's soldiers  head on...
#08e5 [12段] N The @0080@0021Tower of Valni@0080@0021 has appeared to the east of Castle Frelia on the world map. ¶ Once held by Grado's troops, it has become home to a host of @0080@0021dark creatures@0080@0021. ¶ Battling these monstrosities is a good  way for units to gain strength. ¶ Try using the tower as a training area  to gain extra experience. ¶ ⟨0002⟩ Be aware: you cannot save your battle  preparations for tower skirmishes. ¶ Once you clear a tower map, you'll have  access to the next floor. ¶ Each floor is more difficult than the last,  so come prepared! ¶ ⟨0002⟩ Dark creatures also may appear on other  bases on the world map. ¶ To engage these demons in combat, ¶ simply place the cursor on their location  and press the A Button. ¶ ⟨0002⟩ If the battle goes poorly and you're in  danger of losing units, ¶ use the @0080@0021retreat@0080@0021 command on the map  menu to withdraw your troops.
#08e6 [7段] N Eirika chooses to travel by sea to the  theocracy of Rausten. ¶ ⟨0080@0004⟩ Her search for a ship leads her to Port Kiris  in Carcino. ¶ ⟨0080@0004⟩ Carcino is a young nation ruled by a council of merchants, and it is an ally of Frelia. ¶ ⟨0080@0004⟩ Carcino council leader Klimt, a staunch  opponent of Grado's imperialistic actions, ¶ ⟨0080@0004⟩ has pledged Carcino's support to Frelia in  this conflict. ¶ ⟨0080@0004⟩ Prince Innes also intends to pass through  Carcino on his way to Jehanna. ¶ Eirika believes there is nothing to fear  in Carcino, but she is wrong.
#08e9 [7段] N Jehanna, home of dancing white sands. ¶ This largely barren desert nation is infamous  for its mercenary forces. ¶ ⟨0080@0004⟩ In accordance with her husband's dying wish,  the beautiful Ismaire rules Jehanna. ¶ The Queen of the White Dunes governs  Jehanna with grace and honor. ¶ When he was young, her son left Jehanna. His whereabouts remain unknown. ¶ ⟨0080@0004⟩ After passing through Caer Pelyn, Eirika  arrives in Jehanna. ¶ There, she finds the nation embroiled in  combat with Grado's forces.
#08ea [6段] N Thanks to the arrival of reinforcements from Princess L'Arachel of Rausten, ¶ ⟨0080@0004⟩ Eirika and her allies successfully repel the  Grado invaders. ¶ ⟨0080@0004⟩ Still, Jehanna Hall remains under siege, on  the edge of ruin. ¶ ⟨0080@0004⟩ En route, Eirika learns that the hall has  indeed been captured by Grado. ¶ ⟨0080@0004⟩ To rescue Queen Ismaire and recover  Jehanna's Sacred Stone, ¶ Eirika leads an assault on the royal hall.
#08eb [5段] N Jehanna Hall has capitulated to Grado's  forces and the Knights of Rausten, ¶ who rode to Jehanna's aid, have been routed  by General Valter. ¶ ⟨0080@0004⟩ On their own again, Eirika and company flee  into the desert. ¶ ⟨0080@0004⟩ Without mercy, Generals Valter and Caellach  come hunting. ¶ ⟨0080@0004⟩ Eirika is soon brought to ground. Enemy forces close in on all sides.
#08ec [5段] N The capital of Renais. ¶ After the twins' absence, seeing their home ruined by war brings them terrible grief. ¶ ⟨0080@0004⟩ Orson, a former Knight of Renais, had been  assigned to guard Castle Renais. ¶ However, he switched allegiances, betraying  his oaths of loyalty to his homeland. ¶ ⟨0080@0004⟩ Eirika marks her homecoming by vowing to see  Renais healed.
