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

#0bfb [15段] D ⟨00090010@010E000C0010@01090009⟩ You did well, Ross. ¶ You're a true warrior, my pride and joy. ¶ ⟨000C⟩ But you're still the best, Father! ¶ That's right! My father's the best warrior in all Magvel! ¶ ⟨00090011000C001100090010@010C000C0010@010A0009⟩ Bah, I'm glad everyone's so happy, but... ¶ They'd better not forget that they won only with our help. ¶ Right, Neimi? ¶ ⟨000C⟩ We all worked...together. ¶ Wasn't...that great...Colm? Sniff... ¶ ⟨0009⟩ H-hey... Don't start crying... Please? ¶ ⟨00090011000C001100090010@011A000C0010@01100009⟩ O glorious light, were you witness to our victory? ¶ The foul demon has been purged from the earth. ¶ ⟨000C⟩ The ancient Demon King was as powerful as the scrolls described. ¶ And yet, in the end, we were able to defeat him! ¶ After all, there's no one better than us.
#0bfc [9段] D ⟨00080010@0102000D0010@0104000B0010@0106001C000D⟩ Your continued safety is all that matters to me, Princess Eirika. ¶ ⟨000B⟩ General! Princess Eirika! ¶ We can finally return to Renais, can't we? ¶ ⟨0008⟩ Yes, we can go home. All of us unharmed... ¶ ⟨00080011000D0011000B0011001D00080010@0114000B0010@0116000D0010@0118001C000B⟩ Ah, I'm exhausted. I'd like nothing more than to laze about a while... ¶ Alas, we're not going to have that opportunity, are we, Prince Ephraim? ¶ ⟨0008⟩ No. The reconstruction of Renais is going to keep us busy. ¶ Keep your strength up. I'm going to need you in the days ahead. ¶ ⟨000D⟩ We'll be beside you through it all!
#0bfd [2段] D ⟨00090010@01020009⟩ All right, let's go home. ¶ ⟨0002⟩ Let's go back to the people who are waiting for us...
#0bfe [3段] D ⟨00090010@01140009⟩ ...... ¶ The war is over. Victory is ours. ¶ ⟨0002⟩ Now we ride for home!
#0bff [66段] D ⟨00090010@0152000D0010@012C0009⟩ Oh, Tana... I'm grateful to see that you're safe and home again! ¶ You've no idea how I worried when I heard you were under attack at Border Mulan. ¶ You are not to leave again without my permission. Do you understand? ¶ ⟨000D⟩ Don't be mad, Father. Look, I come bearing good news. ¶ Eirika! Come out now! ¶ ⟨000B0010@0102000B⟩ King Hayden, I am pleased to see you again, even in these sad times. ¶ ⟨0009⟩ Ah, Eirika! It does my heart good to see you safe. ¶ ⟨000B⟩ Thank you. I was able to escape the castle before Renais fell. ¶ But I'm not sure if my father... ¶ ⟨0009⟩ Yes. ¶ I...have received word of your father. ¶ ⟨000B⟩ Your Highness? Please tell me. Is my father well? ¶ ⟨0080@00040009⟩ ...My friend King Fado...did not survive the fall of Renais Castle. ¶ ⟨000B⟩ ...No, it cannot be... ¶ ⟨000D0011000D0010@0104000D⟩ ...... ¶ ⟨001C0080@00040009⟩ Rest assured, Grado will be punished for its cowardly act. This is Frelia's promise. ¶ Eirika, please stay here and rest. I cannot imagine how exhausted you must be. ¶ ⟨000B⟩ ...... ¶ ⟨000D⟩ King Hayden. ¶ You know of Prince Ephraim's disappearance, do you not? ¶ ⟨0009⟩ Yes, we hear the prince and his men hound Grado at every turn. ¶ It's said that he's led his forces into the empire itself. ¶ Reports suggest he's crossed the border and now fights in Renvall. ¶ ⟨001D000B⟩ My brother... He fights on? Even now? ¶ ⟨0009⟩ Yes. My pegasus knights bought this information at a great price. ¶ Even though Renais has fallen, he charges into the enemy's heart. ¶ He is truly Fado's son... What a valiant youth. ¶ I wish that I knew whether he remains unharmed, but I do not. ¶ ⟨000B⟩ King Hayden, I thank you for your offer, but I cannot stay. ¶ I intend to ride to my brother's side with reinforcements. ¶ ⟨0009⟩ I cannot allow it. I know how you feel, but this plan is suicide. ¶ I would be betraying Fado's memory if I allowed any harm to befall you. ¶ Stay here. Rest and mourn. Leave this war to the warriors. ¶ ⟨000B⟩ I know you mean well, Your Majesty. ¶ However, I have lost my father, and my twin brother is in peril. ¶ ⟨0002⟩ My brother, he is a part of me... ¶ I cannot rest here in peace while he risks his life. ¶ ⟨0009⟩ No. Renais has no more army. Grado's forces decimated it. ¶ I wish that Frelia could provide you with support, with soldiers, but... ¶ ⟨0002⟩ My son, Innes, is on his way to meet the empire's forces. ¶ We cannot spare a single brigade. ¶ Your own retinue of knights cannot possibly face Grado alone. ¶ Are you so determined to go? ¶ ⟨000B⟩ Yes. ¶ ...With apologies. ¶ ⟨0009⟩ ...As resolute as your father, eh? ¶ What am I to do in the face of such foolhardy determination? ¶ Vanessa. ¶ ⟨000D0011000D0010@0108000D⟩ Here, Your Highness! ¶ ⟨0009⟩ Moulder. ¶ ⟨000D0011000D0010@0107000D⟩ You called, my king? ¶ ⟨0009⟩ Gilliam. ¶ ⟨000D0011000D0010@0105000D⟩ Yes, sire? ¶ ⟨000D00110009⟩ You are to accompany Princess Eirika of Renais into Grado territory. ¶ I expect each of you to provide aid  and support for her brother. ¶ ⟨000D0010@0107000D⟩ Hmm. Quite a grave responsibility you've given us. ¶ ⟨000D0011000D0010@0108000D⟩ No matter the obstacles, we will perform our duty. ¶ ⟨000D0011000D0010@0105000D⟩ Our lives are yours. ¶ ⟨000D00110009⟩ These are some of my most trusted and stalwart vassals. ¶ They will, no doubt, prove themselves quite valuable on your journey. ¶ ⟨0002⟩ Remember, you are venturing behind enemy lines. You will need supplies. ¶ I will have a supply convoy readied to carry your weapons and provisions. ¶ ⟨0002⟩ It will remain at your side, no matter how far afield you venture. ¶ ⟨000B⟩ King Hayden, I... Thank you. ¶ ⟨0009⟩ No, save your thanks for your return... with your brother, Prince Ephraim. ¶ ⟨000B⟩ Yes, Your Highness!
#0c00 [64段] D ⟨00090010@0152000D0010@012C0009⟩ Oh, Tana... I'm grateful to see that you're safe and home again! ¶ You've no idea how I worried when I heard you were under attack at Border Mulan. ¶ You are not to leave again without my permission. Do you understand? ¶ ⟨000D⟩ Don't be mad, Father. Look, I come bearing good news. ¶ Eirika! Come out now! ¶ ⟨000B0010@0102000B⟩ King Hayden, I am pleased to see you again, even in these sad times. ¶ ⟨0009⟩ Ah, Eirika! It does my heart good to see you safe. ¶ ⟨000B⟩ Thank you. I was able to escape the castle before Renais fell. ¶ But I'm not sure if my father... ¶ ⟨0009⟩ Yes. ¶ I...have received word of your father. ¶ ⟨000B⟩ Your Highness? Please tell me. Is my father well? ¶ ⟨0080@00040009⟩ ...My friend King Fado... ¶ did not survive the fall of Renais Castle. ¶ ⟨000B⟩ ...No, it cannot be... ¶ ⟨000D0011000D0010@0104000D⟩ ...... ¶ ⟨001C0080@00040009⟩ Rest assured, Grado will be punished for its cowardly act. This is Frelia's promise. ¶ Eirika, please stay here and rest. I cannot imagine how exhausted you must be. ¶ ⟨000B⟩ ...... ¶ ⟨000D⟩ King Hayden. ¶ You know of Prince Ephraim's disappearance, do you not? ¶ ⟨0009⟩ Yes, we hear the prince and his men hound Grado at every turn. ¶ It's said that he's led his forces into the empire itself. ¶ Reports suggest he's crossed the border and now fights in Renvall. ¶ ⟨001D000B⟩ My brother... He fights on? Even now?! ¶ ⟨0009⟩ Yes. My pegasus knights bought this information at a great price. ¶ Even though Renais has fallen, he charges into the enemy's heart. ¶ He is truly Fado's son... What a valiant youth. ¶ I would that I knew whether he remains unharmed, but I do not. ¶ ⟨000B⟩ King Hayden, I thank you for your offer, but I cannot stay. ¶ I intend to ride to my brother's side with reinforcements. ¶ ⟨0009⟩ I cannot allow it. I know how you feel, but this plan is suicide. ¶ I would be betraying Fado's memory if I allowed any harm to befall you. ¶ Stay here. Rest and mourn. Leave this war to the warriors. ¶ ⟨000B⟩ I know you mean well, Your Majesty. ¶ However, I have lost my father, and my twin brother is in peril. ¶ ⟨0002⟩ My brother, he is a part of me... ¶ I cannot rest here in peace while he risks his life. ¶ ⟨0009⟩ No. Renais has no more army. Grado's forces decimated it. ¶ I wish that Frelia could provide you with support, with soldiers, but... ¶ ⟨0002⟩ My son, Innes, is on his way to meet the empire's forces. ¶ We cannot spare a single brigade. ¶ Your own retinue of knights cannot possibly face Grado alone. ¶ Are you so determined to go? ¶ ⟨000B⟩ Yes. ¶ ...With apologies. ¶ ⟨0009⟩ ...As resolute as your father, eh? ¶ What am I to do in the face of such foolhardy determination? ¶ Vanessa. ¶ ⟨000D0011000D0010@0108000D⟩ Here, Your Highness! ¶ ⟨0009⟩ Moulder. ¶ ⟨000D0011000D0010@0107000D⟩ You called, my king? ¶ ⟨0009⟩ You are to accompany Princess Eirika of Renais into Grado territory. ¶ I expect each of you to provide aid and support for her brother. ¶ ⟨000D0010@0107000D⟩ Hmm, quite a grave responsibility you've given us. ¶ ⟨000D0011000D0010@0108000D⟩ No matter the obstacles, we will perform our duty. ¶ ⟨000D00110009⟩ These are some of my most trusted and stalwart vassals. ¶ They will, no doubt, prove themselves quite valuable on your journey. ¶ ⟨0002⟩ Remember, you are venturing behind enemy lines. You will need supplies. ¶ I will have a supply convoy readied to carry your weapons and provisions. ¶ ⟨0002⟩ It will remain at your side, no matter how far afield you venture. ¶ ⟨000B⟩ King Hayden, I... Thank you. ¶ ⟨0009⟩ No, save your thanks for your return... with your brother, Prince Ephraim. ¶ ⟨000B⟩ Yes, Your Highness!
#0c01 [16段] D ⟨00090010@0102000C0010@012C000C⟩ Eirika, you don't really intend to go through with this, do you? ¶ I can't guess how you must feel, but it's just too dangerous. ¶ What would happen if you were captured by Grado's men? ¶ ⟨0009⟩ Thank you for your concern, Tana. ¶ But I have no choice. Don't you see, Tana? I have to go. ¶ ⟨000C⟩ Eirika... ¶ Oh, why is this happening? What's gone wrong with the world? ¶ ⟨0009⟩ Tana... ¶ ⟨000C⟩ Why would Grado invade? ¶ Emperor Vigarde is a man of peace. His people adore him. ¶ And you and Ephraim are friends with Prince Lyon, are you not? ¶ What could be behind this madness? Why is this happening... ¶ ⟨0009⟩ I have no answers for you, Tana. ¶ I don't want to believe it, but the reality is that we are at war. ¶ If I do nothing, I may lose my brother as well as my father. ¶ This is why I have to fight. It's the only answer I have.
#0c02 [6段] D ⟨00090010@0102000C0010@01140009⟩ ...... ¶ ⟨000C⟩ What is it, Eirika? ¶ ⟨0009⟩ I was thinking about Lyon. ¶ The last time we saw him was a year and a half ago... ¶ ⟨000C⟩ You're right. It was at Grado Keep. ¶ ...Has it really been only a year and a half?
#0c03 [5段] D ⟨000C0010@012D000E0010@0150000C⟩ Ephraim! Lyon! ¶ Where are you two? ¶ ⟨000E⟩ We're over here, Eirika. ¶ You'd better be quick. Ephraim says he's tired of waiting. ¶ ⟨000C⟩ Oh, please. I'm sure you could wait a few moments longer...
#0c04 [70段] D ⟨00090010@0150000B0010@012D000D0010@012E001C000D⟩ You're late. How does it take you so long to prepare for such a simple trip? ¶ ⟨0009⟩ Rest easy, Ephraim. There's no need to be so curt with your own sister. ¶ After all, a king must learn to treat women with honor and discretion. ¶ That's what Father MacGregor says. ¶ ⟨000B⟩ Thank you, Lyon. You, unlike my dear brother, are a true gentleman. ¶ ⟨0015000B⟩ I was up far too late thinking about my prayer to the temple flame last night. ¶ And I'm afraid I...I overslept... ¶ ⟨000D⟩ Your prayer? What are you babbling about? ¶ ⟨0009⟩ Come now, you know that flame has been burning since the time of darkness ended. ¶ You must know the story that the flame will answer the prayers of any pilgrim! ¶ ⟨000D⟩ Really? I didn't know that... ¶ ⟨000B⟩ Oh, Ephraim... Father MacGregor is going to scold you for neglecting your studies so. ¶ ⟨000D⟩ ...Don't even joke about that. ¶ So tell us, what have you decided to pray for, Eirika? ¶ ⟨000B⟩ I, uh... ¶ It's a secret. ¶ ⟨000D⟩ I should've known. You're so boring. ¶ ⟨0009⟩ Well, how about you, Ephraim? ¶ ⟨000D⟩ Me? Let's see... ¶ ⟨0002⟩ I guess I'll pray to become a stronger fighter. ¶ ⟨0009⟩ That's just like you, Ephraim. ¶ ⟨000B⟩ Just like you indeed, Brother. ¶ ⟨000D⟩ ...I can never tell if you're complimenting me or mocking me. ¶ ⟨0009⟩ Praising you, of course! Right, Eirika? ¶ ⟨000B⟩ Hee hee... Yes, that's right. ¶ ⟨000D⟩ And you, Lyon? What will you pray for? ¶ ⟨0009⟩ What? Me? ¶ Hm... ¶ ⟨0002⟩ I suppose all I really want is for all our people to be happy. ¶ ⟨000D⟩ ...That's very, uh... ¶ That's very much like you. ¶ ⟨000B⟩ Very much so, Lyon. ¶ ⟨0009⟩ ...Now, I'm the one who cannot tell if he's being praised or... ¶ ⟨000D⟩ You're being praised, as always, Lyon. ¶ ⟨000B⟩ Tell me, why the sudden decision to visit the temple? ¶ Did my brother do something again? ¶ ⟨000D⟩ Now listen, you... ¶ ⟨0009⟩ Oh no. It's not what Ephraim's done. It's what he hasn't done. ¶ He's learned nothing at all about the Sacred Stones and the temple flame, so... ¶ ⟨000D⟩ Father MacGregor became angry. ¶ He said, One destined to become king and rule over a nation... ¶ must know the history of his kingdom and must respect the Sacred Stones. ¶ Ever since I came to Grado, my life has been chastisement and castigation. ¶ Father MacGregor does not think me to be altogether too...kingly. ¶ ⟨0009⟩ And yet General Duessel has nothing but praise for you, Ephraim. ¶ He says you're brave and true, that you've the makings of a great king. ¶ ⟨000D⟩ A great king? ¶ ⟨0015000D⟩ I honestly have no idea what that means. ¶ Eirika should succeed the throne. ¶ I would be happy simply taking my lance and traveling the land as a mercenary. ¶ ⟨000B⟩ Ephraim, that is nothing but foolish, irresponsible romanticism! ¶ Do you realize how much your words would fill Father's heart with grief? ¶ ⟨000D⟩ Are we speaking of the same man? Our father will likely outlive us all. ¶ For now, I'm content just learning the lance from General Duessel. ¶ ⟨0015000D⟩ What about you, Lyon? Is there anything you want to do? ¶ ⟨0009⟩ Me? Well, I... ¶ I suppose I want to become like my father. ¶ ⟨000B⟩ You were born to be the Emperor of Grado, Lyon. It suits you. ¶ ⟨0009⟩ No, I don't think so. I'm not-- ¶ ⟨00150009⟩ One thing I do know from watching my father is that being emperor is hard. ¶ Every day, he answers the complaints of the people, and he almost never sleeps... ¶ My father is always so very tired. ¶ ⟨0002⟩ I hope one day that... I hope that I can help him. ¶ ⟨000B⟩ Lyon... You are so honorable. ¶ You should learn from him, Brother. ¶ ⟨000D⟩ ...Again with your criticism! ¶ Tell me, Eirika. What say you to dressing like me and becoming king in my stead? ¶ You're so skinny, I doubt anyone would notice you're not really a man. ¶ ⟨0009⟩ Ha ha ha... ¶ ⟨000B0080@000D000B⟩ Ephraim!
#0c05 [7段] D ⟨00090010@0102000C0010@01140009⟩ What do you suppose Lyon is doing now? ¶ When Emperor Vigarde ordered the invasion... How do you think Lyon felt? ¶ ⟨000C⟩ He's always been so gentle, but he worships his father. He'd never question him. ¶ ⟨0015000C⟩ But the emperor... He's clearly not behaving rationally. ¶ I just hope he's not so far gone that he'd hurt his own flesh and blood. ¶ ⟨0009⟩ I just pray for the day when the three of us can be together once again. ¶ ⟨000C⟩ It'll come. I've no doubt...
#0c06 [37段] D ⟨00090010@012C000B0010@0114000D0010@0102001C0009⟩ Eirika! Ephraim! Welcome! ¶ The two of you returning together, it's like a dream come true. ¶ You must know, I've prayed every day for your safe return. ¶ ⟨000D⟩ I'm so happy to see you, Tana. ¶ ⟨000B⟩ I'm sorry, Tana. I didn't want for you to worry. ¶ ⟨0009⟩ Oh, it doesn't matter now... ¶ All that really matters is that we've been brought together again. ¶ My own brother will soon return from the field. ¶ It will be nice to sit down and discuss things again. ¶ ⟨000D0011000B0011001D000F0010@016F000F0080@000F000D⟩ Princess Tana! ¶ Prince Innes has returned from the front! ¶ ⟨000D0011000B0010@010F0009⟩ Welcome home, dear brother! ¶ I'm so happy to see you return safe and sound! ¶ ⟨000B⟩ You didn't expect less, did you? ¶ Do you think Grado's slugs could touch me? ¶ ⟨0002⟩ With my bow, I'll take down every Grado soldier from here to the emperor's palace! ¶ ⟨001500090011000A0010@0114000A⟩ Well met, Innes. ¶ ⟨000B⟩ ...Ephraim. ¶ ⟨00080010@01020008⟩ It's good to see you, Prince Innes. ¶ ⟨000B⟩ ...They say Renais has fallen. ¶ I believe I warned you before. ¶ This happened because you provided Grado the opportunity to strike. ¶ ⟨000D0010@012C000D⟩ Brother! Mind your tongue! This is no occasion for such harsh words. ¶ Ephraim and Eirika have lost their father to this terrible war... ¶ ⟨000B⟩ ...... ¶ I'm sorry to hear of your father's death. ¶ ⟨0015000B⟩ Hear me, Ephraim. ¶ Our most important task is to defeat Grado and end this war. ¶ ⟨000B0011000D0080@000E000C⟩ Oh, Innes... ¶ I'm sorry, Eirika, Ephraim. ¶ ⟨000A⟩ It's all right. It's comforting to see that, in all of this, at least he hasn't changed. ¶ Innes has hated me for as long as I can remember. ¶ ⟨000C⟩ My brother looks upon you as a rival, Ephraim. ¶ And as you know, he wants to be the best at everything. ¶ The best king, the best general, the best fighter, the best man... ¶ He won't allow himself to be beaten at anything... ¶ ⟨000F0010@010F000F⟩ Tana, you talk too much.
#0c07 [6段] D ⟨000A0010@011400080010@0102000C0010@010F000C⟩ ...My father would like both of you to sit with him in a war council. ¶ Will you come with me to take part in your official audience? ¶ ⟨000A⟩ Yes, of course. ¶ There's much that I have to tell him. ¶ ⟨0008⟩ It will be our honor to attend. ¶ ⟨000C⟩ This way.
#0c08 [22段] D ⟨00090010@01520009⟩ It does my heart good to see you all here safely within our castle walls. ¶ ...Would that we had more time for pleasantries, but...let us hear your news. ¶ ⟨000C0010@010F000C⟩ Very well, I will begin. ¶ ⟨0015000C⟩ I've directed the body of Frelia's army south to engage Grado directly. ¶ Our troops are proving themselves superior, and the battle progresses favorably. ¶ ⟨0009⟩ Hmm... ¶ ⟨0002⟩ But the riddle still needs answering. ¶ Why did Grado begin this war in the first place? ¶ ⟨000C0011000C0010@0102000C⟩ Your Majesty, we may well have found something relating to that... ¶ We learned something on our travels, news that weighs heavily upon us. ¶ ⟨0009⟩ Ah, yes. Our messenger delivered your report to us a few days ago. ¶ Grado is trying to destroy the Sacred Stones... Is that it? ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ We've strengthened the tower's defenses. Frelia's stone is safe for the time being. ¶ ⟨00150009⟩ But we remain confused in this. ¶ What does Grado hope to gain by destroying the Sacred Stones? ¶ ⟨000C⟩ We don't know. The legends say the stones protect us all from the power of darkness. ¶ ⟨000C0011000B0010@0114000F0010@0126000B⟩ ...I can't say if it relates, but I have a story about Grado. ¶ It's...been troubling me, and I would like to share it with you all. ¶ ⟨0015000B⟩ Myrrh. Come here, please. ¶ ⟨000F⟩ Yes? ¶ ⟨000F0080@000F0009⟩ Who's this girl?
#0c09 [50段] D ⟨000A0010@015200080010@0102000D0010@0114000B0010@0128001C0008⟩ On her back... Wings? ¶ Ephraim, who is she? ¶ ⟨000D⟩ This is Myrrh. I met her while fighting in Grado territory. ¶ Myrrh, would you please tell everyone here the story you told me? ¶ ⟨000B⟩ ...... ¶ ...Please, Ephraim, you tell them. ¶ ⟨000B0011000D⟩ She's a bit shy. ¶ ⟨000D0011000B0010@01140015000B⟩ Very well. Myrrh tells me that she belongs to an ancient race of dragon folk. ¶ They're mentioned in a few legends. They're called the tribe of Manakete. ¶ ⟨0008⟩ Manakete? ¶ ⟨000A⟩ Yes, their name appears several times in the tale of the Sacred Stones. ¶ It says they were neither human nor demon but a separate, aloof race. ¶ ⟨000B⟩ Please, Myrrh. ¶ ⟨000D0010@0128000D⟩ ...... ¶ We live in the east...in Darkling Woods. ¶ One day... ¶ ⟨0008⟩ Yes? ¶ ⟨000D⟩ We felt something. ¶ An ominous energy to the south. ¶ ⟨000B⟩ From the direction of Grado. ¶ They felt a...force flowing out of the Grado Empire. ¶ ⟨000D⟩ Saleh and I... We went to investigate this energy. ¶ But on our way, we came across a battle and were drawn into the conflict... ¶ ⟨000B⟩ Myrrh got lost and was wandering aimlessly in an isolated region near Grado's border. ¶ ⟨000D⟩ I met some wicked folk there. They deceived me and enchained me. ¶ They stole my dragonstone. They were preparing me for transport. ¶ ⟨0015000D⟩ It was in that moment when Ephraim appeared and rescued me. ¶ ⟨0008⟩ ...... ¶ ⟨000B⟩ I stumbled across Myrrh by chance when Grado's men had ambushed us. ¶ Everything she told me seemed beyond belief, and yet... ¶ ⟨0002⟩ And yet, when I saw her wings, what could I do but believe? ¶ ⟨000D⟩ This dark wave of energy still flows from the southlands. ¶ Its current is strong and runs deep. It has awakened the evil ones. ¶ I want to stop it. ¶ ⟨000A⟩ Hmmm...... ¶ ⟨000D0011000D0010@016F0080@0004000D⟩ Your Majesty! I bring word! ¶ ⟨000A⟩ What is so urgent you would interrupt a private council? ¶ ⟨000D⟩ The tower holding the Sacred Stone of Frelia... ¶ It's been destroyed by the Grado army! ¶ ⟨000A⟩ What? That's impossible! ¶ What of the soldiers on watch? There were supposed to be many... ¶ ⟨000D⟩ The enemy forces... ¶ They were led by Caellach the Tiger Eye and Selena Fluorspar! ¶ Our soldiers fell before even half a day had past! ¶ ⟨000D0011000C0010@0104000C⟩ Selena Fluorspar... ¶ Only General Duessel is higher in Emperor Vigarde's esteem... ¶ She's the one. ¶ ⟨000A⟩ She came personally... ¶ So they really do wish to see the Sacred Stones destroyed. ¶ Blast...
