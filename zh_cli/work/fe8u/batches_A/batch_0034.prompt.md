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

#0b8c [6段] D ⟨00090010@0153000D0010@0114000B0010@0102001C000B⟩ Pontifex Mansel of Rausten, allow me to introduce myself. ¶ I am Eirika, Princess of Renais. ¶ I come to you today as an emissary of Frelia. ¶ ⟨000D⟩ And I am Ephraim, Prince of Renais. ¶ I come with Eirika to warn you of the danger our world faces. ¶ ⟨0015000B⟩ It began when...
#0b8d [15段] D ⟨000C0010@012200090010@01530009⟩ ...Hmm, I see. ¶ That is a tough tale to swallow all at once... ¶ However, I have heard of the fell creatures in Darkling Woods. ¶ L'Arachel. ¶ You will need the Stone of Rausten if we have any hope of victory. ¶ ⟨000C⟩ That is so, Uncle. ¶ I would like permission to open the temple seal. ¶ ⟨0009⟩ Hmm... There's no need to rush yourself so, L'Arachel. ¶ You're home again, in this blessed haven. You should rest. ¶ ⟨000C⟩ How can I relax until I know that our Sacred Stone is safe? ¶ At the least, I'd like to ensure that the temple seal is intact. ¶ Oh... ¶ ⟨0009⟩ Is something amiss? ¶ ⟨000C⟩ I think we'll take a night to rest after all. Everyone is so exhausted. ¶ My dear friend Eirika especially has had a very trying time of late.
#0b8e [28段] D ⟨00090010@0102000C0010@01220009⟩ @0080@001E ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Eirika. ¶ ⟨0009⟩ Ah... ¶ ⟨000C⟩ Don't look so sad. It wreaks such havoc on your beauty. ¶ ⟨0009⟩ L'Arachel. I... ¶ What should I do? ¶ ⟨00150080@00040009⟩ Lyon was one of my dearest friends... I feel so helpless. ¶ There's nothing I can do to help him... ¶ ⟨000C⟩ Your friend is gone, Eirika. ¶ All that remains is the Demon King, masquerading as Lyon. ¶ For the good of all humanity, he must be defeated. ¶ Ah... If only it truly were that easy, though. ¶ ⟨0009⟩ ... ¶ ⟨000C⟩ Eirika... I never knew Prince Lyon. ¶ I cannot pretend to understand the sadness you must feel. ¶ However, I do know this... ¶ If the Lyon you hold so dear were here with you today... ¶ What do you think he would want you to do? ¶ ⟨0009⟩ I can't... ¶ ...... ¶ ⟨000C⟩ There's no need to rush, Eirika. ¶ Take your time and think it through. You need to find your own answer. ¶ Now then, it's about time we found ourselves something to eat. ¶ It's hard to be optimistic on an empty stomach. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ Yes, I'll be right there. ¶ Thank you, L'Arachel.
#0b8f [29段] D ⟨00090010@0114000C0010@012C0009⟩ @0080@001E ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Come on, Ephraim, cheer up. ¶ ⟨0009⟩ What are you talking about, Tana? ¶ There's nothing wrong with me. I'm always like this. ¶ ⟨000C⟩ That's not true. ¶ I've never seen you look so sad as you do right now. ¶ If you're depressed, I'm sure my brother would worry... ¶ And I...well, I... ¶ ⟨0080@00040009⟩ ...... ¶ Tana. You're the princess of Frelia. ¶ Perhaps it's unwise of you to be so friendly to Eirika and me. ¶ After all, alliances aside, our two countries' needs may differ. ¶ Who knows what the future holds? Those ties could snap in an instant... ¶ ⟨000C⟩ No! Don't say that! ¶ ⟨0009⟩ And why not? ¶ ⟨000C⟩ You and Eirika are both my friends. ¶ We come from different countries, it's true, but...but... ¶ No matter what happens, the friendship I feel for you will never change! ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ ...... ¶ I'm sorry, Tana. ¶ I wasn't thinking straight. Please don't cry. ¶ ⟨000C⟩ Ephraim... ¶ ⟨0009⟩ You're right, though. ¶ No matter what happens, the bond between us will never disappear. ¶ And it's because Lyon is my friend ¶ ⟨0005⟩ that I have to put an end to this. ¶ Thank you, Tana.
#0b90 [26段] D ⟨00090010@0122000C0010@0114000C⟩ @0080@001E ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ That long face doesn't suit you at all. ¶ Has something happened? ¶ ⟨000C⟩ L'Arachel... ¶ No, this is how I always am. ¶ ⟨0009⟩ Lying to the daughter of a holy man is a grave sin, don't you know? ¶ If you would like to talk, I would like to listen... ¶ ⟨0080@0004000C⟩ ...... ¶ I'm sorry. I can't talk about it. ¶ I'm not even planning on telling Eirika what happened. ¶ ⟨0009⟩ You're so stubborn, aren't you? ¶ Do you plan on shouldering the entire burden yourself? ¶ ⟨000C⟩ I'm sorry. ¶ ⟨0009⟩ If that's all you're going to say, then there's naught I can do. ¶ Have you already decided on your course of action? ¶ ⟨000C⟩ ...... ¶ Mm-hm. I'm prepared. ¶ ⟨0009⟩ Well... ¶ ⟨0002⟩ Then there's no need for me to say anything more, is there? ¶ You and I are so alike... You want nothing but to help others. ¶ You refuse to show weakness, and you want to accomplish everything yourself. ¶ However, you must know that there are times when you must share the burden. ¶ ⟨000C⟩ @0080@001C ¶ ⟨000C⟩ That's true... ¶ And I feel better for having spoken with you. Thank you, L'Arachel.
#0b91 [12段] D ⟨000C0010@016F000E0010@0148000F0010@0101000E⟩ Heh heh heh... ¶ Guard duty? At this time of night? Such a diligent soldier. ¶ ⟨000C0080@000D000B⟩ Huh?! Who goes there? ¶ ⟨000F⟩ Where are you looking? ¶ I'm over here. ¶ ⟨000B⟩ Wha... ¶ ⟨000E⟩ No, no, here. I'm over here. ¶ ⟨000F⟩ What's wrong? I'm right here. Heh heh heh... ¶ ⟨000B⟩ Wha...wha... ¶ ⟨000E⟩ Is the darkness too deep for you to penetrate? ¶ Can't you see what the night is hiding? ¶ ⟨000B⟩ A-attack!
#0b92 [4段] D ⟨000C0010@0148000C⟩ Heh heh heh... Humans will never conquer darkness. ¶ This guardian of light, Rausten, will drown in a never-ending night. ¶ Come, my pretties. It's time to go. ¶ The day of Rausten's destruction has at long last arrived!
#0b93 [11段] D ⟨000A0010@015300080010@0122000C0010@016F001C000C⟩ Your Holiness! There's been an attack! ¶ We think it's Grado's men, fleeing from Frelia's forces. ¶ However, they've breached the palace defenses at multiple points. ¶ ⟨000A⟩ What?! ¶ ⟨000C⟩ The imperial guard is at a terrible disadvantage of numbers right now. ¶ It's less a battle than a slaughter. ¶ I'm not sure they will be able to hold out until the Knights of Rausten arrive. ¶ ⟨000A⟩ How has this happened? ¶ Our sacred capital invaded? I must... ¶ ⟨0008⟩ Uncle, please, you must keep yourself safe. We can take care of this. ¶ ⟨00150008⟩ Is everyone ready to go?
#0b94 [7段] D ⟨00080010@0104000A0010@0114000C0010@0102001C0008⟩ Princess Eirika, please... ¶ Prince Ephraim and I will handle this. ¶ ⟨000A⟩ Seth, it's all right. ¶ Eirika can take care of herself. Isn't that right, Eirika? ¶ ⟨000C⟩ Yes. I'm sorry if I troubled you. ¶ Let's go. ¶ We have to protect Pontifex Mansel.
#0b95 [6段] D ⟨00080010@0104000A0010@0102000C0010@0114001C0008⟩ Prince Ephraim, we'll take care of this. ¶ Please... ¶ ⟨000A⟩ Brother... ¶ ⟨000C⟩ I'm sorry. I've been useless and worse lately. ¶ I'm over it now. I'm ready to fight. ¶ Let's go! Take out the enemy, and protect Pontifex Mansel!
#0b96 [7段] D ⟨00090010@01480009⟩ Heh heh heh... ¶ The day is coming, and swiftly... The day of our triumph, our vengeance! ¶ Self-righteous fools of Rausten! Where are your miracles now?! ¶ ⟨0002⟩ March on! March, minions of the Demon King! Your time is upon you! ¶ Tonight, we claim not only Pontifex Mansel's sad life, but also Rausten's Sacred Stone! ¶ Heh heh heh... You cretin, Mansel... I will have my revenge. ¶ You should never have excommunicated me. The Demon King will be your new master!
#0b97 [6段] D ⟨00090010@01020009⟩ Lyon... ¶ You were so selfless. Your generosity seemed to flow from a bottomless well. ¶ I'm so sorry, Lyon. I couldn't save you. ¶ But I know what you would have wanted. I know it as I know my own name. ¶ So watch, Lyon. ¶ ⟨0002⟩ I will defeat the Demon King.
#0b98 [4段] D ⟨00090010@01140009⟩ Lyon is my friend. ¶ No matter what has happened, that one fact will not change. ¶ I know this. I will not falter in my resolve. ¶ ⟨00150009⟩ Lyon, because I'm your friend, I will strike you down.
#0b99 [1段] D ⟨000C0010@0153000C⟩ The light... Will it drown in darkness?
#0b9a [3段] D ⟨00090010@01480009⟩ Heh heh heh... One Sacred Stone remains. ¶ Once it is destroyed, darkness will consume the world. ¶ What will you do? Will you cower in fear? Heh heh heh...
