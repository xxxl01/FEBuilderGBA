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

#09be [19段] D ⟨00090010@0102000C0010@01040009⟩ It's been so long since I last visited Serafew. ¶ My brother and I used to pass through here en route to Grado. ¶ I remember the harmony in which the people of both countries lived. ¶ No walls divided our borders. No soldiers stood guard in high towers. ¶ This border town... It was to me a symbol of the trust between Grado and Renais. ¶ ⟨000C⟩ ...And now, it is firmly under the thumb of Grado's emperor. ¶ ⟨0009⟩ The peace I remember in this city... ¶ It seems like something from another time. It seems lost now... Forever. ¶ ⟨000C⟩ ...The city doesn't seem to be very heavily patrolled. ¶ They must feel it's not worth guarding with Castle Renais under their control. ¶ We must try to not draw attention to ourselves. The west gate is undermanned... ¶ ⟨0080@0004000F0010@0120000F⟩ Pardon me, may I ask you a question? ¶ ⟨000C001100090080@000A000A0010@0104000F0080@000E0008⟩ What is it? ¶ ⟨000C⟩ I'm looking for someone. ¶ Have you seen a young girl with indigo hair? ¶ ⟨0008⟩ Indigo hair? ¶ No... Sorry. ¶ ⟨000C⟩ Hmmm... ¶ Thank you. Sorry to intrude.
#09c0 [9段] D ⟨00090010@0111000C0010@016B000C⟩ Traitor Natasha! Surrender peacefully. ¶ Come quietly, and you may have the chance to explain yourself before His Majesty. ¶ ⟨0009⟩ Wait, please. You must listen to me! ¶ ⟨000C⟩ Take her. ¶ ⟨0009⟩ No, you must believe me! ¶ The emperor is not himself. You MUST be able to see that! ¶ ⟨000C⟩ Impugn the emperor at your peril! ¶ We've been ordered to execute you if you offer any resistance. ¶ But your words condemn you!
#09c1 [2段] D ⟨000A0010@010200080010@0104000A⟩ That cleric is a traitor to the throne of Grado? ¶ What madness is this?
#09c2 [8段] D ⟨00090010@0111000C0010@01020009⟩ Ah... ¶ ⟨000C⟩ Are you all right? ¶ ⟨0009⟩ Who are you? ¶ ⟨000C⟩ I'm from Renais. Why are these Grado men after you? ¶ ⟨0009⟩ You're from Renais... Oh! ¶ I have something I must tell you. It's about Grado-- ¶ ⟨000C⟩ Wait--Grado soldiers are coming this way. ¶ We'll have to talk later. Now we must fight!
#09c3 [12段] D ⟨000C0010@012A000C⟩ So much for my dreams of making my fortune here... ¶ First the girl, now the gold. It really isn't my lucky day. ¶ ⟨00090010@016B0009⟩ You there! Mercenary! What are you doing here at the arena? ¶ Get back to the staging area now! ¶ ⟨000C⟩ C'mon, why don't we both hit the arena? It'll be good training. ¶ If you're going to risk your life anyway, you may as well try to earn some gold. ¶ ⟨0009⟩ I'm reporting you to the captain! You'll be lucky if he just docks your pay! ¶ Don't forget--you can be replaced in an eyeblink, you filthy sellsword! ¶ ⟨00090011000C⟩ Don't worry, little man. I won't forget. ¶ ⟨0002⟩ Work's work, but I don't like fighting women... ¶ Now then, what's the rest of the day got in store for me? ¶ ⟨0002⟩ ...Tails, huh? That's nothing but bad luck and more bad luck...
#09c4 [4段] D ⟨00090010@01110009⟩ They may not want to hear what I have to say, but... ¶ I must speak with one of the Grado soldiers. ¶ Oh, if only one of them will listen to my words... ¶ Please! Grant me strength.
#09c5 [3段] D ⟨000D0010@014C000D⟩ Look at this. Now's our chance! ¶ C'mon, lads! ¶ Let's join the fight and steal our way through this pathetic town!
#09c6 [1段] D ⟨000C0010@0111000C⟩ I can't let myself die here... Someone has to hear my tale...
#09c7 [2段] D ⟨00090010@01340009⟩ Enemy of the empire! ¶ ⟨0004⟩ Death's too good for you!
#09c8 [1段] D ⟨00090010@01340009⟩ Emperor Vigarde... Glory to His...Majesty...
#09c9 [34段] D ⟨000A0010@010200080010@0104000C0010@0111001C000A⟩ That was a tight spot. ¶ ⟨000C⟩ Yes, yes it was... Thank you so much. ¶ I don't know how to repay-- ¶ ⟨0008⟩ You're from Grado, aren't you? ¶ ⟨000C⟩ Yes... My name is Natasha. ¶ I was a servant of the people at Grado's Imperial Temple. ¶ ⟨000A⟩ Then why the trouble with the soldiers? Would you tell us your story? ¶ ⟨000C⟩ Of course... ¶ A few days past, my mentor was  arrested without warning. ¶ They executed him. They said he was a traitor... ¶ But those were false accusations. ¶ The emperor had him killed--a holy man!--to keep him silent. ¶ ⟨0008⟩ Keep him silent? ¶ ⟨000C⟩ Yes. My mentor told me with his final breath. ¶ The emperor plans to destroy the Sacred Stones. ¶ ⟨000A⟩ The Sacred Stones? Destroy them? ¶ ⟨000C⟩ As you must know, the Sacred Stones drove back the power of evil long ago. ¶ Even now, each of our nations is home to one of these legendary treasures. ¶ There's one in my homeland, Grado, and one in your Renais... ¶ ⟨000A⟩ Yes, the Sacred Stone of Renais is still housed in our royal temple. ¶ ⟨000C⟩ The emperor plans to destroy the five stones, one by one... ¶ ⟨0008⟩ Why would he do such a thing? ¶ Legend says the Sacred Stones are even now all that keeps evil at bay! ¶ ⟨000C⟩ I cannot begin to guess his motives... ¶ You must know, our emperor was a gentle man. But one day, he changed. Utterly. ¶ Before my mentor died, he said the keepers of the Sacred Stones must be warned. ¶ I tried to slip across the border, but the soldiers spotted me... ¶ ⟨000A⟩ Is that what happened... ¶ What do you think, Seth? ¶ ⟨0008⟩ I think we can trust no one from Grado. Not in these times. Not without proof. ¶ However, if what she says is true, we cannot ignore the danger we face. ¶ Destroying the Sacred Stones... We cannot allow that to happen. ¶ ⟨000A⟩ I agree. If only we knew if there were some reason for the emperor's actions. ¶ I must tell you, her story chills me to the bone. I pray it is false...
#09ca [29段] D ⟨00080010@0104000A0010@0102000B0010@0112000C⟩ ...Ahh... ¶ ⟨000A⟩ Hold on! You must hold on! ¶ ⟨0008⟩ Her wound is... ¶ ⟨000B⟩ @0080@001E ¶ ⟨000B⟩ The...emp...emperor... ¶ ⟨000A⟩ Stop, you mustn't speak... ¶ ⟨000B⟩ The emperor wants...de... ¶ destroy... ¶ ⟨0005⟩ Sacred Stones... ¶ ⟨000B⟩ @0080@001D ¶ ⟨0008⟩ What?! ¶ ⟨000A⟩ Destroy the Sacred Stones? ¶ ⟨000B⟩ @0080@001E ¶ ⟨000B⟩ Please...warn... ¶ Protect the...five stones... ¶ ...... ¶ ⟨000B⟩ @0080@001D ¶ ⟨000B00110008⟩ ...She's dead. ¶ ⟨000A⟩ ...... ¶ Seth, what do you make of her final words? ¶ ⟨0008⟩ She said something about the Sacred Stones. ¶ She must have meant five stones that banished evil from Magvel long ago. ¶ ⟨000A⟩ And the emperor--Grado's emperor? Is he trying to destroy them? ¶ What does that mean? ¶ ⟨0008⟩ I don't know. ¶ If she had lived, we might have learned more, but... ¶ ⟨000A⟩ Destroying the Sacred Stones... We cannot allow that to happen. ¶ Could it really be true? What would drive the emperor to such madness? ¶ I must tell you, her story chills me to the bone. I pray it is false.
#09cb [16段] D ⟨000C0010@010200090010@01580009⟩ A moment, please. Are you perchance... ¶ Princess Eirika? ¶ ⟨000C⟩ I am. ¶ ⟨0009⟩ Oh... Thank goodness you're safe! I can't tell you how happy I am. ¶ And please accept my gratitude for driving off that Captain Saar. ¶ That Saar treated all the citizens of Renais with such contempt and brutality... ¶ ⟨000C⟩ Not here...not in this city. ¶ My brother and I spent such happy times here with Lyon... ¶ ⟨0009⟩ I beg your pardon, but it will not be long before Grado sends more troops. ¶ Please, you must go quickly. ¶ ⟨000C⟩ I'm so sorry. ¶ There's nothing I can do for you now. Please forgive me. ¶ ⟨0009⟩ Do not be troubled. Princess Eirika... ¶ We will survive and wait for the day of liberation to come. ¶ There will come a day when you, Prince Ephraim, and all of Renais rise up... ¶ Until that day of glory comes, we will wait unbowed and filled with hope.
#09cc [33段] D ⟨00090010@0111000C0010@012A0009⟩ You... You're that man I met... ¶ Are you here to capture me? You've been hired to silence me, haven't you... ¶ ⟨000C⟩ Yeah, Grado's paying the bill. They want you dead, you know? ¶ But don't feel bad. It's not personal. ¶ ⟨0009⟩ Wait, please... ¶ It doesn't matter what happens to me, but you must hear my words. ¶ The emperor of Grado is changed. He is not the man he once was. ¶ The other nations must be warned before he extinguishes all light from our lands. ¶ ⟨000C⟩ Hey, no offense, but I'm just a mercenary. I don't care about Grado or its emperor. ¶ Everything you say may be true, or it may be lies. I don't care either way. ¶ ⟨0009⟩ But that's... ¶ ⟨000C⟩ Even so... Killing a beautiful lady like you would leave a bad taste in my mouth. ¶ ⟨0002⟩ Tell me, do you like to gamble? ¶ ⟨0009⟩ What?! ¶ ⟨000C⟩ Gambling's what I live for. Even when I lose, I never want to stop. ¶ Let's have us a little wager. If you win, I'll believe you. ¶ Heads or tails, you call it. ¶ ⟨0009⟩ You can't... This is no time for games... ¶ ⟨000C⟩ Would you rather I get on with the job I was hired for? ¶ ⟨0009⟩ ...... Um, heads... ¶ No! Tails! ¶ ⟨000C⟩ All right. So I'm heads, and you're tails. ¶ Here we go. ¶ ⟨0007⟩ ... ... ... ¶ ⟨0009⟩ ...... Which... Which is it? ¶ ⟨0080@0004000C⟩ What do you know?! ¶ ⟨0002⟩ It's tails. You win. Figures. I haven't won anything all day. ¶ Well, Lady Luck has spoken. Guess I'm on your side now. ¶ ⟨0009⟩ Are you serious? ¶ ⟨000C⟩ Yeah. Sure, I might cheat, but I never worm out of a bet. It's a rule of mine. ¶ ⟨0009⟩ Oh, thank heaven! Thank you, blessed light, for your protection! ¶ ⟨000C⟩ I got nothing against heaven, but I'm right here if you want someone to thank... ¶ No? Well, get behind me then. I've got to take care of these fools.
#09ce [9段] D ⟨00090010@011C000C0010@FFFF0009⟩ Oh, hello. Did you come to see me dance? ¶ I'm sorry, but I just finished a few moments ago. ¶ ⟨0002⟩ Oh, by the way... Would you be interested in one of these items? ¶ A wealthy patron left me a small ransom in gifts after watching my performance. ¶ You can sell one for gold if you'd like or use them to improve your skills. ¶ I simply cannot carry all of this by myself, so please, take this one. ¶ Wealth is useless if you can't use it to bring happiness to others, right? ¶ Thanks for dropping by. Perhaps we'll meet again someday. ¶ ⟨0009⟩ @0080@001F
