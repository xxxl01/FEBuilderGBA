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

#0922 [4段] N On this map you need to defeat O'Neill, the enemy leader, to win. ¶ The @0080@0021objective@0080@0021 is displayed at the  corner of the screen. ¶ Your objective changes from map to map, which may change your approach. ¶ Check your objective before deciding your strategy. Now, attack the enemy!
#0923 [1段] N Place the cursor on @0080@0021Eirika@0080@0021 and press the @0080@0021A Button@0080@0021.
#0924 [1段] N The cursor is now on Eirika. Press the @0080@0021A Button@0080@0021.
#0925 [1段] N Move next to the enemy and press the @0080@0021A Button@0080@0021.
#0926 [9段] N The @0080@0021combat information window@0080@0021 is open again. ¶ Do you see @0080@0021Hit@0080@0021 displayed below @0080@0021HP@0080@0021 and @0080@0021Mt@0080@0021? ¶ @0080@0021Hit@0080@0021 is the likelihood that you will land your blow. ¶ Eirika's @0080@0021Hit@0080@0021 is 94, so she has a 94 percent chance of hitting the enemy. ¶ @0080@0021Crit@0080@0021, short for Critical, also appears in this window. ¶ This is the chance an attack will be a lethal strike. ¶ Eirika's @0080@0021Crit@0080@0021 is 14, so she has a 14 percent chance of landing a killing blow. ¶ Critical attacks do @0080@00213 times@0080@0021 the damage of a normal attack. ¶ Press the @0080@0021A Button@0080@0021 to attack the enemy leader.
#0927 [2段] N Eirika gained over @0080@0021100 experience points@0080@0021 and has @0080@0021leveled up@0080@0021. ¶ Gaining levels increases  unit abilities and makes  them stronger.
#0928 [4段] N You've received a rapier from Seth. ¶ All weapons have a @0080@0021durability@0080@0021 rating. The rapier's durability is 40. ¶ Once the rapier has been used 40 times, it will break. ¶ Pay close attention to how many uses your weapons have remaining.
#09b6 [3段] N There are three different schools of @0080@0021magic@0080@0021, each of which is governed by the @0080@0021trinity of magic@0080@0021. ¶ @0080@0021Light@0080@0021 is strong against @0080@0021Dark@0080@0021. @0080@0021Dark@0080@0021 is strong against @0080@0021Anima@0080@0021. @0080@0021Anima@0080@0021 is strong against @0080@0021Light@0080@0021. ¶ For now, just remember that @0080@0021Light is strong against Dark@0080@0021.
#09b7 [6段] N The @0080@0021magic@0080@0021 that Artur and Lute wield cannot be stopped by physical @0080@0021defense@0080@0021. ¶ However, magic @0080@0021resistance@0080@0021 can affect the damage it does. ¶ So, it's possible to do high damage to units like @0080@0021knights@0080@0021, who possess strong @0080@0021defenses@0080@0021. ¶ On the other hand, it's difficult to harm units with high @0080@0021resistance@0080@0021, like pegasus knights. ¶ Magic can also be used to attack directly or indirectly, like a hand axe. ¶ It can be wielded like a sword to strike adjacent foes or like a bow to hit enemies at a distance.
#09b8 [2段] N Starting on this map, you'll be able to use the @0080@0021preparations screen@0080@0021. ¶ You can @0080@0021choose which units@0080@0021 to send into battle and @0080@0021manage items@0080@0021 to secure the best chance of victory.
#09b9 [5段] N Forests and other map areas may offer @0080@0021terrain bonuses@0080@0021. ¶ Units in forests are harder to hit and take less damage when struck. ¶ Simply put, staying under trees makes it more difficult for enemies to hit  and harm you. ¶ Areas that have @0080@0021terrain bonuses@0080@0021 are @0080@0021forests@0080@0021, @0080@0021mountains@0080@0021, @0080@0021fortresses@0080@0021, and @0080@0021gates@0080@0021, to name a few. ¶ Use terrain to your advantage during combat to avoid risking your units.
#09d1 [7段] N Sometimes, you can talk to an enemy and convince him to join you. ¶ For example, right now, @0080@0021Joshua@0080@0021 might be inclined to talk with @0080@0021Natasha@0080@0021. ¶ ⟨0002⟩ However, @0080@0021Joshua@0080@0021 is a @0080@0021red unit@0080@0021. ¶ Unlike green units you've seen before, he will @0080@0021attack@0080@0021 until he's spoken to. ¶ Moreover, @0080@0021Joshua@0080@0021 is a @0080@0021myrmidon@0080@0021, who specializes in @0080@0021critical hits@0080@0021. ¶ If you are struck by a @0080@0021critical hit@0080@0021, you will suffer 3 times the normal damage. ¶ It's a good idea to check @0080@0021Crit@0080@0021 on the combat information window.
