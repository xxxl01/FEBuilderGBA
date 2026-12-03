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

#0992 [3段] D ⟨00090010@010C0009⟩ And here we go! ¶ Ha! And not a soul saw me. These bandits are easy picking. ¶ I guess I might as well start with these chests here.
#0993 [2段] D ⟨00090010@01330009⟩ I'm the head of this bandit pack, the mighty Bazba! ¶ ⟨0002⟩ Hope you've enjoyed your life, 'cuz it's about to end!
#0994 [1段] D ⟨00090010@01330009⟩ I'm the...mighty...Bazba... This...ain't--
#0996 [22段] D ⟨00090010@0102000C0010@0104000C⟩ I retrieved your bracelet from the bandits' stronghold. ¶ Here you are, Princess. ¶ ⟨0009⟩ Thank you, Seth. ¶ You know... Father gave me this bracelet when I was a child. ¶ It has only one match in the world, and my brother wears it. ¶ ⟨000C⟩ Lady Eirika, you must take care never to lose that bracelet. ¶ It is the proof that King Fado entrusted the future of Renais to you, his children. ¶ ⟨0009⟩ Seth... What is it you're not telling me? ¶ ⟨000C⟩ ...I apologize, Your Highness. ¶ When the time comes, I will tell you what I know. Until then, I... ¶ ⟨0009⟩ I see. ¶ If you tell me it must wait, then it can wait. I trust you. ¶ ⟨000C⟩ Then we should get moving again. ¶ We're safe from bandits for now, but I can't guarantee for how long. ¶ ⟨0009⟩ This... This is just the beginning, isn't it? ¶ If we hope to free our homeland, it will take battle after battle... ¶ ⟨000C⟩ I'm afraid so, Your Highness. ¶ The day you and Prince Ephraim win back the freedom and honor of Renais will come. ¶ But I fear it lies at the end of a long and treacherous road. ¶ ⟨0009⟩ I know. I must fight for that day. ¶ In the names of all those I could not save, I'll lead us home. ¶ Let's go. My brother awaits!
#0997 [22段] D ⟨000A0010@014B00080010@0125000C0010@013F001C000C⟩ General Duessel. ¶ ⟨0008⟩ Selena. Have you been back long? ¶ Tell me, how fares the campaign in Renais? ¶ ⟨000C⟩ Signs of chaos abound. ¶ Brigands ride without fear, and the peasants' cries fill the air. ¶ ⟨0008⟩ Hmm... ¶ If Grado's troops do not enforce public order, the situation will only worsen. ¶ And still, His Majesty has given us no orders. ¶ Perhaps, just this once, I should take the lead... ¶ ⟨000A⟩ What could His Majesty be thinking? ¶ Breaking our long-held alliance with Renais--invading without warning... ¶ He's never been this way before. He abhors violence. ¶ ⟨000C⟩ ...... ¶ ⟨000A⟩ And have you noticed the recent promotions? Who are they going to? ¶ Certainly not to the soldiers who have Grado's best interests at heart. ¶ I fear this invasion is the prelude to a much larger war. ¶ I feel as though His Majesty is no longer the man we knew him to be. ¶ ⟨000C⟩ Glen, it doesn't matter what any of us might think of our orders. ¶ We are his servants, and we will not question His Majesty's intentions. ¶ ⟨000A⟩ I know that, Selena. And yet... ¶ ⟨0008⟩ That's enough. Both of you. His Majesty summons us. ¶ Let's hope we can learn a little during our audience.
#0998 [12段] D ⟨00090010@01400009⟩ ...I appreciate your work in fulfilling your previous orders. ¶ You are the hammers that drive the nails of the empire's will... ¶ You will continue to operate ...without hesitation... ¶ wherever I send you. ¶ ⟨000C0010@0125000C⟩ By your command. ¶ ⟨000C0011000C0010@013F000C⟩ In Your Majesty's name. ¶ ⟨000C0011000C0010@014B000C⟩ Yes, sire... ¶ ⟨000C00110009⟩ ...However, I know this... ¶ You, my Imperial Three, lack the strength to conquer the remaining nations alone. ¶ In the invasion of Renais, certain soldiers performed beyond expectation. ¶ I have chosen them to join you as new generals in the empire's service. ¶ ...Come.
#0999 [31段] D ⟨00090010@01400009⟩ ...The performance of these men surpassed even your own. ¶ With the addition of these three... ¶ The empire will have six generals strong enough to conquer this land. ¶ Do you understand? ¶ ⟨00090011000C0010@0148000C⟩ Heh heh heh... ¶ I am Riev, given the name Blood Beryl by His Majesty. ¶ I know I am a newcomer, but I pray for your favor. ¶ ⟨00090010@01250009⟩ ...Understood. ¶ ⟨00090011000C0011000C0010@0143000C⟩ I'm Caellach. I was a mercenary, fighting in the desert. ¶ Seems I'm to be called Tiger Eye... ¶ You're a fine-lookin' lass, aren't you? Yeah, I'm gonna love working with you. ¶ ⟨00090010@013F0009⟩ ...... ¶ ⟨00090011000C0011000C0010@0142000C⟩ So we meet again. You know me as General Valter, but you will call me the Moonstone. ¶ I'll save you worthless dogs from your own incompetence. You'll thank me later. ¶ ⟨000E0010@014B000E0080@000A0008⟩ Valter... You scum! ¶ ⟨000A0010@0125000A⟩ Peace, Glen. ¶ ⟨000A001100080011000C001100090010@01400009⟩ Selena. Caellach. You will bring me Frelia. ¶ ⟨000B0010@013F000D0010@0143000B⟩ Yes, sire. ¶ ⟨000D⟩ Sure. Good as done. ¶ ⟨000B0011000D001100150009⟩ Riev. Duessel. You are charged with the defense of the empire. ¶ ...I will speak to you individually with more details later. ¶ ⟨000B0010@0148000D0010@0125000B⟩ Heh heh heh... Understood, Your Majesty. ¶ ⟨000D⟩ By your command, sire. ¶ ⟨000B0011000D0011000B0010@0142000B⟩ And me? ¶ ⟨0009⟩ Valter, Glen... I have other duties for you... ¶ ⟨000D0010@014B000D⟩ Yes, Your Majesty? ¶ ⟨00150009⟩ Renais has fallen, but Princess Eirika still eludes us... ¶ Her brother, Prince Ephraim, leads a resistance within our borders. ¶ Bring the siblings to me. ¶ ⟨000B⟩ Ha ha... Of course. ¶ ⟨00090011000D⟩ ......
#099a [11段] D ⟨00090010@010A000C0010@010C0009⟩ C-Colm... ¶ ⟨000C0080@000E000C⟩ Neimi?! What are you doing here? ¶ I told you to wait for me, didn't I? ¶ ⟨0009⟩ I couldn't... It's too dangerous. ¶ C'mon, let's go home. ¶ ⟨000C⟩ We don't have a home! Don't you get it?  Look, just leave everything to me. ¶ I can take care of it in a flash, but I don't need a clumsy oaf like you tagging along. ¶ ⟨0009⟩ But...but... ¶ ⟨000C⟩ Oh, this is ridiculous. ¶ We'll talk later. Don't leave my side, Neimi. ¶ ⟨0009⟩ I-- All right.
#09a4 [4段] D ⟨000C0010@010400090010@01020009⟩ Those strange figures... ¶ ⟨0005⟩ What... What are they? ¶ Are they...human? ¶ ⟨000C⟩ I've never seen anything like it. What could they be?
#09a5 [18段] D ⟨00090010@0110000C0010@011A000C⟩ What have we done to deserve the trials before us? What is happening to us? ¶ How could such abominations walk our lands while the Sacred Stones protect us? ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Lute, please, it's dangerous outside the walls. Stay here in the village. ¶ ⟨0009⟩ Those are revenants, aren't they? ¶ They were the vanguard of the Demon King in the days of darkness. ¶ The Tome of Nazania describes them in chapter 2, section 7, paragraph 8. ¶ ⟨000C⟩ You know of them? ¶ ⟨0009⟩ Duh! I'm a prodigy. I can recall most everything I see or hear. ¶ According to the book, revenants attack using razor-sharp claws. ¶ Sounds painful, wouldn't you say? ¶ ⟨000C⟩ Yes, er, well... Be that as it may, I must go aid those travelers outside. ¶ You should stay here within the safety of the village. ¶ ⟨0009⟩ Very well. I don't mind staying here. In fact, it seems the smarter choice. ¶ ⟨0015000C00110009⟩ Magic is far more powerful than any monster's claws. ¶ The thickest hide and strongest armor are useless against magic's power. ¶ Yes, I suppose I could have studied swords, but only magic is worthy of me. ¶ Even if this village were to be assaulted by monsters, I could defend it perfectly.
#09a6 [15段] D ⟨000A0010@0102000C0010@011A000C⟩ Travelers, you must listen to me! The ancient forest of Za'ha is dangerous. ¶ Head south and pass through this place before the fiends surround you! ¶ ⟨000A⟩ Who are you? ¶ ⟨000C⟩ My name is Artur. ¶ The temple has assigned me the task of cleansing the forest of these...things. ¶ There are so many of the fiends, though. I wonder if I stand much chance alone. ¶ So if you would, please flee now while you have the chance. ¶ ⟨000A⟩ Fiends? ¶ You're not talking about the same fiends that served the ancient Demon King? ¶ That can't be right... They're nothing but legends and fairy tales... ¶ ⟨000C⟩ Yes, I felt the same when I heard. ¶ And yet here they are. This place is filled with them. ¶ I wonder how far they've spread... Surely they're not in Renais alone. ¶ ⟨000A⟩ But...why are they here? How? ¶ ⟨00080010@01040008⟩ Beware, Your Highness! Something approaches!
#09a7 [2段] D ⟨00090010@011A0009⟩ Please allow me to deal with this. ¶ ⟨00150009⟩ Evil shade! May the blessed light drive you from this land!
#09a8 [1段] D ⟨00090010@01040009⟩ We ought to help. He can't fight them all alone. Do you have orders?
#09a9 [2段] D ⟨00090010@011A0009⟩ One of my companions is in that village to the south. ¶ If any of you can get there swiftly, I implore you to watch over her safety.
#09aa [1段] D ⟨00090010@011A0009⟩ Listen to me, travelers! If you can, try to stay in the woods.
