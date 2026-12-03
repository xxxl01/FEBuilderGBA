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

#0ab6 [28段] D ⟨00090010@01250009⟩ I do not understand... ¶ Why this course of action? What is the emperor thinking... ¶ ⟨000F0010@013F000F⟩ General Duessel. ¶ ⟨000F0080@000E0009⟩ ...Is that you, Selena? ¶ Are you to be assisting me in this...duty? ¶ ⟨000C⟩ Yes... ¶ Frelia's army will be coming soon from the north. ¶ We're just waiting for the order to engage them. ¶ ⟨0009⟩ Hm... Prince Ephraim leads the enemy forces, doesn't he? ¶ ⟨000C⟩ That is correct. Prince Ephraim of Renais. ¶ ⟨0009⟩ Bah... ¶ ⟨000C⟩ Renais is our enemy. ¶ General, please give the order to attack. ¶ ⟨0009⟩ No. Order all units to hold. Do not initiate the attack. ¶ I want to speak with Ephraim first. ¶ ⟨0080@0004000C⟩ ...... ¶ So it's true. ¶ You plan to betray the empire and ally yourself with the enemy. ¶ ⟨0009⟩ What?! ¶ ⟨0080@0004000C⟩ General Duessel, you stand accused of treason of the highest order. ¶ Lay down your weapons, and follow my commands. ¶ If you fail to do so, if you resist in any way, I will execute you on the spot. ¶ ⟨0009⟩ This is nonsense! ¶ Who is behind this madness! ¶ ⟨000C⟩ These are His Majesty's orders. ¶ The emperor has anticipated your treachery. ¶ ⟨0002⟩ Prepare yourself. ¶ ⟨0009⟩ Impossible... His Majesty?
#0ab7 [10段] D ⟨00090010@013F000B0010@01130009⟩ Cormag, you and I will bring that traitor down. ¶ Go around that fort to the southeast and drive into them from the sea. ¶ ⟨000B⟩ We're fighting General Duessel? ¶ But he's one of the cornerstones of the empire. How could-- ¶ He's been like a father to you and to my brother. ¶ Do you truly mean to kill him? ¶ ⟨0009⟩ ...... ¶ If that is what my emperor commands, then yes. Without hesitation. ¶ Cormag, if you are a true knight of Grado, you will do the same. ¶ ⟨000B⟩ ......
#0ab8 [6段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim, the Imperial Grado army is before us. ¶ ⟨0009⟩ I know, but something's odd. ¶ They're chasing someone down. Is that a deserter? ¶ ⟨0002⟩ Wait! That's...Duessel?! ¶ ⟨000C⟩ Prince Ephraim, your orders. ¶ ⟨0009⟩ We rescue Duessel! Ride!!!
#0abb [1段] D ⟨000C0010@0113000C⟩ Tell me, Brother, what should I do?
#0abc [4段] D ⟨000C0010@011300090010@016B0009⟩ Commander Cormag! ¶ ⟨000C⟩ I know what I must do. ¶ I'm a sworn knight of Grado, and I have a duty to fulfill. ¶ Let's start by putting an end to that Frelian army. Move out!
#0abd [5段] D ⟨000C0010@0125000C⟩ Cormag... ¶ So, you've been sent to bring me in as well? ¶ ⟨000C001100090010@01130009⟩ ...... ¶ ⟨00090011000C0010@0125000C⟩ There's no point in hesitating. You must stop me. ¶ After all, those are His Majesty's orders.
#0abe [2段] D ⟨00090010@013E0009⟩ Prince Ephraim of Renais... The Obsidian Duessel... ¶ Two incredible trophies. Who could ask for more?
#0abf [1段] D ⟨00090010@013E0009⟩ Gwaa... Too...strong...
#0ac0 [9段] D ⟨00090010@013E000C0010@016B0009⟩ Grrr... They've held on for too long. ¶ If this continues, General Valter will have me-- ¶ ...Prepare a ship. We must flee. Quickly! ¶ ⟨000C⟩ B-but General Valter... He'll be so angry... ¶ ⟨0009⟩ We're doomed either way. ¶ General Valter will never forgive our failure here... ¶ And if we stay, we'll be devoured like those other fools... ¶ Our best bet is to give up and escape with our lives. ¶ ⟨00090011000C⟩ Commander Beran! Wait!
#0ac1 [3段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim. The remaining enemy troops have fled. ¶ ⟨0009⟩ I see. And what of Duessel? Is he unharmed? ¶ ⟨000C⟩ Yes. This way.
#0ac3 [14段] D ⟨000A00110008001100090010@016F0009⟩ General Duessel! ¶ ⟨000C⟩ Men, I owe each of you an apology. ¶ You've served me well, and I have betrayed you. ¶ ⟨0009⟩ You speak nonsense, General! ¶ We are your men, no matter what happens! ¶ If you must leave Grado to fight with Frelia's men, ¶ then our place is at your side. Your road is our road! ¶ ⟨000C⟩ My brave men... ¶ Sniff... Bah, I'm getting old. ¶ I'm a sentimental old fool. ¶ ⟨0009⟩ We ask to be allowed to join the Frelian army. ¶ Prince Ephraim has many soldiers. He doesn't need us with him. ¶ Please, send us older soldiers off to fight with Frelia. ¶ And may the gods of war smile upon you, General Duessel.
#0ac4 [5段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim, we must now take to the seas. ¶ The Frelian army is readying a ship for us now. ¶ We have some time to rest until it's ready to set sail. ¶ ⟨0009⟩ Right. We'll take a break, then. Tell the men. ¶ The road ahead is bound to be a rough one.
#0ac5 [20段] D ⟨00090010@0114000B0010@0122000B⟩ Well, hello there! ¶ Tell me, are you all waiting to board a ship? ¶ ⟨0009⟩ Er, yes, we are... ¶ ⟨000B⟩ I recommend that you abandon your plans, my friends. ¶ The locals are too frightened to set sail upon these seas. ¶ ⟨0009⟩ Is there a storm coming in? ¶ ⟨000B⟩ No, no storm--demons. ¶ Some sort of phantom ship commands these seas now. ¶ ⟨0009⟩ A phantom ship? ¶ ⟨000B⟩ Yes. But you needn't worry for long, my friends. ¶ I plan on purging the seas of that pesky ghost ship. ¶ ⟨000D0010@0124000D⟩ Oh, no... Here we go again. ¶ ⟨000D0011000D0010@0123000D⟩ Gwah ha ha! Well said, Princess L'Arachel! ¶ ⟨000B⟩ I, L'Arachel, am destined to become the protector of the seas! ¶ Fare thee well, strangers. ¶ ⟨0005⟩ Come, Dozla, we must find a ship. ¶ ⟨000B0011000D⟩ Gwah ha ha! Sounds fun! Come on, Rennac! ¶ ⟨000D0011000D0010@0124000D⟩ Honestly, L'Arachel, do you even think before you set these plans? ¶ Oh, please... Someone end my misery! ¶ ⟨000D00110009⟩ ...What was all that about?
#0ac6 [4段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim, our ship has arrived. ¶ Let us prepare to board. ...Something troubling you? ¶ ⟨0009⟩ No... It's nothing. ¶ ⟨0002⟩ All right. Here we go!
#0ac7 [25段] D ⟨00090010@0114000C0010@01250009⟩ Duessel! ¶ ⟨000C⟩ Is that you, Prince Ephraim? ¶ ⟨0009⟩ Why were those Grado men after you? What's going on? ¶ Wait, we can talk later. Let's get you to safety first. ¶ Come with us, Duessel. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Duessel! ¶ ⟨000C⟩ I am General Duessel, the Obsidian, of the Imperial Three... ¶ This name and my service to His Majesty have been my life's blood. ¶ As of this moment it is all gone. I've no reason to continue... ¶ ⟨0009⟩ Duessel... ¶ Enough of this rubbish! ¶ You are my mentor! I will not let you die! ¶ ⟨000C⟩ ...Prince Ephraim. ¶ ⟨0009⟩ I know about the emperor's madness. ¶ How will your death serve Grado? Who will it help? ¶ What of your country? Its people? Its future!? ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ You will live, Duessel. ¶ As a traitor... In disgrace... ¶ I know that for a man such as you this is more agonizing than death. ¶ But you will live nonetheless. You will live for something more important. ¶ ⟨000C⟩ ...... ¶ I understand. ¶ This old fool's life is yours.
