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

#0ce5 [38段] D ⟨00090010@011A000C0010@012A000C⟩ Hey, Artur! You're looking pretty pleased with yourself today. ¶ Care to make a bet? ¶ If I win, we'll hit the training again tonight. ¶ ⟨0009⟩ No need for bets, Joshua. I'll be happy to train with you. ¶ ⟨000C⟩ You're volunteering? ¶ Are you feeling all right? Did you take a blow to the head? ¶ ⟨0009⟩ No, no. I'm fine. I'm just offering to help you out. ¶ It's easier than losing another bet to you. ¶ ⟨000C⟩ What do you mean? You've got even odds of winning. ¶ ⟨0009⟩ You must be joking! ¶ Out of the past 21 coin flips, I've won two, and you've won 19! ¶ Those are impossible odds to beat, so there's only one answer. ¶ You must have some divine betting power or something. ¶ If I can help you train, I will, but I don't want to lose anymore. ¶ ⟨000C⟩ Hmph... But that's no fun! ¶ All right, you don't have to train with me if you don't want to bet. ¶ ⟨0009⟩ ...Excuse me? ¶ ⟨000C⟩ I don't have any divine power. ¶ You've won 11 out of 21 coin tosses so far. We're about even. ¶ I was...cheating. Just a little, though. ¶ ⟨0009⟩ You cheated? I felt so guilty when I accused you earlier. ¶ I guess I just trusted-- ¶ ⟨000C⟩ Yep. That's your problem. ¶ I know trust and faith are important to you monkly types. ¶ However, on the battlefield, you can never trust your foe. ¶ If we were gambling for your life, and not for training, ¶ you'd be dead 19 times over. ¶ Well, I mean, you can only die once, but you get my drift. ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ I'm speechless... ¶ ⟨000C⟩ Ha ha ha. Good thing I'm a reasonably fair man, huh? ¶ No harm done, and you even learned a little something, didn't you? ¶ ⟨0009⟩ I suppose. ¶ ⟨000C⟩ So here's the deal. I want you to keep being my partner. ¶ But this time, I'll be teaching you a little bit about wagers. ¶ ⟨0009⟩ What's more important to you, Joshua? ¶ ⟨0005⟩ Gambling or training? ¶ I guess I don't even have to ask you that, huh? But no more cheating!
#0ce6 [25段] D ⟨000C0010@0129000C0080@000B0005000C0010@0110000C⟩ ...... ¶ ⟨0009⟩ Er... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Er, excuse me... ¶ If at all possible, uh...would you mind not stalking me like that? ¶ ⟨000C⟩ You noticed, huh? ¶ ⟨0009001100090010@01290009⟩ What did you expect? ¶ You've been at my back for days. I can't help but notice! ¶ What do you want from me? ¶ ⟨000C0080@000D000B0080@000D000B⟩ Aaagh! ¶ ⟨00090080@000B00090080@000A0008⟩ Hey! ¶ ⟨0005⟩ What was that for? ¶ ⟨000B0080@000E000C⟩ You dodged, huh? ¶ I knew your presence would be dangerous to me. ¶ ⟨0008⟩ Hm? ¶ ⟨0005⟩ What do you mean by... ¶ ⟨001500080080@000B0005000C0080@000D000B0080@000D000B⟩ Gah! ¶ ⟨00090080@000B00090080@000A0008⟩ Stop! ¶ ⟨0005⟩ P-please! Stop! ¶ ⟨000B0080@000E000C⟩ You did it again. ¶ Hm. This isn't good. Nobody else has dodged me twice. ¶ ⟨0008⟩ Wh-what are you saying-- ¶ ⟨00080011000C⟩ You're quick at escaping, too. ¶ You're dangerous. ¶ I'm afraid I can't let you threaten my natural superiority.
#0ce7 [30段] D ⟨00090010@0129000C0010@01100009⟩ You must be... ¶ ⟨000C⟩ You must be Knoll. ¶ I've been researching you. ¶ I also plan to find out your Achilles' heel before too long. ¶ ⟨0009⟩ ...Why would you do something like that? ¶ ⟨000C⟩ Because there's no one better than me. ¶ ⟨0009⟩ I'm sorry? ¶ ⟨000C⟩ I said there's no one better than me. And if there is, I have to stop him. ¶ I can't have you threatening my natural superiority here. ¶ ⟨0009⟩ Threatening your-- ¶ ⟨000C⟩ I've seen you. You use magic, and that makes you competition. ¶ And you use dark magic, which makes you the enemy of light. ¶ ⟨0009⟩ That's a common misconception, actually, about dark mages. ¶ And besides, we're allies here. ¶ ⟨000C⟩ No, not until we make it clear who is superior. ¶ ⟨0009⟩ Oh, fine... ¶ ⟨000C⟩ What, you think you're better than me? ¶ ⟨0009⟩ I never said that! ¶ Look, we're on the same side here. Does it matter who's better? ¶ ⟨000C⟩ Matter? Of course it matters! How could you possibly think it doesn't? ¶ Personally, I think I'm clearly superior to you. Don't you agree? ¶ ⟨0009⟩ Do what you like. ¶ ⟨000C⟩ ...... ¶ That was close. You were trying to trick me, huh? ¶ That's dirty pool. ¶ ⟨0009⟩ ...... ¶ ⟨0005⟩ What I'm saying is... ¶ ⟨000C⟩ It's not safe for me here. ¶ I must retreat...for now. ¶ ⟨0009⟩ ......
#0ce8 [23段] D ⟨00090010@0129000C0010@0110000C⟩ ...... ¶ ⟨0009⟩ Lute... ¶ ⟨000C⟩ Can I-- I just wanted to say I'm...sorry. ¶ ⟨0009⟩ Gotten over yourself, have you? ¶ ⟨000C⟩ No, but I've been watching you, and I've noticed something when you fight. ¶ Suffice it to say that I am now convinced that there's no one better than me. ¶ ⟨0009⟩ I...see... ¶ ⟨000C⟩ I must have miscalculated your abilities at first. ¶ I don't know why I thought you could have been better. ¶ Anyway, I'm sorry that I overestimated your skills. ¶ Well, if you'll excuse me. ¶ ⟨000C00110009⟩ You know, I think you may have missed the point. ¶ ⟨000C0010@0110000C⟩ ...... ¶ ⟨0009⟩ What seems to be the problem? ¶ ⟨000C⟩ ...No, nothing. ¶ See you... ¶ ⟨0009⟩ ...Oh, hold on. Lute. ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ Why don't you stay and chat for a moment? ¶ Now that I'm not a threat to you, we can relax and talk. ¶ If you don't mind, of course... ¶ ⟨000C⟩ Hm... All right. ¶ As long as we're in agreement about who's superior around here.
#0ce9 [39段] D ⟨00090010@0110000C0010@0118000C⟩ Hey, you. ¶ ⟨0009⟩ ...... ¶ I'm sorry, were you talking to me? ¶ ⟨000C⟩ There's nobody else here, is there? ¶ ⟨0009⟩ And who are you? ¶ ⟨000C⟩ I beg your pardon. ¶ I should have introduced myself. Kyle, of the Knights of Renais. ¶ ⟨0009⟩ Ah, I see. And I am Lute, mage of profound genius. ¶ ⟨000C⟩ Very well, Lute. The pleasure is mine. ¶ To tell you the truth, I've been looking for you. ¶ ⟨0009⟩ Has someone issued a search notice? Or is there a bounty on my head? ¶ Or is this perhaps a private matter? ¶ ⟨000C⟩ I...guess it would be that last one. I have a favor to ask. ¶ ⟨0009⟩ What would it be? ¶ My requests are classified into seven categories and 25 items. ¶ ⟨000C⟩ I don't know how it would be classified, but...I want you to help us fight. ¶ ⟨0009⟩ Why? ¶ ⟨000C⟩ I'm a strong believer that morale is best served by good leadership. ¶ A unit of knights, all trained by Renais's finest generals. ¶ But we're fighting no ordinary foe, and we need more diverse skills. ¶ That's where you come in. ¶ Because you can use magic, you could be invaluable in helping me ¶ develop unique battle strategies. ¶ ⟨0009⟩ So that's what you wanted me for, is it? ¶ ⟨000C⟩ How about it? Would you do it? ¶ ⟨0009⟩ Sure. Anything you say. I don't mind. ¶ ⟨000C⟩ I should warn you, I spend my time on the front line. ¶ I ride out to meet the enemy head- on rather than attacking from afar. ¶ It's a much riskier prospect than supporting from the rear guard. ¶ Is that going to be a problem? ¶ ⟨0009⟩ I have no objections. ¶ ⟨000C⟩ Excellent! I appreciate your help. ¶ I expect we'll be able to generate some stunning tactics together. ¶ You don't need to stay at the front the whole time. ¶ I'll give you a cue when to approach. ¶ ⟨0009⟩ Got it. ¶ I'll do whatever you say. ¶ ⟨000C⟩ I'm counting on you. ¶ ⟨0009⟩ You have nothing to worry about. There's no one better than me!
#0cea [29段] D ⟨00090010@0118000C0010@01100009⟩ Lute. ¶ ⟨000C⟩ Yes, sir. ¶ ⟨0009⟩ I was right about you. You've been a great help to us all. ¶ ⟨000C⟩ Well, of course I have! I told you there's no one better than me! ¶ ⟨0009⟩ Magic is an incredibly powerful force, isn't it? ¶ Sturdy armor, tough hide, it makes no difference to magic. ¶ I'm in awe of it. ¶ ⟨000C⟩ You're not so bad yourself. You're an incredible fighter. ¶ ⟨0009⟩ Thanks. ¶ ⟨000C⟩ Have you trained a lot? ¶ ⟨0009⟩ Yep. ¶ When I was young, there was a lad I hated losing to. ¶ Every day, I trained harder and harder in hopes of defeating him. ¶ ⟨000C⟩ So what happened? Did you finally beat him? ¶ ⟨0009⟩ Uh... ¶ Not as such, no. But I haven't lost to him in a while, either. ¶ We're evenly matched. I think we force one another to improve. ¶ ⟨000C⟩ I see. ¶ It's always good to have someone against whom you measure yourself. ¶ Aren't you glad you have this personal adversary? ¶ ⟨0009⟩ Uh-huh. ¶ You know, I think this is the longest conversation we've had. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ Well, uh... ¶ Not to sound rude, but I didn't take you as the kind to be interested in others. ¶ ⟨000C⟩ No, it's not rude at all. I just... got a little interested in you. ¶ ⟨0009⟩ I see. ¶ ⟨0005⟩ Keep up the good work. ¶ ⟨000C⟩ Yes, sir.
#0ceb [39段] D ⟨00090010@0110000C0010@0118000C⟩ Hooo... What a fight! How are you holding up, Lute? ¶ ⟨0009⟩ No problem, sir. ¶ I could keep this up all day! ¶ ⟨000C⟩ That's good to hear. ¶ But don't push yourself... You're vital to my strategy! ¶ ⟨0009⟩ Of course I am! There's no one better than me! ¶ ⟨000C⟩ I'd have to agree. This would be a lot harder without you along. ¶ This might seem forward, but... ¶ What do you do when you're not, well, fighting in wars? ¶ ⟨0009⟩ Me? Oh, I'm a student of magic. ¶ ⟨000C⟩ I guessed that much. What I mean is, do you have any hobbies? ¶ ⟨0009⟩ Hobbies? ¶ ⟨000C⟩ That's right. ¶ Take me, for example. I like to collect carved figurines of animals. ¶ I have a small collection of them back home at Renais. ¶ How about you? ¶ ⟨0009⟩ Does monk-watching count? ¶ ⟨000C⟩ Monk-watching? What are you talking about? ¶ Maybe I should ask a different question. Do you have any favorite foods? ¶ ⟨0009⟩ Out of everything I've had, curry of dried toad is my favorite. ¶ ⟨000C⟩ Er...right... ¶ ⟨0005⟩ Do you enjoy cooking? ¶ ⟨0009⟩ I don't cook much, but I'm sure I'd be good at it. ¶ I mean, I can cook with a single word, no fire necessary! ¶ ⟨000C⟩ Ha! ¶ ⟨0009⟩ I'm sorry? ¶ ⟨000C⟩ Ha ha ha ha ha! I never get bored talking to you. ¶ I can't explain it, but I find you so refreshing! ¶ ⟨0009⟩ Really? I like talking to you, too. ¶ ⟨000C⟩ ...... ¶ Lute. ¶ ⟨0009⟩ Yes, sir? ¶ ⟨000C⟩ Why don't you come to Renais once the war is over? ¶ ⟨0009⟩ Why not? No objections. ¶ ⟨000C⟩ Ha! No objections? That's your answer? Well, all right, then. ¶ Let's focus on getting through this war first, though. ¶ ⟨0009⟩ Yes, sir. ¶ ⟨000C⟩ I'm glad to have you with us. ¶ ⟨0009⟩ Me, too, sir.
#0cec [21段] D ⟨00090010@0111000C0010@012A000C⟩ Hey, I've been hearing good things about you lately. ¶ Everyone's real happy you've been helping to heal them. ¶ ⟨0009⟩ Really? That's nice to hear. ¶ I do what little I can, but I'm glad if I've been helpful. ¶ ⟨000C⟩ Oh, you have been, rest assured. ¶ You don't just mend flesh. Your smile eases all our pain. ¶ So, I may have lost our bet... ¶ but everything seems to have turned out for the best, right? ¶ ⟨0009⟩ Joshua... ¶ I just do what I can to help and to stay out of everyone's way. ¶ ⟨000C⟩ I'm just saying, you've saved a lot of lives out there. ¶ We've got other healers, I know, but you're more than that. ¶ You're special. ¶ I may be the most cynical of our lot, but even I can see that. ¶ ⟨0009⟩ Joshua... ¶ ⟨0005⟩ You're far too kind. ¶ ⟨000C⟩ Don't be so humble. You deserve the praise. ¶ ⟨0009⟩ If...if you say so. ¶ ⟨000C⟩ Well, I do. So keep it up. ¶ ⟨0009⟩ I'll do what I can. ¶ ⟨000C⟩ ...Nice smile.
#0ced [35段] D ⟨00090010@0111000F0010@012A0009⟩ Oh! ¶ ⟨000500090080@000B0009⟩ Aaaaaah!!! ¶ ⟨000F⟩ Watch out! ¶ ⟨0015000F0080@000E000C⟩ Nngh!! ¶ ⟨000C0080@000E0007000C⟩ An arrow!? Did someone set up a trap for us? ¶ Or is there someone here? An archer? Where is he? ¶ ⟨0009⟩ Joshua! ¶ You saved me. Thank goodness you were near. ¶ ⟨000C⟩ Yeah, well... I just happened to be in the neighborhood is all. ¶ ⟨0009⟩ You make light of it, but I truly appreciate that you were nearby. ¶ ⟨000C⟩ Well, uh... ¶ ⟨0005⟩ Are you all right? ¶ ⟨0009⟩ I'm fine, thank you. ¶ But it's only thanks to you, Joshua. You saved me. ¶ I'll try to be more attentive to my surroundings. ¶ ⟨000C⟩ Yeah, well... It's not always easy, you know? Especially when you're working. ¶ You concentrate pretty hard when you're doing your healing thing. ¶ Just focus on your work, and I'll keep an eye on you. Sound fair? ¶ ⟨0009⟩ Oh, no... I couldn't ask you to spend all your time protecting me. ¶ ⟨000C⟩ What, you don't want me to? ¶ ⟨0009⟩ It's not that at all! I rather like-- ¶ ... ¶ ⟨0005⟩ Um, never mind. ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ Say, you want to make a bet? ¶ ⟨0009⟩ Another... ¶ ⟨0005⟩ bet? ¶ Right here? In the middle of this battlefield? ¶ What did you intend to bet on this time? ¶ ⟨000C⟩ That you're gonna fall for me, sooner or later. ¶ ⟨0009⟩ What!? ¶ ⟨000C⟩ I'm betting yes, personally. ¶ ⟨0009⟩ Oh... This isn't the time for jokes... I-I just don't know. ¶ ⟨000900110005000C⟩ Hey, don't go running off! ¶ Sigh... I wasn't even joking...
#0cee [54段] D ⟨00090010@012A000C0010@01110009⟩ Ouch... ¶ ⟨000C⟩ Joshua, are you all right? Do you need medical atten-- ¶ ⟨0009⟩ Natasha, how did you get here so quickly? ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ I just...happened to be in the neighborhood. ¶ Are you hurt? ¶ ⟨0009⟩ Ugh. Yeah... But it's only a scratch. ¶ Still, if you could...take care of it. Please? ¶ ⟨000C⟩ Yes... ...... ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ ...... ¶ ⟨0006⟩ ...All done. ¶ ⟨0009⟩ Thanks. ...... ¶ Say, Natasha. Want to make a bet? ¶ ⟨000C⟩ On what? If this is another of your little jokes, I-- ¶ ⟨0009⟩ Will I make you happy? That's what we'll bet on. ¶ Are you in, or what? ¶ ⟨000C⟩ What? ¶ ⟨0009⟩ That's everything I've got. I can't up the ante any more. ¶ So how about it? Are you in? ¶ ⟨000C⟩ Are you...serious? ¶ ⟨0009⟩ Look into my eyes, and decide for yourself. ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ I... ¶ ⟨0009⟩ I serve the people, is that it? ¶ Listen, does it make any difference if you serve them in Grado or Renais? ¶ You can come with me. It'll work out, you'll see. I'll make it work. ¶ ⟨000C⟩ Joshua... ¶ ⟨0009⟩ Natasha. ¶ ⟨000C⟩ @0080@001D ¶ ⟨000C⟩ ...... ¶ ⟨00070007000C⟩ @0080@001C ¶ ⟨000C⟩ ...... I will... ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ accept your wager. ¶ ⟨0009⟩ You will? ¶ ⟨000C⟩ What I'm betting is my future. My happiness. ¶ ⟨0009⟩ Natasha... ¶ ... ¶ ⟨0005⟩ I can't afford to lose this one. ¶ ⟨000C⟩ You're right... ¶ And I hope from the bottom of my heart that you win. ¶ ⟨0009⟩ Don't worry. In a pinch, I never lose. ¶ Well, I mean, I lose sometimes. But not this time! ¶ ⟨000C⟩ At least...you won our last bet. ¶ ⟨0009⟩ Hm? Oh! Oh, yeah... That you'd fall for me. ¶ ⟨000C⟩ @0080@001D ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ ...That was easy. ¶ This bet, this is going to be a tough one. I'm gonna have to work at it. ¶ But knowing that I've won one bet already, at least I've got that. ¶ ⟨000C⟩ @0080@001C ¶ ⟨000C⟩ This war is terrible...but at least it brought us together.
#0cef [32段] D ⟨00090010@0111000C0010@01290009⟩ Master Knoll... ¶ ⟨000C⟩ I know you... You're Natasha, from the temple. ¶ ⟨0009⟩ Yes. I remember seeing you many times back in Grado. ¶ But this is the first time we've ever actually spoken. ¶ ⟨000C⟩ I don't know what it is, but clerics and mages seem to be like oil and water. ¶ And we mages can be an enigmatic bunch at times. Shadowy and sinister... ¶ Or at least, that's how I've always imagined you clerics saw us. ¶ ⟨0009⟩ Oh, no! I never-- ¶ Well, no. You're right. We had few dealings with the mages. ¶ But that's in the past. I have a question for you, Master Knoll. ¶ ⟨000C⟩ I think I can guess. It's about the Sacred Stones and Prince Lyon, is it? ¶ ⟨0009⟩ It is. ¶ My mentor died...trying to warn us about the threat our Sacred Stone posed. ¶ I want to know the truth. ¶ What is Emperor Vigarde up to? What is Prince Lyon's role in this? ¶ ⟨000C⟩ There are as many truths out there as there are people to tell them. ¶ Perhaps it's best simply to choose the truth with which you are most comfortable. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ In the eyes of your mentor, I would imagine we must have seemed quite evil. ¶ He imagined our magical studies using the Sacred Stone were sacrilege. ¶ I suspect he quite loathed the ancient magics he called dark. ¶ ⟨0009⟩ You're wrong... ¶ ⟨001500090080@000C000A⟩ My mentor wasn't like that at all! ¶ And isn't this war the direct result of all your dark magic research? ¶ ⟨000C⟩ ...... ¶ ⟨000A⟩ ...... ¶ ⟨000C⟩ Hm... Well, I suppose you are right about that. ¶ Your magic stems from faith in the unknowable, the divine presence. ¶ In contrast, dark magic stems from knowledge, from understanding. ¶ We distrust what we do not understand, and we strive to know the unknowable. ¶ Perhaps our disciplines truly are incompatible. ¶ ⟨000A⟩ ......
#0cf1 [45段] D ⟨00090010@0111000C0010@01290009⟩ Master Knoll... ¶ ⟨000C⟩ ...Still have questions, do you? I have told you all that I know. ¶ ⟨0009⟩ I'm not sure you did. ¶ You said that you could see...ripples of future disasters, is that it? ¶ And the greater the disaster, the more clearly you could read it? ¶ Does that mean you saw something? Some tremendous disaster to come? ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ And in knowing about the disaster, Lyon thought he could prevent it. ¶ Could he have... ¶ Was he studying the Sacred Stone to find a way to prevent this disaster? ¶ ⟨000C⟩ And what will you do, now that you know this, too? ¶ Haven't you called such knowledge blasphemous? ¶ ⟨0009⟩ I...don't know what to do. ¶ If my mentor were here, I think he might be able to guide me. ¶ But I'm still so inexperienced. I feel lost in this dilemma. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ But how can I not act on this? ¶ If I do nothing, knowing that something terrible will happen... ¶ If I could have helped... I... I don't know what to do. ¶ ⟨000C⟩ ...Within five years, half of Grado will be destroyed. ¶ ⟨0009⟩ Destroyed? ¶ ⟨000C⟩ In the southern half of the continent, there will be a terrible quake. ¶ The ground will shake violently. The earth will crack open wide. ¶ Cities will fall. Fields will burn in the earth's hot blood. ¶ Few will survive. This is what we have foreseen. ¶ ⟨0009⟩ How-- How can this-- ¶ ⟨000C⟩ I advise you to leave Grado. ¶ You might be able to escape the disaster if you head north to Renais or Frelia. ¶ ⟨0009⟩ No... I can't do that. ¶ When this disaster strikes, people will need help and healing. ¶ If I could help them even a little by staying behind... ¶ ⟨000C⟩ You would willingly risk certain death to save a handful of people? ¶ ⟨0009⟩ If I died serving Grado, I would have no regrets, Master Knoll. ¶ Thank you for sharing this. I will make the most of this knowledge. ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ Spoken like a true cleric. ¶ You would drop everything without hesitation just to help others. ¶ This is the difference between mages and priests. Knowledge versus sacrifice. ¶ Perhaps you might allow me to join you when the time comes... ¶ ⟨0009⟩ Master Knoll? ¶ ⟨000C⟩ If I am to honor Prince Lyon's intentions, I cannot flee this. ¶ I am not sure how best I can help, but I do not want anyone to die. ¶ Not if, by my action, I can save them. ¶ ⟨0009⟩ I understand how you feel, Master Knoll... ¶ Let our strengths be united, then, for the common good.
#0cf2 [19段] D ⟨00090010@0111000C0010@0113000C⟩ Oh, great. Perfect timing. You're a priestess, aren't you? ¶ ⟨0009⟩ Y-yes. I am. How may I-- ¶ ⟨000C⟩ Sorry, I'm in a bit of a hurry here. Uh, could you heal this little guy for me? ¶ ⟨0009⟩ Heal...who? ¶ ⟨0005⟩ Do you mean that kitten? ¶ ⟨000C⟩ Yeah, what's the matter? Can't you do kittens? ¶ ⟨0009⟩ No, that's not it. It's just, I was a little surprised to-- ¶ ⟨000C⟩ Whatever. Doesn't matter. If you can heal him, hop to it! ¶ ⟨0009⟩ Oh, yes... Sorry. ... ¶ ⟨000700150009⟩ There. He should be fine now. ¶ Aren't you a lucky little kitty? This sweet man saved you! ¶ ⟨000C⟩ Sweet man? Me? Heh. Lady, you don't know me. ¶ But thanks for saving him. ¶ ⟨0009⟩ Not at all. I couldn't let the little guy suffer. ¶ ⟨000C⟩ The name's Cormag. I'm glad I ran into you. ¶ ⟨0009⟩ I'm just glad I could help. My name is Natasha. ¶ ⟨000C⟩ Well, I owe you one for saving the cat. ¶ If you need any help, just call out, and I'll be here. ¶ ⟨0009⟩ I shall remember that, Cormag.
#0cf3 [24段] D ⟨00090010@0111000C0010@0113000C⟩ Hey, it's Natasha, right? ¶ ⟨0009⟩ Yes, that's right. How is the kitty doing? ¶ ⟨000C⟩ I took him back to his mother. ¶ I figured he belonged back with his mom. ¶ ⟨0009⟩ I agree. ¶ ⟨000C⟩ How about you? Where are your parents in all this? ¶ ⟨0009⟩ I haven't seen them since I joined the clerical order. ¶ We would write, but it's been a while since I heard from them. ¶ I wonder how they are. I've been worried about them. ¶ ⟨000C⟩ Are you from Grado, Natasha? ¶ ⟨0009⟩ Yes, I am. ¶ ⟨000C⟩ I thought so! You know what? That's where I'm from, too! ¶ Where were you born? I'm from the south myself. ¶ ⟨0009⟩ I was born in a village near the Renais border. ¶ ⟨000C⟩ Ah, well, you've got nothing to worry about then. ¶ When I joined the army, I was stationed near the border. ¶ Worst thing you've got to worry about there is bandits. ¶ ⟨0009⟩ Really? ¶ ⟨0005⟩ That's so good to hear. ¶ Thank you for telling me that. I get so worried. ¶ ⟨000C⟩ Ah, there. That's a nice smile you've got there. ¶ Cheers me up just looking at it, it does. ¶ Don't worry too much about your parents, Natasha. ¶ ⟨0009⟩ I won't, Cormag. And thank you. I mean it.
#0cf4 [32段] D ⟨00090010@0111000C0010@01130009⟩ ...Hello, Cormag. ¶ ⟨000C⟩ What's the matter? You've got your gloomy face on again. ¶ ⟨0009⟩ Doesn't this all get hard for you? ¶ ⟨000C⟩ This what? ¶ ⟨0009⟩ ... ¶ Ever since this started, we've been fighting nothing but Grado soldiers. ¶ These are our countrymen. Our families... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Every battle we win, I see only how many casualties we've caused. ¶ I'm a healer, but to win this, I must turn my back on my countrymen. ¶ I have to let them suffer, when all I want to do is help them. ¶ But... ¶ ⟨000C⟩ ...But what? ¶ ⟨0009⟩ Grado is responsible for all of this. Our homeland... ¶ Grado has caused so many deaths now. We have no choice but to fight. ¶ ⟨000C⟩ Ah. You see it now. That's the sad irony of the battlefield. ¶ I ride a wyvern and use my spear to bring low men who should be my allies. ¶ We each joined this cause in hopes of bringing Grado to its senses. ¶ Our country has set the world on its ear, and it's up to us to right things. ¶ ⟨0009⟩ I suppose... ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ You know something, Natasha? ¶ You should never be ashamed of the fact that you're from Grado. ¶ You have no debt to pay, no burden of guilt to bear. ¶ Grado was once a magnificent country. Do what you can to restore that glory. ¶ It took only a handful of men to turn Grado down the wrong path, ¶ but perhaps a mere handful of soldiers can set things right again. ¶ ⟨0009⟩ I understand, Cormag. I'll do what I know to be right, no matter what. ¶ I feel like a heavy fog has been lifted from my heart. Thank you. ¶ ⟨000C⟩ Ah, I just wanted to see that lovely smile on your face again. ¶ You and me, we've got lots to talk about, I think. Let's do this again. ¶ ⟨0009⟩ I'd love to.
