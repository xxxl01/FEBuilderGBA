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

#0af7 [9段] D ⟨000C0010@011C00090010@012100090080@000B0009⟩ Ah! Sister! ¶ ⟨000C⟩ Ewan, you've completed the task you were given, haven't you? ¶ This is a dangerous place. Please, go wait at the inn. ¶ I'll be there to collect you as soon as I'm able. ¶ ⟨0009⟩ No way! I want to fight, too. ¶ I've become friends with Prince Ephraim, you know? ¶ We're going to take out the big, bad evil empire. ¶ ⟨00090011000C⟩ Wait just a minute, Ewan! ¶ Ah! Ooh, that troublemaker.
#0af8 [4段] D ⟨00090010@0160000C0010@FFFF0009⟩ You must have gone through a lot to make it here. ¶ Did you come to warn us about the fighting going on? ¶ Thanks so much. ¶ Here, please take this staff. Oh, go on. Don't be shy.
#0af9 [4段] D ⟨00090010@0162000C0010@FFFF0009⟩ Dame Selena often visits our village when she's on patrol. ¶ She even came to our aid when we were attacked by bandits. ¶ ...... ¶ Please, I beg of you. Don't hurt Dame Selena.
#0afa [5段] D ⟨000C0010@0114000C⟩ The Grado capital... ¶ ⟨0002⟩ It looks like it hasn't changed at all since the last time I was here. ¶ Eirika and I came here once long ago with our father. ¶ Duessel taught me the lance, and I studied history with Lyon. ¶ ⟨0002⟩ I never imagined I'd come back here armed for battle.
#0afb [20段] D ⟨00090010@012E000C0010@0150000C⟩ ...And so the hero Grado and his companions used the five Sacred Stones to seal away ¶ the evil of the Demon King, and his wicked soul was locked within the Stone of Grado. ¶ The Stone of Grado came to be known as the Fire Emblem. ¶ To this day, it's kept safe and honored as a national treasure of the empire. ¶ ...I think that's about it. ¶ ⟨0002⟩ For more on Grado's life, read Founding Emperor Grado. It's comprehensive. ¶ ⟨0009⟩ ...It's so thick. ¶ ...And the letters are so small. ¶ ⟨000C⟩ But you have to read it. You don't want Father MacGregor to discipline you again. ¶ ⟨0009⟩ ...I'm no good with books. ¶ The problem is they don't move. I get bored silly. ¶ I understand so much better when you explain it to me, Lyon. ¶ ⟨000C⟩ Yes, but...it's kind of weird to be helping you all the time. ¶ ⟨0002⟩ It's just that I admire you, Ephraim. ¶ I want to be strong, like you--brave and handsome... ¶ ⟨0002⟩ I've got an idea. Why don't you teach me to wield a lance, Ephraim? ¶ I can't let my defeat to Eirika go unchallenged. I look foolish. ¶ ⟨0009⟩ It's a deal. We practice tomorrow, though. ¶ If you want to beat Eirika, you have to take this seriously. ¶ ⟨000C⟩ Just go easy on me, all right?
#0afc [16段] D ⟨000C0010@011400080010@01260008⟩ Ephraim... ¶ Aaaah! ¶ ⟨00080080@000A000C0080@000E00150080@0004000C⟩ Another tremor... They happen a lot, don't they? ¶ ⟨0015000C0080@000D000B⟩ Are you all right, Myrrh? ¶ ⟨0008⟩ Yes, I was startled. ¶ Ephraim, this place... Did it always shake like this? ¶ ⟨000B⟩ Yeah, Grado's been prone to earthquakes for a long time. ¶ Tiny tremors like that happen all the time. Don't worry. ¶ ⟨0008⟩ Really? ¶ Um, Ephraim? ¶ ⟨00080080@000B000B⟩ What is it? ¶ ⟨0009⟩ I can feel it--from inside the castle, I can feel the darkness. ¶ I feel a broad pool of darkness deep within its walls. ¶ ⟨000B⟩ Perhaps it's coming from the throne room. ¶ That's where Emperor Vigarde, the man who started this, is. ¶ Let's go.
#0afd [6段] D ⟨000C0010@014600090010@0140000C⟩ Father... ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Father... Have we been foolish? ¶ When you died, I couldn't accept the loss... I... ¶ If only I'd been stronger... ¶ Urgh!
#0afe [10段] D ⟨000A0010@0140000C0010@016B000C⟩ Your Majesty! Enemy soldiers are headed this way! ¶ Oh, Prince-- ¶ ⟨00080010@014A001C0008⟩ ...Hi. What's wrong? Why such an unusual expression on your face? ¶ I'd rather you didn't look upon me as though I were some horrid beast. ¶ ⟨000C⟩ I...I beg your pardon... ¶ ⟨0008⟩ Did you say we were under attack? ¶ I want all of you to strike the foe. Bring your weapons to bear on Ephraim. ¶ Is that acceptable, Father? ¶ ⟨000A⟩ Do... Do as he says. ¶ ⟨000C⟩ Understood! Right away, Your Majesty!
#0aff [4段] D ⟨000C0010@014A00090010@0140000C⟩ ...... ¶ Command Grado, Emperor Vigarde... ¶ Destroy Ephraim... ¶ ⟨0009⟩ ......
#0b00 [3段] D ⟨000C0010@0124000C⟩ Ha ha! The spectacular capital of Grado. The richest city on the continent. ¶ With my expert eye, I judge this card to be an incomparable treasure. ¶ Once this is all done, I think I'll just scamper off on my own...
#0b01 [6段] D ⟨000C0010@0114000C⟩ Vigarde! ¶ Why did you invade Renais? Why did you kill my father? ¶ ⟨000C001100090010@01400009⟩ ...... ¶ ⟨00090011000C0010@0114000C⟩ Answer me, Vigarde! ¶ ⟨0015000C⟩ ...So you really have lost hold of your senses, haven't you? ¶ ⟨000C001100090010@01400009⟩ ......
#0b02 [6段] D ⟨00090010@01400009⟩ ...... ¶ ⟨00090011000C0010@0125000C⟩ Your Majesty, am I finished? ¶ ⟨000C001100090010@01400009⟩ ...... ¶ ⟨00090011000C0010@0125000C⟩ Your Majesty... ¶ It's too late, isn't it? ¶ ⟨0015000C⟩ ...Forgive me.
#0b05 [7段] D ⟨00090010@0114000C0010@01040009⟩ What? Is this... ¶ Vigarde's corpse--it... It disintegrated. ¶ ⟨000C⟩ It must be some type of dark magic. ¶ Regardless, the capital has been captured. ¶ I'll lead a patrol through the castle. There may be enemy soldiers remaining. ¶ ⟨0009⟩ I'll go with you. ¶ Lyon may be somewhere within the castle.
#0b06 [46段] D ⟨00090010@014A000C0010@01140009⟩ Hello, Ephraim. ¶ I've been waiting for you. Looks like you've beaten my father. ¶ ⟨0002⟩ I thought you might... ¶ ⟨0005⟩ You really are powerful, aren't you? ¶ ⟨000C⟩ Lyon! Is that you? ¶ Lyon, you must tell me! What has happened here in Grado? ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Why are you in this place? ¶ Your father... Emperor Vigarde, why didn't you stop him? ¶ Don't tell me you're caught up in this madness, too! ¶ Answer me, Lyon! ¶ You always told me you wanted what your father wanted--peace! ¶ ⟨0009⟩ I... ¶ I...I... ¶ Urgh! ¶ ⟨00020080@0004⟩ Let me tell you something, Ephraim. ¶ I've been waiting for this moment for a very, very long time. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ I will make the world Grado's-- No, MY plaything. ¶ I've been planning this my whole life. Why else would I befriend you and Eirika? ¶ ⟨0002⟩ I needed to learn where and how to attack and destroy Renais... ¶ Thanks to the two of you, I learned all I needed to know. ¶ While you feigned compassion for my weakness and scorned me in your hearts. ¶ ⟨000C⟩ What?! Lyon... ¶ You're wrong. We never-- ¶ ⟨0009⟩ And then my chance arrived. ¶ I replaced my useless father, readied my tools, and set my plan in motion. ¶ I began by destroying Renais... And then I murdered your father. ¶ ⟨000C⟩ You... ¶ You lie, Lyon! You could never-- ¶ ⟨0009⟩ Shall I tell you a story? Would you like to hear of your father's last moments? ¶ You'll laugh really. Your father's such a weakling, and yet he tried so hard... ¶ ⟨000C⟩ Lyon! ¶ No more insults to my father, or I may forget myself! ¶ ⟨0009⟩ Oh, are you angry, Ephraim? ¶ But, not even you can stop me now. ¶ ⟨0002⟩ The Stones of Frelia and Renais are dust, and Jehanna's is soon to follow... ¶ ...Which leaves only two more... ¶ I will destroy them one at a time... I shall see my dream fulfilled... ¶ ⟨000C⟩ What?! ¶ ⟨0009⟩ Ephraim, you are in my way. Therefore... ¶ Ergh... ¶ ⟨0002⟩ ...How bothersome. ¶ I truly do wish to be your opponent, but I'm not yet at full strength. ¶ Let's meet again, shall we? Assuming you live, of course. ¶ ⟨0002⟩ I'll grant you the honor of dying at my hand. Like father, like son, eh?
#0b08 [2段] D ⟨000C0010@016A000C⟩ Reporting in, sir! We've found a cell in the back. ¶ There were captives...
