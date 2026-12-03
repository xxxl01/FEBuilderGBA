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

#0d06 [53段] D ⟨00090010@012B000C0010@0118000C⟩ What's wrong, Syrene? Are you hurt? ¶ ⟨0009⟩ No, I'm fine, but I'm worried about my pegasus... ¶ ⟨000C⟩ Here, let me take a look. ¶ Hm. Looks like he's got a wound here that hasn't properly healed. ¶ I can fix this up for you. ¶ It's nothing serious, but you might want to get him some proper care later. ¶ ⟨0009⟩ Thanks, Kyle. You're a lifesaver. ¶ It was careless of me not to have noticed the injury. ¶ ⟨000C⟩ Your pegasus is smart. He may have hidden it from you so as not to worry you. ¶ It's not your fault, Syrene. You shouldn't worry about it. ¶ ⟨0009⟩ No, I'm just not fit to be a pegasus knight. I'm so pitiful. ¶ If you hadn't seen that injury, I could have put us both in danger. ¶ I could have cost us both our lives. ¶ ⟨000C⟩ You're being too hard on yourself. ¶ If you were in danger, I would have been at your side in an instant. ¶ I'm sure you would do the same, wouldn't you? ¶ ⟨0009⟩ ...Yes, gladly. ¶ ⟨000C⟩ We just have to help one another out if something happens. ¶ You and I have been friends for over ten years, after all. ¶ ⟨0009⟩ For over ten years? ¶ ⟨000C⟩ That's right, Syrene. You did the same for me back then. ¶ ⟨0009⟩ ...Back then? ¶ ⟨000C⟩ It was on the day I left Frelia. ¶ Near the border, I came upon some bandits harassing a poor merchant. ¶ I tried to help him, but I was outnumbered. Badly. ¶ When they saw I was a knight, they wasted no time surrounding me. ¶ I thought that was it for me, but then, out of nowhere, you show up. ¶ You and I drove off those bandits, and you saved my life that day. ¶ ⟨0009⟩ I see you've finished your homework. ¶ ⟨000C⟩ Oh, so that's what you wanted me to remember! Don't be a hero indeed! ¶ ⟨0009⟩ You'd left Frelia before I could give you a going-away present. ¶ I went out, hoping to catch up to you, when I saw you surrounded by bandits. ¶ You were fighting all those bandits on your own to save that merchant... ¶ I'd never seen a knight so dedicated to the protection of the innocent. ¶ ⟨000C⟩ Going-away present... You're talking about this, aren't you? ¶ ⟨0009⟩ The wooden pegasus I carved for you! ...You still have it? ¶ ⟨000C⟩ Of course I do! After we dealt with those bandits, you said to me, ¶ Keep this, and remember Frelia. ¶ How could I possibly misplace it? I carry it with me as a reminder. ¶ As long as I have this, I feel like I'll always have someone watching over me. ¶ Actually, I started collecting wooden figurines since you gave me this. ¶ But I always carry this one on me. ¶ ⟨0009⟩ I'm glad to hear it's meant so much to you. ¶ ⟨000C⟩ I'll treasure it always. ¶ ⟨0009⟩ ...... ¶ ⟨0005⟩ ...Kyle... ¶ When we're all at peace again, won't you visit Frelia once more? ¶ ⟨000C⟩ You know... ¶ ⟨0005⟩ I was thinking about that, too. ¶ I think I really missed out by not having Frelian seafood. ¶ This time around, I won't miss it. And I should see some sights, too. ¶ Will you show me around, Syrene? ¶ ⟨0009⟩ Yes, I'd love to. I've been told I can fry up a mean fish, too!
#0d07 [28段] D ⟨00090010@012C000C0010@012B00090080@000B0009⟩ Syrene! ¶ ⟨000C⟩ Princess Tana! You've put the whole court in an uproar, you know? ¶ Running off to fight with this troop without a word to your father? ¶ ⟨0009⟩ I'm sorry for all the trouble I've caused, but I'm fine. ¶ ⟨000C⟩ I was ordered to watch over you and ensure your safe return. ¶ I intend to stay by your side and serve as your bodyguard, Princess. ¶ ⟨0009⟩ I'm happy to have you at my side, Syrene. ¶ Honestly, I was starting to get a little fed up. ¶ ⟨000C⟩ Why is that, Princess? ¶ ⟨0009⟩ I saw that letter my father had sent. Defend Tana to the death!? ¶ Is he serious? The soldiers think so--they won't leave me alone! ¶ I appreciate the concern, but I'd like a LITTLE privacy! ¶ ⟨000C⟩ Ha ha ha... ¶ ⟨0005⟩ That does sound like King Hayden. ¶ He looked so sad when you left. It was more than I could bear. ¶ ⟨0009⟩ ...I know. I feel bad... Hey, Syrene. ¶ Doesn't this remind you of when we were children? ¶ When we were together, it was like I finally had an older sister. ¶ ⟨000C⟩ That was my first assignment after graduating from the academy. ¶ I'd been asked to watch over you. It was a huge job for a young knight. ¶ But I enjoyed my work. You were always so kind. I miss those days. ¶ ⟨0009⟩ I was so lonely when you got promoted to the pegasus knights. ¶ But now, I'm glad to see you've risen so high. ¶ It means that, even out here in the battlefield, we can spend time together. ¶ I want to talk about the old days, about Frelia and my father. ¶ ⟨000C⟩ Yes, let's. ¶ Shall we go now? ¶ ⟨0009⟩ All right, but don't forget about tonight!
#0d08 [35段] D ⟨00090010@012C000C0010@012B0009⟩ Hello, Syrene! ¶ I'm so glad we talked the other night. I had so much fun. ¶ ⟨000C⟩ I did, too, my lady. I was quite surprised, in fact. ¶ The young Princess Tana I once knew has grown so much. ¶ ⟨0009⟩ Y-you think so? Tell me, how have I changed? ¶ ⟨000C⟩ You're so serious now. This war has made you serious. ¶ You're not the same princess I remember from my youth. ¶ ⟨0009⟩ I know that I've lived a sheltered life being the princess. ¶ I know that I've taken my family's wealth for granted. ¶ When I saw what the war had done to the people of Renais and Frelia, ¶ I knew that I needed to do something to change things. ¶ And you know what? You taught me something I never forgot. ¶ ⟨000C⟩ ...I did? ¶ ⟨0009⟩ Yes, that's right. ¶ Your strength and pride as a pegasus knight. ¶ Your graciousness and kindness as a human being. ¶ Your example is a lesson that has stuck with me, Syrene. ¶ ⟨000C⟩ I'm honored to hear that I've had such an impact on you. ¶ You truly are a kind lady. ¶ Serving the Frelian royal house has been my greatest joy. ¶ ⟨0009⟩ There's...another lesson I was hoping you could teach me. ¶ ⟨000C⟩ If I can help, I would be glad to. ¶ ⟨0009⟩ I'd like you to teach me...cooking. ¶ ⟨000C⟩ I can make some traditional Frelian dishes, but I'm no gourmet chef... ¶ But if you don't mind, then I'd be happy to teach you what I know. ¶ ⟨0009⟩ Thank you! When I return home to Frelia after this war is over, ¶ I hope to cook my parents a proper meal to apologize for running off. ¶ ⟨000C⟩ I'm sure they'll be surprised to see how much you've grown out here. ¶ Surprised and pleased. They'll certainly forgive you for going off on your own. ¶ ⟨0009⟩ Sometimes, I wonder... I do hope that they forgive me. ¶ ⟨000C⟩ Of course they will. They're angry because they're concerned. ¶ If you return safely, they will be relieved, not upset. ¶ ⟨0009⟩ You're right... Thank you, Syrene. ¶ But it can't hurt to ease their anger with some good food! ¶ ⟨000C⟩ Right you are, milady. I'll teach you everything I know about food.
#0d09 [24段] D ⟨00090010@012C000C0010@012B000C⟩ That food you made the other night was fabulous. The soldiers told me about it. ¶ ⟨0009⟩ Really? They were talking about my food? I was so nervous. ¶ ⟨000C⟩ You've learned the basics well. That's a solid foundation for all Frelian food. ¶ Take care of yourself, milady. ¶ I look forward to hearing how your parents respond to your cooking. ¶ ⟨0009⟩ You take care of yourself, too, Syrene. It's your duty to protect me, right? ¶ Then I want you to fulfill your duty and promise to go home with me! ¶ ⟨000C⟩ I shall do what I can. ¶ But the battlefield can be a dangerous place, milady. ¶ If something happens to me, see to it that you return home safely. ¶ ⟨0009⟩ Syrene... ¶ ⟨00090080@000C000A⟩ You're like a real sister to me. I've always admired you. ¶ You've taught me so much already, ¶ and there's so much more that I can learn from you... ¶ ⟨000A0080@000C000A⟩ So you can't die. You have to come back home to Frelia with me. ¶ No matter what. ¶ ⟨000C⟩ Princess Tana... ¶ ⟨000C0080@000D000B⟩ I shall never leave your side, milady. ¶ ⟨0004⟩ But if something should happen to me... ¶ If, perchance, I were to...to die, I would die happy knowing you were safe. ¶ Please, don't waste my sacrifice. Make it home, safe, alive, and well. ¶ ⟨000A⟩ I will. I promise. But you have to promise me... ¶ Promise that you will do everything in your power to return home with me. ¶ ⟨000B⟩ I will, Princess Tana. We will return to Frelia together. I promise.
#0d0a [23段] D ⟨00090010@012C000C0010@01130009⟩ Hello, Sir Cormag. ¶ ⟨000C⟩ Princess Tana! ¶ That still sounds so odd to me. You know, I had no idea you were a princess at first. ¶ But please, just call me Cormag. There's no need for honorifics with me. ¶ ⟨0009⟩ Cormag it is, then. I had a favor to ask of you. ¶ ⟨000C⟩ What would you have me do, Princess? ¶ ⟨0009⟩ I'm prone to attacks from archers when I'm on the battlefield... ¶ ⟨000C⟩ That makes two of us. ¶ It's a common problem for airborne soldiers. ¶ ⟨0009⟩ I thought perhaps we could keep watch for archers and warn one another. ¶ ⟨000C⟩ Hm. Yes, you've got a good idea there. A buddy system of sorts. ¶ But if you saw an ally in danger, you'd warn him regardless, wouldn't you? ¶ ⟨0009⟩ Well, of course! But we're so high up that I was worried... ¶ If I saw an archer, I didn't think my voice would carry to you in time. ¶ Perhaps the neighing of a pegasus or the cries of a wyvern could carry ¶ far enough to warn the others. ¶ ⟨000C⟩ Oh! I see... Yes, we might not be able to hear each other in the heat of battle. ¶ But our steeds can be louder than either of us could. ¶ And trust me, my wyvern's shriek can pierce your ear from two leagues away. ¶ A brilliant idea, Your Highness. ¶ ⟨0009⟩ Really? Thank you. ¶ ⟨000C⟩ Right, so if we see anything out there, we'll have our mounts call out, right? ¶ ⟨0009⟩ Yes, and thank you, Cormag.
#0d0b [27段] D ⟨00090010@012C000C0010@01130009⟩ Cormag, thanks for warning me about that archer the other day. ¶ Your wyvern startled me, but I think you may have saved my life! ¶ ⟨000C⟩ Well, you should thank him, then. I can't take credit for it. ¶ I mean, he started shrieking out to you before I even saw that bowman. ¶ ⟨0009⟩ Really? ¶ ⟨0004⟩ That's amazing... ¶ In that case... ¶ ⟨0015000500090080@000C000A0005⟩ Thank you. ¶ ⟨000C⟩ The bond between a wyvern and rider is close, and this guy's a smart one. ¶ I'm sure you and your pegasus are the same, wouldn't you say? ¶ ⟨000A⟩ Oh, yes. It's the same with every knight and her pegasus. ¶ It's so sad to see how war has changed the way we relate to our animal allies. ¶ It's taking such a tremendous toll on these beautiful creatures. ¶ ⟨000C⟩ I agree. This whole war is ludicrous. ¶ War itself is madness, even more so if it's for greed or the fantasy of power. ¶ ⟨000A⟩ I hope our efforts end this war quickly. I don't want to see anyone else die. ¶ ⟨000C⟩ Nor do I. But you cannot race headlong into battle. ¶ We'll need you to help rebuild our shattered nations, after all. ¶ We soldiers are expendable, but you regal types aren't. ¶ ⟨000A0080@000C000A⟩ Cormag, don't say that! ¶ ⟨000C⟩ But it's true. ¶ ⟨000A⟩ No! No life is expendable! ¶ ⟨000C⟩ Your Highness... ¶ ⟨000A⟩ Don't throw your life away. Promise me, will you? ¶ ⟨000C⟩ ... ¶ As you wish, Princess. I'll be careful. ¶ ⟨000A⟩ I have your promise, Cormag.
#0d0c [29段] D ⟨00090010@012C000C0010@01130009⟩ What are you fighting for, Cormag? ¶ ⟨000C⟩ What makes you ask? ¶ ⟨0009⟩ I saw you fighting earlier... and for some reason, it made me sad. ¶ ⟨000C⟩ I see. I can think of many reasons why a man would fight. ¶ Atonement, revenge, entertainment... For power... For fun... ¶ But I don't know the reason I am fighting anymore. ¶ ⟨0009⟩ Cormag... ¶ ⟨000C⟩ What more would you expect from a man who's lost his faith? ¶ A man whose emperor has gone mad, whose homeland is collapsing? ¶ ⟨0009⟩ ...... ¶ What are you going to do when the war is over? ¶ ⟨000C⟩ I'll help rebuild Grado, of course, but I'm not sure beyond that. ¶ I doubt that I'll remain in Grado for long, though. ¶ They've branded me a traitor. I'll find no home awaiting me there. ¶ ⟨0009⟩ Then why don't you come to Frelia? You can join us as an airborne knight! ¶ ⟨000C⟩ And what makes you think a traitor like me would be welcomed in Frelia? ¶ ⟨0009⟩ You're no traitor, Cormag. You've stayed true to your beliefs. ¶ That sadness I saw in you comes from your own country's betrayal of those beliefs. ¶ Your sadness runs as deep as your faith in Grado once ran. ¶ I want your faith, your strength, and your passion to serve Frelia now. ¶ ⟨000C⟩ I appreciate the offer, but I cannot reforge the oaths I've broken. ¶ I'm sorry. ¶ ⟨0009⟩ It's all right. ¶ ⟨0005⟩ I understand your feelings. ¶ However, if you ever wish to serve your beliefs again, remember my offer. ¶ ⟨000C⟩ I might just give up this soldiering nonsense and go into woodworking. ¶ ⟨0009⟩ Then I'll track you down in your woodshop and ask again. ¶ ⟨000C⟩ You may not look it, but you're pretty strong willed for a princess. ¶ I'll think about your offer.
#0d0d [16段] D ⟨00090010@012C000C0010@010F0009⟩ Innes! ¶ ⟨000C⟩ Tana... ¶ ⟨0009⟩ I'm so glad to find you safe! Everyone back home is worried. ¶ Don't you worry, though. I'll protect you from now on. ¶ ⟨000C⟩ ... ¶ Tana, what are you doing here? You have no place on the battlefield. ¶ I want you to return to Castle Frelia immediately. ¶ ⟨00090080@000B0009⟩ Why does everyone say that!? ¶ I am one of Frelia's pegasus knights and a trained soldier! ¶ I studied with Syrene and Vanessa, two of Frelia's finest! ¶ ⟨000C⟩ And you're also a Frelian princess. ¶ You should not be fighting. What would happen if you were injured? ¶ ⟨0009⟩ No! I'm not going back! ¶ ⟨000C⟩ Tana! ¶ ⟨00090080@000B0009⟩ I won't go back! ¶ ⟨00090011000C⟩ Why does she always have to be like this?
#0d10 [19段] D ⟨00090010@012C000C0010@011E0009⟩ Oh! You're one of Gerik's mercenaries, aren't you? ¶ ⟨000C⟩ Frelia's princess... ¶ ⟨0009⟩ Yes, that's right. I'm Tana. What's your name? ¶ ⟨000C⟩ Marisa. ¶ ⟨0009⟩ Nice to meet you, Marisa! ¶ I just wanted to tell you how much I appreciate you all. ¶ Mercenaries, I mean. It's because of you that we're doing so well. ¶ ⟨000C⟩ It's my job, and I'm doing it. No need to thank me. ¶ ⟨0009⟩ But I'd always heard mercenaries were renegades, cutthroats, and oath breakers. ¶ You're nothing like that, though. ¶ So that's why I wanted to thank you--for fighting so hard for us. ¶ ⟨000C⟩ It's not out of loyalty to you or to any kingdom. ¶ I'm happy as long as I have a chance to swing my sword. ¶ ⟨0009⟩ Oh... Is that so... ¶ But it doesn't matter to me! ¶ You're helping us now, and I know you'd never betray us. ¶ ⟨000C⟩ I don't care what you think. ¶ ⟨000C00110009⟩ But-but... Oh, wait! ¶ ⟨0002⟩ Well... She doesn't talk much, does she...
#0d11 [33段] D ⟨00090010@012C000C0010@011E0009⟩ Oh, Marisa. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ What is it? ¶ ⟨0004⟩ What's the matter? ¶ ⟨0005⟩ Oh! Have you never seen a pegasus? ¶ ⟨000C⟩ ...Magnificent. ¶ ⟨0009⟩ Is this your first time ever seeing a pegasus up close? ¶ ⟨000C⟩ Yes. ¶ I've fought beside pegasus knights, but I've never been this close before. ¶ ⟨0009⟩ Well? ¶ ⟨0004⟩ What do you think? ¶ ⟨000C⟩ ... ¶ I thought they would have more delicate legs, because they fly so much. ¶ ⟨0009⟩ Oh, they can gallop quite quickly. They don't always have to fly. ¶ ⟨000C⟩ Interesting. ... ¶ It is truly magnificent. Powerful and beautiful. ¶ ⟨0009⟩ Would you like to touch him? Pet his head. Achaeus likes that. ¶ ⟨000C⟩ Touch...him? ¶ ⟨0009⟩ Of course. Be my guest. Unless you're...scared? ¶ ⟨000C⟩ I'm not scared. ¶ ...Very well. ¶ ⟨0015000C0080@000D0005000B⟩ ...... ¶ ⟨0009⟩ That's it... ...... ¶ See? He is happy. ¶ ⟨000B⟩ Your pegasus is named...Achaeus... ¶ ⟨0005⟩ That is a good name. A strong name. ¶ ⟨0009⟩ Thanks. ¶ Syrene named him. She's a pegasus knight. She's sort of my mentor. ¶ Someday, I want to be as graceful and strong as Syrene. ¶ And then, like Syrene, I'll pass my experiences on to the next generation. ¶ ⟨000B⟩ I see. I have no goal but to master my swordsmanship. ¶ ⟨0009⟩ Oh, but that's a fine dream! Then let's keep working, shall we? ¶ ⟨000B⟩ ...Yes.
#0d12 [41段] D ⟨00090010@012C000C0010@011E0009⟩ Marisa, is it difficult to improve your swordsmanship? ¶ ⟨000C⟩ It is. ¶ I practice daily. I've fought a thousand men and won each time. ¶ And still, I have seen only the barest glimpse of what I could achieve. ¶ ⟨0009⟩ Really... ¶ Maybe you shouldn't press yourself so hard. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ I can see how dedicated you are to becoming a better swordfighter. ¶ But if you focus too much on a lofty goal, you might not notice when you reach it. ¶ And I have no doubt you will reach it. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ What is it, Marisa? ¶ ⟨000C⟩ Why do you waste your time speaking with me, Princess? ¶ ⟨0009⟩ Oh, am I not supposed to do that? ¶ ⟨000C⟩ It's not a matter of whether you should or should not. ¶ ⟨0009⟩ At first, I thought you were brusque and...maybe a little intimidating, too. ¶ But you're not like that at all. You're just shy--and a poor conversationalist. ¶ ⟨000C⟩ A poor-- ¶ ⟨0005⟩ You know, many of my fellow swordsmen still fear me. ¶ ⟨0009⟩ I'm sure they do. Your grace with the sword is something else. ¶ But when you're not fighting, you're completely different. More pensive. ¶ You're so dedicated to your goal. You have that far-off look in your eyes, ¶ like you're lost in thoughts of love or something like that. ¶ ⟨000C⟩ You've already made up your mind, Princess, so there's no point in my arguing. ¶ ⟨0009⟩ Then we agree! Oh, but there's one more thing. ¶ Just call me Tana. You don't have to keep calling me Princess. ¶ ⟨000C⟩ Why? ¶ ⟨0009⟩ We're friends now. ¶ ⟨000C⟩ Friends? ¶ ⟨0009⟩ That's right! So just call me Tana. ¶ I don't want you to worry about royal titles and formality when we talk. ¶ You say you've dedicated yourself to the sword, but... ¶ that doesn't mean you can't have a friend or two, does it? ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ ...... ¶ ⟨0005⟩ Well, Marisa? ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ No, that doesn't sound...bad. ¶ ⟨0009⟩ Great! Boy, I don't know what I would have done if you'd said no. ¶ But there it is. We're friends now, right, Marisa? ¶ ⟨000C⟩ As you say, Tana.
#0d13 [18段] D ⟨00090010@010F000C0010@011B000C⟩ Hey, Prince! How's it going? ¶ ⟨0009⟩ Gerik... ¶ I'm sorry you had to see that ugly side of me. ¶ ⟨000C⟩ Huh? What do you mean? ¶ ⟨0009⟩ At Renvall, when you stayed by me. ¶ If not for your loyalty, I would have fallen into the hands of those mercenaries. ¶ ⟨000C⟩ Ah, well, that's my job, innit? ¶ But what's your point? This is unlike you, Prince. ¶ ⟨0009⟩ I've guided men into battle countless times before that day. ¶ I've always tried to be a model commander, to guide others by my example. ¶ But...I found that many of my soldiers wanted a less severe example to follow. ¶ ⟨000C⟩ Ha ha ha... ¶ ⟨0009⟩ But you're different. I've known that from the day we first met. ¶ How do you stay so composed in the heat of battle? ¶ ⟨000C⟩ I don't know how to answer that... ¶ I suppose it's just in my nature. ¶ ⟨0002⟩ Long discussions on the battlefield, however, are not. Let's go already. ¶ ⟨0009⟩ Ahh...
#0d14 [35段] D ⟨00090010@010F000C0010@011B0009⟩ Nice work, Gerik... ¶ I see the Desert Tiger is still as fierce as ever. ¶ ⟨000C⟩ I can't believe my skill with the blade is known in circles as high as yours. ¶ Let me tell you, I didn't get into this line of work because I like fighting. ¶ It was a twist of fate that started me on this path... ¶ ⟨0009⟩ Really? But I've heard of your fame from no less a person than my father. ¶ He tells me your name was once known from shore to shore on this continent. ¶ ⟨000C⟩ The past is the past. I was just doing what I had to. ¶ If I hadn't, I never would have survived. ¶ But there's something about combat that just doesn't agree with my nature. ¶ ⟨0009⟩ If that's the case, why are you with these mercenaries? ¶ ⟨000C⟩ Ahh... The answer is so simple, you'll probably laugh. ¶ Back when I was a kid, a friend from my village said he wanted to be a mercenary. ¶ He said he was going to be famous, the greatest warrior in all the land. ¶ No matter how many times I told him to give it up, he wouldn't listen to me. ¶ Well, one day, he left for Jehanna. ¶ I didn't know what else to do, so I went with him and joined the guild, too. ¶ Stupid reason, isn't it? Anyway... ¶ I didn't particularly like fighting, and while I wasn't opposed to the money, ¶ I certainly wasn't in it for fame... ¶ I just couldn't let my friend go off and get killed. ¶ ⟨0009⟩ And where is this friend now? ¶ ⟨000C⟩ He went off and got killed. ¶ ⟨0009⟩ I see... ¶ ⟨000C⟩ So there was no reason for me to continue being a mercenary... ¶ But then there were other men who I considered to be my friends. ¶ I couldn't bring myself to abandon them... And so the years passed and here I am. ¶ The thing is I can't stand to see my  friends die. ¶ But if you're in this business long enough, people around you get killed. It happens. ¶ The only thing you can do is keep moving forward and try not to think about it. ¶ So... Yes, I'd have a problem if you got yourself killed. ¶ I've got no place else to go, and I'm tired  of trying to forget. ¶ ⟨0009⟩ Hmph... Do you really think I'd lose so easily? ¶ It won't do for you to underestimate me. ¶ ⟨000C⟩ Oh, uh... Right.
#0d15 [28段] D ⟨00090010@010F000C0010@011B0009⟩ Gerik. ¶ ⟨000C⟩ Eh? ¶ ⟨0009⟩ There's something I've always assumed to be true... ¶ Those born to royalty cannot show others any weaknesses or deficiencies. ¶ If they're not perfect at all times, their enemies will take advantage of them. ¶ ⟨000C⟩ Yeah? So? ¶ ⟨0009⟩ But meeting you has made me rethink that belief. ¶ My father told me before I left that I should watch you and learn from you. ¶ At the time, I believed there was nothing a mercenary could teach me. ¶ Now I know better. I am thankful to both my father and you. ¶ ⟨000C⟩ That's enough of that. In my opinion, you're much finer than I could ever be. ¶ The way you live, your manners, and your bearing... I could never pull it off. ¶ ⟨0009⟩ Me? What do you mean? ¶ ⟨000C⟩ Look at you! You're full of confidence. You've got pride. ¶ When I first met you, I thought, What a high-handed dandy. ¶ ⟨0009⟩ Did you just call me...a dandy? ¶ ⟨000C⟩ But that's just who you are. ¶ Being proud is not always a bad thing. ¶ You must have worked yourself near to death to preserve that pride. ¶ What I mean is that you never make excuses for losing or being beaten up. ¶ No matter the pain you face or hardship,  you keep on fighting to honor that pride. ¶ It's what defines you, and I can't say that I don't admire it. ¶ ⟨0009⟩ It comes naturally. ¶ I will be king one day, and I will make Frelia the greatest nation in all the world. ¶ It will be a wonderful kingdom of wealth  and power. ¶ When that day comes, I will command you to become general and lead Frelia's armies. ¶ No, I'll have you come and ask me to make you general. ¶ ⟨000C⟩ Ha ha ha! I can't wait!
#0d16 [23段] D ⟨00090010@010F000C0010@0122000C⟩ Well, hello. ¶ ⟨0009⟩ Imagine meeting you here. ¶ ⟨000C⟩ Yes... You know, I believe this is our first chance to speak privately. ¶ I am L'Arachel of the Theocracy of Rausten. It's a pleasure to meet you. ¶ ⟨0009⟩ I believe you already know my name. ¶ I am Innes, prince of Frelia. ¶ ⟨000C⟩ Speaking of Frelia... Oh, I remember, the seafood was delicious there. ¶ ⟨0009⟩ Yes. I would agree that the fish of my homeland is not unpleasant. ¶ ⟨000C⟩ Yes. ¶ However it does not compare with that of my home, Rausten. ¶ ⟨0009⟩ Is that so? ¶ I know not what fish your country has to offer, but I have a hard time ¶ imagining they could be that much tastier than our own. ¶ ⟨000C⟩ Your doubt is not surprising. ¶ Once this war is over, you must come and visit Rausten. ¶ I think it best if you try a wide variety of our fish for yourself. ¶ ⟨0009⟩ That's a good idea. I will most certainly do so. ¶ And perhaps you have not tasted all the fish Frelia has to offer. ¶ To be sure, you should visit again. Perhaps a culinary exchange is in order. ¶ It may be you change your opinion. ¶ ⟨000C⟩ We'll see. ¶ ⟨0006⟩ Very well, I accept your invitation. ¶ I will visit your country once more and taste your national dishes.
