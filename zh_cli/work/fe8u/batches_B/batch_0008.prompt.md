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

#0ca1 [26段] D ⟨00090010@010C000C0010@0107000C⟩ Colm, you dolt! Don't you see what you've done!? ¶ ⟨0009⟩ Hey! That's no way to be! I was trying to do you a favor here. ¶ It's not my fault if I accidentally burned your package lighting my torch! ¶ ⟨000C⟩ That's exactly what I'm talking about! ¶ You're always so careless! My spare robes were in that bundle! ¶ Oh, and now look at them! They've been charred black! ¶ ⟨0009⟩ Oops... ¶ ⟨0005⟩ Those were your clothes? ¶ Tch! That IS a shame. My mistake. I apologize. ¶ ⟨000C⟩ This isn't the first time this has happened, Colm! ¶ And it was my robes of office then, too! ¶ I'm starting to wonder if you have it in for my clothes! ¶ ⟨0009⟩ Oh, no, no. Don't be silly! ¶ And besides, only the bottom has been singed. Just trim it off and wear it short. ¶ See? Why, I'm sure you'll set the world of fashion on fire with your new look! ¶ ⟨000C⟩ That's what you said last time about the sleeves. ¶ ⟨0009⟩ Oh, er... Really? Ha ha ha! ¶ Well, sorry. I'm sorry. No, really. I deeply regret this. ¶ ⟨000C⟩ You don't look particularly sorry. You look rather pleased with yourself. ¶ ⟨0009⟩ No, I'm sorry! Truly! Seriously! ¶ ⟨000C⟩ If that's the case, then you can just spend tonight reflecting upon what you've done. ¶ ⟨0009⟩ Me? Are you kidding? ¶ ⟨000C⟩ I want you to take some time to reflect on the consequences of your actions. ¶ Colm, I'm only doing this because I care. I care about the condition of your soul. ¶ ⟨0009⟩ ...You really know how to lay on a guilt trip, don't you? ¶ ⟨0002⟩ Sigh. I'm in trouble now... Shoot!
#0ca2 [29段] D ⟨00090010@0107000C0010@010C0009⟩ Colm. Did you do what I asked of you? ¶ ⟨000C⟩ Of course, Father Moulder! ¶ In fact, I've set aside a little time each night to reflect on my day's deeds! ¶ ⟨0009⟩ Good. I'm glad to hear you've taken my suggestion to heart. ¶ Might I inquire as to what manner of thing you're reflecting on? ¶ ⟨000C⟩ Well, I reflected on how hungry I was, and so I packed some extra salted pork today. ¶ ⟨0009⟩ Did you say...salted pork? ¶ ⟨000C⟩ Yes. See, on reflection, it had been a while since I'd had salted pork. ¶ ⟨0009⟩ ... ¶ What about the day before? ¶ ⟨000C⟩ Hm... The day before... ¶ ⟨0006⟩ Oh, yeah! ¶ I was reflecting on how much walking we'd done, and I realized I needed new shoes. ¶ I figured, next chance I get, I'd go out and steal me a new pair! ¶ ⟨0009⟩ Colm... ¶ I'm not sure you understand what it is I asked you to reflect upon. ¶ ⟨000C⟩ You told me to think about what I'd done during the day and to reflect on it. ¶ ⟨0009⟩ I told you to think over the things  you did and feel sorry for having done. ¶ I wasn't talking about what you wanted to eat or whether you needed new shoes! ¶ That is not the point of all this! ¶ ⟨000C⟩ Did it ever cross your mind that... ¶ maybe I haven't done anything I'm  sorry about? ¶ ⟨0009⟩ Don't be foolish! ¶ Think back on the things you've done during the day. ¶ Then, think about the troubles you caused and vow not to repeat them! ¶ Do you understand me now? This is for your own sake! ¶ I'll come back in a few days. Keep thinking! ¶ ⟨000C⟩ ...I thought that whole self-reflection thing was going a little too well. ¶ Fine, Father. I'll do it. I'll do it.
#0ca4 [16段] D ⟨00090010@0107000C0010@012B000C⟩ Father Moulder, you look tired. ¶ We've been asking so much of you lately... ¶ ⟨0009⟩ Don't worry about me. ¶ I'm rather more worried  about you, Syrene. ¶ You had only just been transferred to this unit when we left Frelia. ¶ I'd imagine it must be odd not having any familiar faces around. ¶ ⟨000C⟩ I've already learned everyone's name and field of specialization. ¶ Don't worry about me. ¶ ⟨0009⟩ Impressive. You've been paying attention. ¶ ⟨000C⟩ To beat your enemy, know your allies. ¶ Without knowing the skills of your own men, you can never win a war. ¶ I don't want to die just because I didn't know what to expect from my troops. ¶ ⟨0009⟩ I was worried about how well you were integrating into our group. ¶ You seem to have matters well in hand, though. I'm proud of you, Syrene. ¶ If you have any questions,  don't hesitate to ask me anytime. ¶ ⟨000C⟩ Thank you, Father Moulder. I do appreciate your thoughtfulness.
#0ca5 [25段] D ⟨00090010@012B000C0010@0107000C⟩ Syrene, you said you'd already learned everything about our little band. ¶ Did anyone in Frelia go over the details with you before you left? ¶ ⟨0009⟩ No, Father. Things were rather hectic in Frelia before we left, as you know. ¶ Everything I have learned, I've learned on the job, so to speak. ¶ People...confide in me, and I learn by observation. ¶ ⟨000C⟩ Interesting. So, even though you're new, they know they can confide in you? ¶ ⟨0009⟩ Yes. The ladies seem most comfortable speaking to me. ¶ ⟨000C⟩ I understand. Even a man of the cloth is still, at heart, a man. ¶ It must reassure them to know that there is another woman to whom they can speak. ¶ There are many women among us. ¶ If I cannot be father to them, please, care for them as a mother. ¶ ⟨0009⟩ With all respect, Father, I refuse to minister to their needs as a mother would. ¶ I am still young and unworthy. I prefer to speak to them as a sister. ¶ ⟨000C⟩ Ha ha ha ha... Yes, of course. Please excuse me. ¶ Help them, then, as a sister would. ¶ ⟨0009⟩ Yes, Father! Now, may I have a word with you? As their sister? ¶ ⟨000C⟩ I beg your pardon? ¶ ⟨0005⟩ Me? ¶ ⟨0005⟩ What? ¶ Has someone...complained about me? ¶ ⟨0009⟩ Well, I'll let you know the day after next new moon. ¶ ⟨000C⟩ Must I wait until then? ¶ Is it so terrible that I needs must prepare myself for the news? ¶ ⟨0009⟩ Rest easy, Father! It's only a suggestion, not criticism. ¶ ⟨000C⟩ Hm... What could it be?
#0ca6 [23段] D ⟨00090010@0107000C0010@012B0009⟩ So... Last night was a new moon. And that means today is the day. ¶ I've been going mad wondering, Syrene. What is your suggestion? ¶ ⟨000C⟩ Ah, right you are, Father. It is indeed the promised day. ¶ Well, then. On behalf of everyone, I have two words for you. ¶ Father Moulder? ¶ ⟨0009⟩ Y-yes...? ¶ ⟨000C⟩ Happy Birthday! ¶ ⟨0009⟩ What? Birthday? ¶ Oh... Oh, yes! Why, today is my birthday, isn't it? But-- ¶ ⟨000C⟩ It is a fine tradition to celebrate one's birthday, Father. ¶ In a war, uncertainty surrounds us every moment of every day. ¶ Instead of worrying about tomorrow, let us celebrate life today. ¶ That should encourage us all to keep going, wouldn't you say? ¶ ⟨0009⟩ Yes, indeed. To share the joys of life is very important. ¶ Thank you, Syrene. In this chaos, I would have forgotten my own birthday. ¶ ⟨000C⟩ You exhaust yourself caring for others, but you pay no attention to yourself. ¶ We are all so grateful to you, Father. ¶ So many different people came up to me to ask how we could show that gratitude. ¶ You are a man of great virtue, and an inspiration to us all. ¶ ⟨0009⟩ I am touched... ¶ At my age, I thought all my happy birthdays were well behind me. ¶ I'm a little embarrassed at that... ¶ ⟨000C⟩ You must remember to take care of yourself, Father. And thank you.
#0ca7 [31段] D ⟨00090010@012B000C0010@0108000C⟩ Captain Syrene! ¶ ⟨0009⟩ Vanessa! How are you? I was worried about you! ¶ ⟨000C⟩ I'm fine, ma'am. Thank you for your concern. Glad to see you doing well too. ¶ ⟨0009⟩ Vanessa, you know you don't need to  talk like that when we're alone. ¶ ⟨000C⟩ But we ARE on duty. ¶ ⟨0009⟩ Let me put it this way, then. ¶ This is an order from your captain! ¶ When we're alone, you are to speak to me  as if we are at home. ¶ ⟨000C⟩ Yes, ma'am! ¶ ⟨0009⟩ Vanessa. Sigh. Did you listen to a word I said? ¶ ⟨000C⟩ Y-yes. ¶ ⟨0009⟩ Ha ha ha! Yes, that's it! ¶ Oh, by the way, I have something for you. ¶ ⟨000C⟩ What is it? ¶ ⟨0009⟩ Here you go. ¶ Father wanted me to give it to you. ¶ ⟨000C⟩ But this is... The war god Fale's amulet! ¶ ⟨0009⟩ Yes, this is a battle amulet. I received one before I left home, too. ¶ You were summoned so suddenly that Father didn't get a chance to give it to you. ¶ And Mother wanted to tell you, Never be apart from this amulet. ¶ ⟨000C⟩ But... ¶ ⟨0009⟩ She also wanted you to relax and do  your best. ¶ And to get a good night's sleep always. ¶ ⟨000C⟩ Well, I do try. ¶ ⟨0009⟩ Maybe others don't notice,  but I know you too well, Vanessa. ¶ I know you don't get enough rest when you feel overwhelmed with responsibility. ¶ But, to be at your best, you need to take  care of yourself, OK? ¶ ⟨000C⟩ Yes, ma'am--I mean, Sis. ¶ ⟨0009⟩ I'll be right by your side tonight, so just relax. ¶ You need a good night's sleep. ¶ ⟨000C⟩ Thanks, Sis. I sleep better when  you're around.
#0caa [21段] D ⟨00090010@0108000C0010@0110000C⟩ Pegasus! ¶ ⟨0009⟩ You must be Lute! ¶ ⟨000C⟩ And who are you? ¶ ⟨0009⟩ I'm Vanessa. I'm captain of Frelia's pegasus knights. ¶ And this here is Titania. We're both  pleased to meet you, Lute. ¶ ⟨000C⟩ Ah, the pegasus, the proud, winged horse. ¶ You know, they only attach to someone they accept as their master. ¶ And did you know that pegasi fly by kicking the air, not by flapping their wings. ¶ It's a common misconception, but wings are mainly used for gliding. ¶ ⟨0009⟩ ...Yes, as captain, I learned all this long ago. ¶ Plus, if they flapped their wings constantly, no one would be able to ride them. ¶ ⟨000C⟩ In some countries, the word pegasus  means fountain or ocean. ¶ Different cultures have different stories about the creation of the pegasus. ¶ In one legend, there was a monster who could turn anyone into stone. ¶ When the monster died, its blood seeped into the ground. There, a pegasus was born. ¶ ⟨0009⟩ Interesting... You are very knowledgeable. ¶ ⟨000C⟩ I know. ¶ ⟨0009⟩ ...Well! Thank you for the lesson.  I'm glad we're on the same team. ¶ It was nice meeting you. ¶ ⟨000C⟩ Yes, nice to meet you, Titania. ¶ ⟨00090080@000B0009⟩ I'm Vanessa!
#0cab [34段] D ⟨00090010@0108000C0010@0110000C⟩ Titania. ¶ ⟨0009⟩ Um... No. ¶ ⟨000C⟩ I meant...Vanessa, right? ¶ ⟨0009⟩ I'm happy to know that I've made such a  strong impression on you, Lute. ¶ ... ¶ ⟨0005⟩ So, what can I do for you? ¶ ⟨000C⟩ It's common knowledge that pegasi have strong resistance to magic. ¶ I developed a new counterattack to that  power, but it still needs refining. ¶ I guess what I'm saying is... ¶ ⟨0005⟩ Can I try it out on Titania? ¶ ⟨0009⟩ What?! ¶ ⟨00090080@000B0009⟩ No! Of course not! ¶ ⟨000C⟩ I was joking. ¶ ⟨0009⟩ Sigh. You said it with such a straight face... ¶ You definitely had me fooled. ¶ ⟨000C⟩ Thank you! That's so sweet of you to say. ¶ ⟨00090080@000B0009⟩ It wasn't a compliment! ¶ Besides, you really don't seem like someone who has much of a sense of humor. ¶ ⟨000C⟩ Is that right? ¶ ⟨0009⟩ Yes... And it seems like your magic  is the real thing. ¶ When you defeated the enemy the other day, I saw a sharp flash of magic from above. ¶ ⟨000C⟩ Gee, I wonder why that happened... ¶ ⟨0009⟩ Because...you're good? ¶ ⟨000C⟩ Why, yes! You are 100 percent correct! For once. ¶ ⟨0009⟩ My point is, we don't have enough mages  in Frelia, so we're counting on you. ¶ When I was growing up, I always wanted to be a pegasus knight like my sister. ¶ I was also interested in magic, but I just didn't have the talent. ¶ ⟨000C⟩ Well, you are a great pegasus knight,  so it's worked out fine. ¶ Besides, I am also interested in  becoming a pegasus knight. ¶ ⟨0009⟩ Where are you in your training? ¶ ⟨000C⟩ I'm at 98 levels out of 158 levels total. ¶ ⟨0009⟩ That's very impressive... ¶ Anyway, let's just do our best out there, shall we? ¶ ⟨000C⟩ Of course.
#0cac [25段] D ⟨00090010@0108000C0010@01100009⟩ Lute, did you know this? ¶ The wings of a thousand pegasi are an incredibly potent aphrodisiac. ¶ ⟨000C0080@000E000C⟩ I...I didn't know that... ¶ ⟨0005⟩ OK, now I really need Titania's help. ¶ ⟨000C0080@000C00090080@000B00090080@000A0008⟩ Wait! Wait! I was just kidding! Hush, Titania! Hush! I was joking! ¶ ⟨000A0080@000E000C⟩ I see... I was, um, kidding, as well. Heh heh? ¶ ⟨00080080@000B0009⟩ Hee hee! Consider it payback. ¶ But, Lute, I never thought you would  try to steal the wings right off her back! ¶ Guess the battlefield is a lonely place! Ha ha ha ha! ¶ You know, I'm often told that I need to loosen up and not be so serious. ¶ I'd always tried to be like my sister. ¶ She's very strong, as both a knight and  a person. Maybe I've tried too hard. ¶ But it's so much easier to loosen up  with people like you around. Thanks! ¶ ⟨000C⟩ I see. ¶ ⟨0009⟩ When I'm with you, I can relax and just be myself. ¶ ⟨000C⟩ Oh, I'm so sorry to hear that. ¶ ⟨00090080@000B0009⟩ That was a compliment! Jeez. You're a tough one... ¶ When this war is over, would you like  to come visit me in Frelia? ¶ You could ride a pegasus if you'd like. ¶ ⟨000C⟩ That would be an illuminating experience. ¶ But I have to start reading up on pegasi behavior now, so I won't get thrown off. ¶ Do they like carrots? ¶ ⟨0009⟩ Well, I don't know about that. I'll let you do your research. ¶ I must go now. See you later, Lute. ¶ ⟨000C⟩ Yes, Vanessa.
#0cad [16段] D ⟨000E0010@0116000E⟩ @0080@001D ¶ ⟨000C0010@01080005000C⟩ What's that down there?! ¶ ⟨0005⟩ Whoa, Titania! Whoa, girl! Let's stop here! ¶ ⟨0015000C0080@0011000E0080@000B0007000F0080@000E000C⟩ Are you hurt?! Are you all right?! ¶ ⟨0009⟩ Zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz... ¶ ⟨000C⟩ Huh? ¶ ⟨0009⟩ Zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz... ¶ ⟨000C⟩ You have GOT to be kidding me! Sleeping while a war is waging? ¶ Bold warrior, it's time to wake up! ¶ ⟨0005⟩ Hey! Lazybones! Get up! ¶ ⟨0009⟩ Snargleblagh...hmph? Zzzzzzzzz... ¶ ⟨0009⟩ @0080@001E ¶ ⟨000C⟩ Oh, boy... Let's go, Titania. ¶ It's clear that Mr. Slug here needs his beauty rest. ¶ ⟨000C001100060009⟩ @0080@001C ¶ ⟨00090080@001700070009⟩ Zzzzz... Huh? Did someone say something?
#0cae [28段] D ⟨00090010@0116000C0010@0108000C⟩ Oh, look who's actually awake today. ¶ ⟨0009⟩ You must be one of Frelia's pegasus  knights. ¶ ⟨000C⟩ I'm Vanessa. ¶ ⟨0009⟩ Yeah, that's right. Vanessa. I'm Forde. Nice to meet you. ¶ By the way, what do you mean by me being awake? ¶ ⟨000C⟩ Just the other day, I was flying by  and saw you lying on the ground. ¶ I thought you were hurt, but when I got  closer, I saw that you were just sleeping! ¶ I couldn't believe my eyes. I was so  disgusted that I just left you there. ¶ But then I started to worry about enemies spotting you, so I went back. ¶ By the time I got back to where you were,  you were already gone. ¶ ⟨0009⟩ I catch them off guard that way and  then attack. That's my strategy. ¶ ⟨000C⟩ I seriously doubt that. ¶ ⟨0009⟩ Ha ha ha! But anyway, thanks for your concern. ¶ ⟨000C⟩ You really don't stress or plan much, do you? So different from our prince... ¶ ⟨0009⟩ The prince of Frelia?  Ah, you mean Prince Innes. ¶ I think he's almost 100 percent stress. But I'm sure he's quite the ladies' man. ¶ I bet you have a crush on him, too. ¶ You're blushing, so I must have hit  a nerve! ¶ ⟨000C⟩ I-I don't! I didn't say anything! ¶ ⟨0009⟩ A romance between a prince and his knight? What scandal! What intrigue! ¶ It's all right, though.  You can love anyone you like. ¶ You must have lots of competition, seeing how he is a prince. ¶ It's much easier to date someone you can be yourself around. ¶ Someone like, say, me would be ideal for you. What do you say? ¶ ⟨000C⟩ Um... ¶ Let's go, Titania. We've wasted enough time here. ¶ ⟨000C00110009⟩ You don't have to run away like that! ¶ ⟨0005⟩ OK, see you! Watch out for those archers!
#0caf [23段] D ⟨00090010@0108000C0010@01160009⟩ I think I misunderstood you. ¶ ⟨000C⟩ Yeah? So you understand me now? ¶ ⟨0009⟩ I guess so. ¶ You've been working for me from  behind-the-scenes, haven't you. ¶ ⟨000C⟩ Yes. But don't worry. I'm used to that sort of misunderstanding. ¶ ⟨0009⟩ Well...thank you. ¶ ⟨000C⟩ Heh heh heh. You're welcome, of course. ¶ So, how about all that other stuff? ¶ ⟨0009⟩ What do you mean? ¶ ⟨000C⟩ Am I too far a cry from a prince? ¶ ⟨0009⟩ Um... ¶ ⟨000C⟩ I felt an energy... ¶ ⟨0009⟩ Energy? What are you talking about? ¶ ⟨000C⟩ Everyone has a different type of energy. ¶ Some energies can heal hearts, others  spread courage. ¶ When you first saw me sleeping,  I was dreaming of running across a field. ¶ I felt this warm energy engulfing me, blowing across my face like a summer wind. ¶ It must have been your energy that made me feel that way. ¶ ⟨0009⟩ My...energy? ¶ ⟨000C⟩ Would you like to feel my energy, too? ¶ ⟨0009⟩ Um... ¶ I'll certainly think about it. ¶ ⟨000C⟩ Wonderful!  I'll be waiting for your answer, Vanessa.
#0cb0 [19段] D ⟨00090010@010F000C0010@01080009⟩ Vanessa, are you all right? ¶ ⟨000C0080@000E000C⟩ Prince Innes! Yes, I'm fine. I'm glad YOU are fine, sir. ¶ ⟨0009⟩ Good, Vanessa. ¶ Your contributions to this war and also to Frelia as a whole have been very valuable. ¶ ⟨000C⟩ Thank you for your kind words, sir. ¶ I was so worried when a messenger from  Carcino told us you were in danger. ¶ I worried for your safety. ¶ ⟨0009⟩ Nothing is going to happen to me. ¶ It's still very strange to me that you are grown up and worry about me now. ¶ When you first joined the knights,  you were just a girl. ¶ You've really grown, Vanessa. ¶ ⟨000C⟩ Well, um... I'm still learning. ¶ ⟨0009⟩ You are a great knight now. I'm counting on you, Vanessa. ¶ ⟨000C⟩ Yes. I'll protect you at any cost. ¶ ⟨0009⟩ Ha ha ha! Vanessa, you don't need to protect me. ¶ It's the other way around. As the prince of Frelia, I have the duty to protect you. ¶ ⟨000C⟩ Oh, yes! I didn't mean to offend! ¶ ⟨0009⟩ Pshaw!  But remember, I am counting on you. ¶ ⟨000C⟩ Thank you, Prince!
#0cb1 [19段] D ⟨00090010@010F000C0010@0108000C⟩ Your skills are so polished now! I bet you could shoot down a drop of rain! ¶ ⟨0009⟩ You flatter me, Vanessa, but my skills  aren't quite there yet. ¶ But I've noticed that you have improved  quite a bit since this war started. ¶ ⟨000C⟩ Oh! Thank you, sir. ¶ ⟨0009⟩ You make me confident in battle. ¶ ⟨000C⟩ Me?! ¶ ⟨0005⟩ Oh... Er... ¶ ⟨0009⟩ Yes, you!  With such a skilled knight at my side, ¶ I feel secure and can be my best in battle. ¶ ⟨000C⟩ Oh... ¶ ⟨0009⟩ Besides... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ I can always sense you trying to  protect me at any cost. ¶ Normally, I don't need any help,  but you are the exception. ¶ I'm grateful for your help. ¶ ⟨000C⟩ Thank you very much! It is my duty to protect you at any cost! ¶ ⟨0009⟩ Ha ha ha. Your duty, huh.  That's fine, Vanessa. ¶ No need to worry about risking your life. I'm pretty unstoppable with you beside me. ¶ ⟨000C⟩ You'll have to use a spatula to peel me off your side!
#0cb2 [28段] D ⟨00090010@010F000C0010@01080009⟩ What's wrong? You're spacing out. ¶ ⟨000C0080@000E000C⟩ I'm sorry, Prince Innes! ¶ Watching you shoot that arrow reminded me of something. ¶ ⟨0009⟩ What's that? ¶ ⟨000C⟩ The time you demonstrated your archery  skills at the king's birthday ceremony. ¶ You shot three arrows simultaneously, and hit three different targets... ¶ I was so impressed. I still remember that moment like it was yesterday. ¶ ⟨0009⟩ Well, even though there were three targets, they were only about an arm length apart. ¶ It wasn't like shooting three enemies in battle. ¶ It's only an exhibition trick. ¶ ⟨000C⟩ Even so, you couldn't have done it without strong accuracy and concentration. ¶ It made a very strong impression on me... I've admired your skills ever since then. ¶ ⟨0009⟩ Vanessa... ¶ ⟨0005⟩ Was it my skills you were admiring... ¶ or was it me? ¶ ⟨000C⟩ What?! ¶ ⟨0005⟩ Um... ¶ ⟨0009⟩ Just kidding... Kind of. ¶ But I'm impressed you remembered it. I had forgotten until just now. ¶ ⟨000C⟩ I have...always been watching you... and always been admiring you... ¶ I hope that doesn't sound too creepy. ¶ ⟨0009⟩ I don't know what to say... ¶ ⟨0005⟩ I've always known you as a knight. ¶ A great knight, in fact.  But when this war is over, ¶ I would like to get to know the other side of you. The woman. ¶ ...Ahem. Yes. Let's go, Vanessa. Don't ever leave my side from now on! ¶ ⟨000C⟩ Don't worry, Prince Innes! ¶ ⟨0005⟩ I would follow you anywhere!
