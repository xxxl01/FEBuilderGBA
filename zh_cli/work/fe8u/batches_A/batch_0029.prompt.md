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

#0b30 [9段] D ⟨00090010@0114000C0010@010F000C⟩ It's been a long time, Ephraim. ¶ ⟨0009⟩ Innes, is that you? ¶ ⟨000C⟩ You arrived sooner than I'd expected. ¶ Eirika is safe. You've no need to worry. ¶ ⟨0009⟩ I've heard that you've been watching over Eirika. ¶ I should like to offer you my gratitude. ¶ ⟨000C⟩ It's not necessary. Besides, there's still a war to be won. ¶ We can't rest easy till every last Grado soldier's been defeated. ¶ ⟨0009⟩ You're right. Let's go!
#0b31 [13段] D ⟨00090010@0125000C0010@0113000C⟩ General Duessel. ¶ ⟨0009⟩ Cormag! ¶ You're...here... ¶ ⟨000C⟩ I turned my back on Grado to avenge my murdered brother. ¶ I never imagined I'd see you abandon Grado's army, though. ¶ ⟨0009⟩ ...Circumstance has made me a traitor, it seems. ¶ It's ironic. Two men who threw away their country, riding side by side. ¶ ⟨000C⟩ Mm. ¶ General Duessel, I would consider it an honor to serve under you again. ¶ ⟨0009⟩ No, I'm a man with no country. I'm no longer a general of Grado. ¶ ⟨000C⟩ And I'm the same. Really, when you look at it, nothing's changed. ¶ Then I simply choose you as the man I ride with and protect. ¶ ⟨0009⟩ Cormag...
#0b32 [8段] D ⟨000C0010@010200090010@01040009⟩ Princess Eirika, are you well? ¶ ⟨000C⟩ Seth! If you're here... ¶ ⟨0009⟩ Prince Ephraim is safe as well. ¶ Princess Eirika, we will stop the remaining enemy soldiers here. ¶ Would you please take caution and think of your own safety? ¶ ⟨000C⟩ Thank you, Seth. ¶ You've saved me so many times since the fall of Renais... ¶ ⟨0009⟩ It is my duty. Let's go, Princess Eirika.
#0b33 [7段] D ⟨000C0010@0102000E0010@012C000E0080@000B0009⟩ Oh, Eirika! Here you are! ¶ ⟨000C⟩ Tana! You've come as well?! ¶ ⟨0009⟩ Yes, I came all the way with Ephraim. ¶ I'm just so happy to see you're safe. ¶ ⟨000C⟩ Tana. Thank you so much for coming to my aid. ¶ ⟨0009⟩ Well, of course I came. That's natural. ¶ We're friends after all!
#0b34 [14段] D ⟨000C0010@010F00090010@012C0009⟩ B-Brother. ¶ ⟨000C⟩ Tana? Why are you here? ¶ I told you to remain at Castle Frelia. ¶ ⟨0009⟩ Don't talk to me like that. ¶ I'm a fully sworn knight of Frelia, you know? ¶ I came all the way here with Prince Ephraim. ¶ ⟨000C⟩ What? With that man? ¶ ⟨0009⟩ Brother! Ephraim's a good person. ¶ We can talk about this later. I still see enemy troops about. ¶ I think we should join forces and fight together. ¶ ⟨000C⟩ Working together is, of course, the best strategy. ¶ But don't do anything foolish, Tana. Who knows what Father would think. ¶ ⟨0009⟩ I understand. ¶ You try not to be overly heroic yourself, Brother.
#0b36 [3段] D ⟨00090010@015F000C0010@FFFF0009⟩ Jehanna Hall...has fallen. ¶ I wonder what's become of Queen Ismaire. ¶ You there... Take this, and do some good with it.
#0b38 [6段] D ⟨00090010@015B000C0010@FFFF0009⟩ According to this ancient document... ¶ ...There was a huge battle here long, long ago. ¶ Every day, I'm out here digging up ancient weapons and artifacts out of the sand. ¶ There are still more to be found, of that you can be sure. ¶ It's even said a long-dead sage left a copy of Metis's Tome out here... ¶ ⟨0002⟩ Oh! But I won't give that to anyone if I find it. Not a chance!
#0b39 [23段] D ⟨00080010@0102000A0010@0114000C0010@01040008⟩ Brother... ¶ ⟨000A⟩ What has happened to our home? What has happened to Castle Renais? ¶ How did it come to be so ruined? So desolate? ¶ ⟨000C⟩ Spies report that the castle is being held by the traitor Orson. ¶ ⟨0080@0004000A⟩ Orson... ¶ In retrospect, I realize he's been acting odd for a while now. ¶ He seemed so...dispirited. ¶ ⟨000C⟩ His wife passed away some six months back. ¶ The loss may have been too much for his mind to bear. ¶ His love and devotion for his wife were well known among the knights. ¶ ⟨0008⟩ ...... ¶ ⟨000C⟩ Now, he sits alone in the king's former bedchambers. ¶ He makes no effort to govern. ¶ No one is allowed to enter the chambers, and he takes no meals. ¶ ⟨0008⟩ What could he possibly be doing? ¶ ⟨000C⟩ I do not know. The spies had no insight into his behavior. ¶ He does nothing to deal with the dark creatures and bandits roaming the land. ¶ Reports say all of Renais is engulfed in chaos. ¶ Region after region is revolting, and Orson's reign is already crumbling. ¶ Left alone, it may very well collapse under the weight of its own neglect. ¶ ⟨000A⟩ We cannot allow the situation to reach that point. ¶ ⟨0015000A⟩ We're going home, Eirika. We're going to the castle. ¶ ⟨0008⟩ I hear you, Ephraim.
#0b3a [11段] D ⟨000A0010@011400080010@0102000F0010@0126000F0080@000F000D⟩ Um, Ephraim? ¶ ⟨000A⟩ What is it, Myrrh? ¶ ⟨000D0080@000E000C⟩ I-I will fight with you. ¶ Now that Selena has returned my dragonstone to me... ¶ I'll do what I can until its power runs out. ¶ Let's take back your home. ¶ ⟨0008⟩ Are you sure about this? ¶ ⟨000C⟩ For the two of you... I simply want to help. ¶ ⟨000A⟩ All right. I understand. But you must make me a promise. ¶ You are never to stray from our sides. Got that? ¶ ⟨000C0080@000E000C⟩ Of course...
#0b3b [4段] D ⟨000A0010@0144000A⟩ What is it, Monica? ¶ You seem so happy today. ¶ ⟨0015000A⟩ Of COURSE I know what today is. I'd never forget your birthday! ¶ I have a present for you, dear. I think you'll like it...
#0b3c [10段] D ⟨00080010@0146000B0010@016D001C000B⟩ Huh? Who do you think you are? ¶ These are the chambers of Orson, steward of Renais. ¶ There's no place here for a street urchin like you, boy. ¶ ⟨000D0010@016B000D⟩ You... You fool! ¶ This is Prince Lyon! ¶ ⟨000B⟩ What? This whelp is... ¶ I-I beg your forgiveness! ¶ ⟨0008⟩ ...... ¶ It's all right. ¶ I'm not the sort of person others hold in esteem...
#0b3d [8段] D ⟨000C0010@016B00090010@016D0009⟩ You know something? That Orson... He gives me the creeps. ¶ What do you think he's doing back there? ¶ I've heard lots of bizarre rumors from the master of the mess hall. ¶ ...Do you think he needs help? Could he be dangerous? ¶ ⟨000C⟩ I don't care. I'm here for the money. As long as I get paid, I'm happy. ¶ But on the subject of rumors, have you heard the stories of the secret treasure? ¶ There's supposed to be some fabulous wealth hidden in Castle Renais. ¶ I tell you, if I find it, I'm gone.
#0b3e [10段] D ⟨000C0010@016B00090010@016D0009⟩ ...Who in the world is that? What a creepy-looking man. ¶ ⟨000C⟩ Shh... He can hear you. ¶ ⟨0009⟩ You want to talk about creepy, that Orson's the one who chills my hide. ¶ What do you think he's doing back there? ¶ I've heard lots of bizarre rumors from the master of the mess hall. ¶ ...Do you think he needs help? Could he be dangerous? ¶ ⟨000C⟩ I don't care. I'm here for the money. As long as I get paid, I'm happy. ¶ But on the subject of rumors, have you heard the stories of the secret treasure? ¶ There's supposed to be some fabulous wealth hidden in Castle Renais. ¶ I tell you, if I find it, I'm gone.
#0b3f [23段] D ⟨000A0010@0144000F0010@0148000F⟩ Heh heh heh... ¶ ⟨000A⟩ ...... ¶ ⟨000F0080@000F000D⟩ It does my heart good to see you looking so happy, Orson. ¶ See what joy your treachery has brought you? I told you treason would be sweet. ¶ ⟨000A⟩ ...Get out. ¶ This is Monica and my place. I will not have our home disturbed by anyone. ¶ I did as you asked. I betrayed Renais. My promise has been kept. ¶ ⟨000D⟩ Heh heh heh... How long are you going to continue this nonsense? ¶ Eirika and Ephraim have joined forces. ¶ Even now, their united forces march toward the capital, toward you. ¶ ⟨000A⟩ Eirika? ¶ ⟨000D⟩ You can't imagine they'll forgive you for your treachery, can you? ¶ I expect the sin of your betrayal has shattered your entire family's name. ¶ And after all you did to free your wife from the cold clutches of the grave... ¶ It's a shame that she'll be sent back there dangling from the hangman's noose. ¶ ⟨000A⟩ No! That can't happen-- ¶ ⟨000D⟩ Heh heh heh... Oh, but it can, and it will. ¶ Unless you do something to stop it. You understand what is required, don't you? ¶ You have your orders, Orson. Heh heh heh... ¶ ⟨000D0011000A⟩ ...Monica, I'm sorry. I have something I must do. Please wait for me here. ¶ Oh, darling, don't look so sad. I'll be back soon, and then I'll never leave. ¶ I must do this to protect our happiness. You understand that, don't you? ¶ All right then. I'll be back.
#0b40 [27段] D ⟨000A0010@0144000F0010@0146000A⟩ What is it, Monica? ¶ You seem so happy today. ¶ ⟨0015000A⟩ Of COURSE I know what today is. I'd never forget your birthday! ¶ I have a present for you, dear. I think you'll like it... ¶ ⟨000F⟩ Orson. ¶ ⟨000A⟩ ...... ¶ ⟨000F0080@000F000D⟩ Do you still recognize me, Orson, or are you entirely lost to this world? ¶ Yes, it's me, Prince Lyon. ¶ I'm the one to whom you are indebted for resurrecting your beloved wife. ¶ ⟨000A⟩ ...Get out. ¶ This is Monica and my place. I will not have our home disturbed by anyone. ¶ I did as you asked. I betrayed Renais. My promise has been kept. ¶ ⟨000D⟩ Yes, and I'm very grateful to you. ¶ I came by today to offer you a piece of advice. Nothing more. ¶ ⟨0002⟩ Ephraim is coming, Orson. ¶ He's on his way here to steal the happiness you two share. ¶ ⟨000A⟩ Prince Ephraim? ¶ ⟨000D⟩ That's right, Orson. And he's angry. ¶ I don't think he'll forgive you for betraying Renais. ¶ You've done so much to free your wife from the grave. It's a shame she'll die with you. ¶ ⟨000A⟩ No! That can't happen-- ¶ ⟨000D⟩ That's all I have to say to you. ¶ What you do now is up to you. ¶ ⟨000D0011000A⟩ ...Monica, I'm sorry. I have something I must do. Please wait for me here. ¶ Oh, darling, don't look so sad. I'll be back soon, and then I'll never leave. ¶ I must do this to protect our happiness. You understand that, don't you? ¶ All right then. I'll be back.
