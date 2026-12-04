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

#0cf5 [32段] D ⟨00090010@012A000C0010@010F0009⟩ Hey, you're Prince Innes, aren't you? I'm Joshua. Nice to meet you. ¶ ⟨000C⟩ I'm sure. ¶ ⟨0009⟩ Well, now that we know each other... ¶ What say we play a quick game of chance, hm? ¶ ⟨000C⟩ Hm? What are you planning on doing with that coin? ¶ ⟨0009⟩ We're gonna have a little wager. What else? ¶ If I'm going to fight alongside someone, I want to know him. ¶ And there's no better way to get to know someone than a friendly wager! ¶ So... What do you say to a starter bet of...1,000? ¶ ⟨000C⟩ Betting? Here? You can't be serious. ¶ ⟨0009⟩ Hey now. I always take gambling seriously. Always. ¶ Whether you live or die on the field often comes down to luck. ¶ Every fight, you're putting your life in someone else's hands. ¶ You should be glad to meet up with such a lucky guy. ¶ ⟨000C⟩ You may rely on luck, but I prefer raw skill. ¶ However, we might as well. Put your money where your mouth is. ¶ ⟨0009⟩ Now you're talking! ¶ Right, here we go! ¶ ⟨00090080@000B00090006⟩ Heads or tails? What's your call? ¶ ⟨000C⟩ Tails. ¶ ⟨0009⟩ Let's see what we've got... ¶ Oh, well. It's heads. ¶ Too bad, Your Highness. You lost. ¶ ⟨000C⟩ What? That's impossible. I saw-- ¶ ⟨0009⟩ C'est la vie. ¶ Look closely. See? It's heads. ¶ ⟨000C⟩ That's strange... ¶ My eyes never fail me, but I could have sworn-- ¶ Hm. There seems to be more to betting than meets the eye. ¶ ⟨0009⟩ Figure that out already? You're a quick study. ¶ ⟨000C⟩ Yeah. ¶ Let's try that again. I'll get it this time...
#0cf6 [17段] D ⟨00090010@012A000C0010@010F000C⟩ Tails. ¶ ⟨0009⟩ ...Heads again. ¶ That's ten losses in a row. ¶ ⟨000C⟩ I don't care. Next bet. Double or nothing. Tails. ¶ ⟨0009⟩ Shouldn't you stop soon? ¶ Maybe you've got the cash back home, but you're on the road. ¶ And I'm willing to bet you're not carrying that much on you. ¶ ⟨000C⟩ No, keep going. ¶ I don't feel like quitting on a bad streak. ¶ ⟨0009⟩ Fine, fine... ¶ But then can we call it quits? ¶ You've let me win enough, and I don't want to bleed you dry. ¶ ⟨000C⟩ No. I won't let you leave, not while you're still ahead. ¶ Hurry up. We don't have the luxury of time here. ¶ ⟨0009⟩ What's that saying? The cooler the head, the hotter he bets? ¶ Something like that. And you seem pretty cool most of the time. ¶ I guess the old saying is true.
#0cf7 [50段] D ⟨00090010@012A000C0010@010F000C⟩ Thanks for waiting. Let's get started. ¶ ⟨0009⟩ You can't be serious. You want to keep going? ¶ ⟨000C⟩ Just flip the coin. ¶ ⟨0009⟩ ...Oh, brother. ¶ Your Highness, I have a little admission to make here. ¶ You have no chance of winning. The whole thing is rigged. ¶ ⟨000C⟩ Rigged... ¶ ⟨0009⟩ Yeah. You flip the coin ...like this. ¶ Then catch it in the hand. ¶ I'm the one holding the coin. ¶ I can turn it over any way I choose just by moving my palm a bit. ¶ ⟨00090080@000B0009⟩ Like this. ¶ ⟨000C⟩ Hmm... That's how you did it... ¶ I knew you were up to something. ¶ It was straining my disbelief that you could keep winning like that. ¶ Strange that I couldn't catch on to your little trick, though. ¶ ⟨0009⟩ That's nice of you to say, but I'm sure you must have suspected. ¶ There's a guy who hangs out near a pub in Jehanna. He's real smooth. ¶ His secret is to mix in just enough losses to make it look plausible. ¶ If you ever go there, you'll know the guy I'm talking about right away. ¶ ⟨000C⟩ Interesting. I've never had any experience with this sort of thing. ¶ One only has so much time when he's groomed to become the king, you know. ¶ ⟨0009⟩ I can imagine. ¶ But a king must have a wide range of knowledge, don't you think? ¶ When I was a journeyman, I lost a lot of money to scams like this. ¶ I started learning these tricks so they couldn't be used on me anymore! ¶ It's all rubbish, innit? But it's not a bad thing to add to your experience. ¶ ⟨000C⟩ I must hand it to you, you have a point. ¶ Some things, you can only learn firsthand, on the field. ¶ ⟨0009⟩ Well, I've given away enough of my secrets for one day. ¶ I'll give you back all the money I took you for, so go easy on me... ¶ ⟨000C⟩ Wait. ¶ ⟨0009⟩ Hm? ¶ ⟨000C⟩ There's no need to give it back. ¶ That I failed to see your trick was my own failing. ¶ ⟨0009⟩ You serious? ¶ All right. Good deal. You're a good man. ¶ Let's just call this your tuition fee, eh? ¶ ⟨000C⟩ ...Wait. ¶ ⟨0009⟩ Now what? What is it this time? ¶ ⟨000C⟩ We're still in the middle of the bet. ¶ We'll pick up where we left off. ¶ ⟨0009⟩ Are you saying... you want to keep going? ¶ ⟨000C⟩ Naturally. ¶ You've revealed your secrets to me. My luck is bound to change. ¶ I feel a winning streak coming on. ¶ ⟨0009⟩ ...Oh, brother. ¶ Well, you're persistent, I'll give you that much. ¶ Call it in the air. ¶ ⟨000C⟩ ...Tails.
#0cf8 [38段] D ⟨00090010@012A0009⟩ So, is today my lucky day? Or... ¶ ⟨00090080@000B000900060002⟩ Tails, hm? ¶ ⟨0005⟩ Oh, well. Luck's just not on my side today, I guess. ¶ ⟨0006000C0010@0122000C⟩ Oh, may I ask what you are doing? ¶ ⟨0009⟩ Hm? Oh, I was just checking my luck. ¶ Looks like today is not set to be one of my better ones. ¶ ⟨000C⟩ That's not good! ¶ Perhaps if you gave up that coin for some good, honest prayer... ¶ I have no need of luck, you see, for I benefit from divine grace! ¶ ⟨0009⟩ That sounds nice. I'd love to have a bit of that myself. ¶ All right, let's have a quick bet to see which is better. ¶ We'll test your divine grace against my good old luck. ¶ ⟨000C⟩ Oh, I could never give in to such a vile sin. ¶ Gambling is a pox, a boil upon the fair skin of mankind. ¶ ⟨0009⟩ That's going a bit far, don't you think? ¶ ⟨000C⟩ Gambling corrupts the masses, and I'll have none of it. ¶ Which is the more noble: to earn your keep or to swindle it? ¶ And besides, this is a battlefield, not a gambling hall. ¶ No, I simply will not indulge in such spiritual pollution here. ¶ ⟨0009⟩ Oh, you're really making too much of a big deal out of it. ¶ This is just a coin toss. You can flip a coin just about anywhere. ¶ ⟨00090080@000B0009⟩ Let's see... ¶ ⟨0002⟩ Well, heads or tails? What is it? ¶ ⟨000C⟩ Since you refuse to resist the evils of temptation... ¶ I shall have to teach you a lesson you won't soon forget. ¶ Heads! ¶ ⟨0009⟩ I knew you'd come around! Right, so let's see here... ¶ Hey! It's heads! You really are lucky! ¶ ⟨000C⟩ Huh? I won? ¶ Well, of course I won! I shouldn't be so surprised. It was fate. ¶ One as blessed as I could never lose at something so base as gambling. ¶ ⟨0009⟩ Great, so let's keep going. ¶ How about putting some money down this time? 100 gold coins? ¶ ⟨000C⟩ That's fine. ¶ Anything I win will, of course, fund only noble causes. ¶ ⟨0009⟩ That's my girl... ¶ Are you ready? Heads or tails, what's your call? ¶ ⟨000C⟩ Heads. What else?
#0cf9 [18段] D ⟨00090010@012A000C0010@01220009⟩ Hi, there. ¶ ⟨000C⟩ Hello, Joshua. ¶ ⟨0009⟩ Do you have a few minutes to spare? I wanted to win back my money. ¶ You were doing pretty well the other day. I was overconfident. ¶ But today, I'm feeling lucky. ¶ ⟨000C⟩ I accept your proposal. ¶ But remember, I think that gambling is an immoral, inexcusable pastime. ¶ You can tell it is wicked, because of how good you feel when you win. ¶ ⟨0009⟩ Can't disagree with you there. ¶ Last time, I went easy on you because you were an amateur. ¶ Don't think I'm gonna throw away my money like that today. ¶ ⟨000C⟩ I would never ask you to go easy on me, Joshua. ¶ After all, I have righteousness at my side, and I need no favors. ¶ ⟨0009⟩ Righteousness? Is that what you've got? ¶ And to think, you were the one telling me gambling was wrong! ¶ ⟨000C⟩ Oh, but it is wrong. I meant to teach you a lesson, and your lesson continues. ¶ When done for a just cause, surely gambling could not possibly be wrong. ¶ Now, let's see the color of your money!
#0cfa [31段] D ⟨00090010@012A000C0010@0122000C⟩ Look, Joshua! I won again! ¶ ⟨0009⟩ Arrrgh! ¶ ⟨000C0080@000E000C⟩ What do you mean, making such rude noises in front of a lady!? ¶ You're slowing down the game! ¶ ⟨0009⟩ Hold on, give me a break! ¶ You got me. I lost. I've had enough. ¶ It's just like you said. I shouldn't gamble anymore. ¶ ⟨000C⟩ Are you quitting on me? Where's your spirit? ¶ ⟨0009⟩ ...Man. I just don't get it. Not at all. ¶ You must really have some sort of divine powers on your side. ¶ I mean, I've been fixing every single game, and I still can't wi-- ¶ ⟨000C⟩ Fixing? What do you mean? The game's not broken. I'm doing fine! ¶ ⟨0009⟩ Uh... No, I-- Nothing. ¶ Anyway, I'm all done. I don't want to play with you anymore. ¶ Go take someone else for a ride. ¶ ⟨000C⟩ A ride? Like on a horse? What are you talking about? ¶ ⟨0009⟩ Look, what I'm trying to say is... ¶ You don't know anything, and you STILL managed to beat me! ¶ ⟨000C0080@000E000C⟩ What do you mean, I don't know anything? Oh! Such disrespect! ¶ What do you know, other than gambling? Tell me that! ¶ ⟨0009⟩ Hm? Let's see... ¶ I know how to survive in a desert, for one thing. ¶ ⟨000C⟩ I think we're all quite familiar with the hardships of travel by now! ¶ If that's all you've got, don't go around telling me I'M the ignorant one! ¶ ⟨0009⟩ Aaaah! Enough already! Fine! Fine! I was wrong!!! ¶ Anyway, the point is that I'm not gambling with you ANYMORE! ¶ ⟨000900110006000C⟩ Oh! He ran away! ...Why do they always run away? ¶ Who will I play with now? ¶ ⟨0002⟩ Oh, I have an idea! ¶ We can build a gambling hall in Rausten! Yes, I'm brilliant! ¶ I simply must bring this up with Uncle next time I see him!
#0cfb [35段] D ⟨00090010@011E000C0010@012A000C⟩ Hey, I hear you're good with a sword... ¶ ⟨0009⟩ Who are you? ¶ ⟨000C⟩ I'm Joshua. And you? ¶ ⟨0009⟩ Marisa. ¶ ⟨000C⟩ It's a pleasure. By the way, you ever hear this? ¶ ⟨0009⟩ Hear what? ¶ ⟨000C⟩ Well, I guess it was popular for a while, way back when. ¶ But when two swordsmen met on the battlefield--even allied swordsmen-- ¶ they would duel it out to test one another's worth with the blade. ¶ So what do you say? Don't you think it's time to revive this tradition? ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ You want me to kill you? ¶ ⟨000C⟩ No, no, no. I'm not saying we have to fight to the death! ¶ It's just a simple test of skill. ¶ ⟨0009⟩ ...Fine. As long as I get a chance to whet my blade's appetite. ¶ ⟨000C⟩ Er... Great! Now, what say we make this more interesting? ¶ If I win, you owe me, and if you win, then I owe you. ¶ ⟨0009⟩ Owe me what? ¶ ⟨000C⟩ ...I'm not quite sure yet. ¶ How about... Ah, yes. How about you owe me a favor. ¶ ⟨0009⟩ I'm not following you. ¶ ⟨000C⟩ No? ¶ ⟨0009⟩ But it doesn't matter. I'm not going to lose to you. ¶ ⟨000C⟩ Now you're talking. ¶ ⟨0009⟩ Then let's get started. ¶ ⟨000C⟩ Whoa! Hold your horses! Where's the hurry? Let's do this another day. ¶ After all, I like to savor the anticipation a little bit. ¶ ⟨0009⟩ I don't get it, but fine. ¶ ⟨000C⟩ Great! We're all set then. ¶ Next time we meet, we cross swords. Deal? ¶ ⟨0009⟩ ... ¶ There's nothing to anticipate. You're simply going to lose. ¶ ⟨000C⟩ Well, I don't know about that. ¶ See you later. I'm looking forward to it. ¶ ⟨0009⟩ Same here.
#0cfc [36段] D ⟨00090010@012A000C0010@011E000C0080@000C00090080@000A0008⟩ Oh... Tsk! ¶ ⟨001500080080@000B000A0080@000D000B⟩ ...! ¶ ⟨0015000B0080@000F000D0080@000F000D0080@000C00090080@000A0008⟩ Dang...! There!! ¶ ⟨001500080080@000B000A0080@000D000B⟩ Ha! ... ¶ ⟨00090011000B0011000700090010@012A000C0010@011E0009⟩ Whew... After a match like that, I can be happy with a tie! ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ You're better than I thought. ¶ ⟨000C⟩ You're not too bad yourself. ¶ ⟨0009⟩ Heh... Thanks. ¶ But remember, I was at a slight disadvantage, so... ¶ ⟨000C⟩ I must admit, I did hold you at a slight disadvantage. ¶ However, we are closely matched, despite our incompatible styles. ¶ I simply couldn't land a decisive blow. But it was all worthwhile. ¶ After all, I've learned, and that is worth far more than any wager. ¶ ⟨0009⟩ I see. You're a quick one, aren't you? ¶ How did you get that good? ¶ ⟨000C⟩ Fighting is all I have. ¶ ⟨0009⟩ You live for the sword, eh? ¶ I prefer rolling the dice to swinging the sword, you know? ¶ ⟨000C⟩ ...Why is that? ¶ ⟨0009⟩ Whew... ¶ ⟨0005⟩ I thought you'd never ask. ¶ You're asking how I got hooked on gambling, right? ¶ Let me see... There's not much to tell. ¶ I guess by the time I realized it, it was already too late. ¶ I'd grown bored of everything before I discovered gambling. ¶ But then I saw it--gambling was like life, in short little bursts. ¶ Life itself is just one big gamble! That's how I see things. ¶ ⟨000C⟩ I see. ... ¶ I don't know anything about gambling, but it was a good duel. ¶ We must try this again soon. ¶ ⟨0009⟩ What, with no wager? That doesn't sound very fun. ¶ ⟨000C⟩ Suit yourself. ¶ ⟨0009⟩ You mean that? Then we'll have another bet. ¶ I'll win next time. See you later. ¶ ⟨000C⟩ See you.
#0cfd [48段] D ⟨00090010@012A000C0010@011E000C0080@000F00090080@000D000B⟩ There! ¶ ⟨001C000D⟩ Ho! ¶ ⟨0015000D0080@0011000B0080@000C000A⟩ ...... ¶ ⟨0005⟩ How's this? ¶ ⟨001D000F0080@000F000D⟩ Oof... ¶ ⟨000A0011000D0011000700090010@012A000C0010@011E0009⟩ Whew... Looks like I won this time. ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ I made a mistake. ¶ ⟨0009⟩ No, you're just having a bad day. ¶ And it's not like I had a decisive victory this time. ¶ I'd say we're still just about even. ¶ ⟨000C⟩ All that matters is that I didn't win. ¶ You won the bet. What do you want me to do? ¶ ⟨0009⟩ Oh, you remembered our last bet! That makes me happy. ¶ All right, here goes... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ I want you to be my partner for a while... ¶ How's that sound? ¶ ⟨000C⟩ What? ¶ ⟨0004⟩ Your partner? ¶ ⟨0009⟩ Don't get the wrong idea. I just meant for training. And gambling. ¶ ⟨000C⟩ So, nothing would change... ¶ ⟨0009⟩ Well, I suppose, but there's still a point to it all. ¶ ⟨000C⟩ What's that? ¶ ⟨0009⟩ If I train with you, I'm going to become a better swordsman. ¶ And if we train together, maybe we'll each learn something. ¶ ⟨000C⟩ I could ask nothing better. ¶ ⟨0009⟩ And there's something that I want to do soon when the war is over. ¶ It's something that can't be done in a single day or overnight. ¶ You could probably call this the biggest gamble of my entire life. ¶ I'm going to have to hone my skills, and I'll need someone to help me. ¶ What do you say, Marisa? Won't you lend me a hand? ¶ ⟨000C⟩ I'm good for fighting, and not much else. ¶ ⟨0009⟩ You think? I doubt that's true. ¶ Well, think about it. ¶ ⟨000C⟩ ...I'll do it. ¶ ⟨0009⟩ I know this is a gamble, but... gambling is my hobby. ¶ ⟨000C⟩ I see that. ¶ ⟨0009⟩ Well, don't let me down. ¶ ⟨000C⟩ I won't. But try to keep it interesting, all right? ¶ ⟨0009⟩ Heh. Then I'll do my best to keep you entertained. ¶ And remember what I said... Life is a gamble. ¶ You never know what'll happen. ¶ But don't worry. I'm sure you won't be bored. ¶ Besides, how often do you meet someone you can spar with? ¶ Not to mention someone who can actually beat you! ¶ ⟨000C⟩ I'll win next time, though. ¶ ⟨0009⟩ That's the spirit, Marisa.
#0cfe [20段] D ⟨00090010@011B000C0010@012A000C⟩ You're Gerik, right? Head of that band of mercenaries? ¶ ⟨0009⟩ Where's your respect? I've got a title. Use it. ¶ ⟨000C⟩ Oh... My mistake. Pardon me. I'm Joshua. ¶ I heard you once commanded a band of over a hundred mercenaries. ¶ I've been wanting to talk to you. ¶ ⟨0009⟩ Huh. So that's what you've heard, is it? You look a bit on the rough side. ¶ Yeah, I can see it in your eyes. You're no ordinary swordsman, are you? ¶ ⟨000C⟩ ...It's just like they said. ¶ You're a natural leader. Commanding and observant--it's a rare combination. ¶ ⟨0009⟩ Ah, thanks. So what brings you over here, anyway? ¶ Didn't just come here to say hello, did you? ¶ ⟨000C⟩ You ARE a sharp one. ¶ ⟨0009⟩ Not half as sharp as your sword, from what I've seen out there. ¶ ⟨000C⟩ Actually, I'm here with an offer, but I didn't want to rush into it. ¶ I'd hate to mess this one up. ¶ I can't go into the details just now, but it's a big job. ¶ I'm guessing it'll pay pretty well, too. ¶ ⟨0009⟩ I see. ¶ Well, you have me curious. I'm looking forward to hearing your offer. ¶ ⟨000C⟩ You should be.
#0cff [29段] D ⟨00090010@012A000C0010@011B0009⟩ Hey, Gerik. ¶ ⟨000C⟩ Is that you, Joshua? So, I hear you like to gamble. ¶ ⟨0009⟩ You hear right. Care to try your luck? ¶ ⟨000C⟩ Ha ha ha. I'll pass. ¶ But tell me, why do you like gambling so much? ¶ ⟨0009⟩ I've got my reasons. Mostly, I just like to believe in my own luck. ¶ ⟨000C⟩ Luck? ¶ ⟨0009⟩ Oh, yeah... ¶ See, you can have all the skill in the world and still have a bad day. ¶ It doesn't take much for the most fortunate man around to have a fall. ¶ A royal family at the height of their power gets betrayed, and that's the end. ¶ It's life really, innit? ¶ ⟨000C⟩ Hmm... You've got a point there. ¶ But you know, Joshua, you don't want to use luck as an excuse. ¶ Don't blame luck if you lose a fight. Blame yourself, but not luck. ¶ Renais didn't fall because of bad fortune. It was malice that did it. ¶ You're right--there's good luck and bad, but it's no excuse for failure. ¶ ⟨0009⟩ Well, that's a good point you've got there. ¶ But I think I'll just keep believing in my luck for now. ¶ ⟨000C⟩ Whatever works for you. ¶ If you're an even match against someone, sure, luck is a factor. ¶ But you're not counting on luck alone, are you? ¶ You're a fine swordsman, and that isn't all luck's doing there. ¶ ⟨0009⟩ You are far too observant. We're lucky you're on our side. ¶ ⟨000C⟩ That's the best compliment a mercenary can get. ¶ ⟨0009⟩ Call it a hunch, but I think this is the start of a long friendship. ¶ ⟨000C⟩ You think so, huh? ¶ I wonder if that's just a lucky guess. ¶ ⟨0009⟩ Well, I'm a lucky guy.
#0d01 [31段] D ⟨00090010@0116000C0010@0118000C⟩ Hello, Forde. ¶ ⟨0009⟩ Hmm? ¶ ⟨0005⟩ Oh, Kyle! How have you been? ¶ ⟨000C⟩ What are you doing out here? Are you-- ¶ ⟨0006⟩ Are you painting? ¶ ⟨0009⟩ No! I-- Well, yes. Actually, I'm not so much painting as sketching. ¶ I use this piece of charcoal to draw and shade, like this. ¶ ⟨000C⟩ You know we're in the middle of a battle, don't you? ¶ What if someone attacks while you're distracted? ¶ ⟨0009⟩ Calm down, calm down. ¶ I just like to keep a record of our battles with these pictures. ¶ ⟨000C⟩ You're just rationalizing! ¶ You're a cavalier--it's time to start acting like one. ¶ ⟨0009⟩ Fine, fine. I'll stop. ¶ As you command, Sir Kyle, commander of the Knights of Renais. ¶ ⟨000C⟩ ...Oh, brother. Do you have to make everything so difficult? ¶ ⟨0009⟩ If you don't want the hassle, stop telling me what to do! ¶ ⟨000C⟩ Then stop fooling around on the battlefield. ¶ Seriously, wasting my time on an idiot like you is just stupid. ¶ ⟨0009⟩ Huh? ¶ ⟨0005⟩ Did you say something? ¶ ⟨000C⟩ Nothing! ¶ If you have so much time to waste drawing, let's have a quick spar. ¶ ⟨0009⟩ What! You want to spar? Now? ¶ ⟨000C⟩ Yeah, that's right. I don't waste time. ¶ I take care of my weapons, my horse, and myself. ¶ And not just that--I also make sure our morale is good and our men are safe. ¶ ⟨0009⟩ You're thorough, aren't you? ¶ ⟨000C⟩ I'm a knight. It's my duty. ¶ ⟨0009⟩ You really need to take yourself less seriously. ¶ ⟨000C⟩ And you need to take your duty MORE seriously.
#0d02 [33段] D ⟨000C0010@0116000C⟩ @0080@001E ¶ ⟨000C⟩ Yaaaaaaawn... ¶ Oh, why am I so sleepy? ¶ ⟨00090010@01180009⟩ Forde! Are you falling asleep on the battlefield!? ¶ What is wrong with you, man!? ¶ ⟨000C⟩ @0080@001C ¶ ⟨000C⟩ What are you so fired up about? You're really ruining my nap. ¶ ⟨0009⟩ You have no sense of self-preservation, do you? What is wrong with you? ¶ You lack even the common sense of an infant, you know that? ¶ ⟨000C⟩ Oh, you're one to talk. ¶ When you were a baby, you were planning out strategies to take over the nursery. ¶ You were stuck up then, and you're stuck up now. And STILL the ladies liked you! ¶ ⟨0009⟩ You leave them out of this! Women have nothing to do with it. ¶ ⟨000C⟩ They don't? Oh, come on! ¶ Isn't it important to have an heir to carry your standard when you're gone? ¶ Take your sister, Mia--she married into a nice Frelian family, didn't she? ¶ I'm just curious who would ever settle for such an uptight knight as you. ¶ You ever think about that? You think you might meet her in this war? ¶ ⟨0009⟩ That's not what I'm here for! ¶ ⟨000C⟩ Ha ha ha ha. Of course not. But I bet you're still a ladies' man, huh? ¶ I know you--you're a perfect gentlemen, always nice to the ladies. ¶ I remember when you were little, you were always the first to help when ¶ you saw a little girl crying. You would go running up to lend a hand. ¶ I still remember how impressed I was that you would do that. It was cool. ¶ ⟨0009⟩ I just could never turn my back on someone in need. ¶ It is what's expected of a knight. ¶ ⟨000C⟩ Yeah, but you weren't a knight yet! ¶ ⟨0009⟩ Well, it's...expected of someone who aspires to be a knight, too! ¶ ⟨000C⟩ You've got an answer for everything! ¶ But, I have to admit, you've also got my respect. You're a good guy. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Wow! Now you're embarrassed. ¶ ⟨0009⟩ Forde!
#0d03 [44段] D ⟨00090010@0116000C0010@0118000C⟩ Whew... ¶ ⟨0009⟩ What's wrong, Kyle? You're the one who looks tired this time. ¶ ⟨000C⟩ Oh, Forde. It's you. I was just lost in thought for a moment. ¶ I figured that I could use a little breathing room. ¶ I guess that's why you paint your landscapes, isn't it? ¶ ⟨0009⟩ That's right. You see it now? ¶ Everyone needs a little space to think, even on the battlefield. ¶ ⟨000C⟩ Well, I wouldn't go so far as to approve of painting during a battle. ¶ What if the younger soldiers started to copy your example? ¶ However, I see your point. Everyone needs a way to clear one's head. ¶ So... How long have you been doing those drawings, anyway? ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ What's the matter? Forgotten when you started? ¶ ⟨0009⟩ ... ¶ I started drawing and painting when my mother died. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ When I was young, I won a tournament for training swordsmen... ¶ ⟨000C⟩ I remember that. I took second place. ¶ ⟨0009⟩ She seemed far more pleased at a picture I'd drawn of her than at my victory. ¶ She kept that picture near her always, and she looked at it often. ¶ She rejoiced more in my skill with the brush than in my skill with the sword. ¶ I never understood why... Not until recently, at any rate. ¶ ⟨000C⟩ Your mother was very kind. I remember that about her. ¶ I'm sorry that she fell ill while you were so young. ¶ ⟨0009⟩ I feel lucky--I have my memories of her, after all. ¶ Franz, though... He was too little to talk or even walk. ¶ That's why I kept that picture of her hanging in our home. ¶ ⟨000C⟩ So that's the story behind that picture in your house... ¶ I didn't realize you drew it. ¶ I remember watching you practice swordplay when we were little. ¶ I wanted to be like you, and I was irritated that I didn't practice more. ¶ I got so upset with myself when I lost the tournament to you. ¶ That's why I work so hard to keep practicing and improving my skills. ¶ ⟨0009⟩ ...I didn't know... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Oh, man. It's not like me to get this introspective. ¶ What is it about you that makes me talk so much? ¶ Come on, let's go. ¶ ⟨000C⟩ Heh. All right. ¶ Oh, and, Forde... ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ When this whole war is over, teach me how to paint. ¶ ⟨0009⟩ Yeah, all right. Fine. But we both have to get out of here alive first. ¶ ⟨000C⟩ It's a deal.
#0d04 [21段] D ⟨00090010@012B000C0010@0118000C⟩ You're Selena, aren't you? Commander of Frelia's pegasus knights? ¶ ⟨0009⟩ I am. ¶ And I know who you are. You are Sir Kyle, cavalier of Renais. ¶ ⟨000C⟩ I'm honored that you know my name. I don't believe we've met, have we? ¶ ⟨0009⟩ We met once, about ten years ago or so. You may have forgotten. ¶ ⟨000C⟩ Ten years ago... ¶ ⟨0005⟩ Wait, you're...THAT Syrene!? ¶ ⟨0009⟩ So, you've finally remembered me? ¶ ⟨000C⟩ Do I ever! I didn't think I'd ever see you again. ¶ ⟨0009⟩ Well, Sir Kyle, you certainly have turned out well. ¶ ⟨000C⟩ Oh, please. Let's do away with the honorifics, shall we? ¶ ⟨0009⟩ Of course, Kyle. Ah, you haven't changed at all. It takes me back. ¶ ⟨000C⟩ I barely recognized you, Syrene. You look completely changed. ¶ I had no idea you'd become a knight--a pegasus knight, no less! ¶ ⟨0009⟩ That's nice of you to say. So I've grown, have I? ¶ ⟨000C⟩ You've grown a lot. It's a shame we have to be reunited on a battlefield. ¶ ⟨0009⟩ You're right about that. We ought to sit down and talk soon. ¶ ⟨000C⟩ I'd like that, too, Syrene. But let's finish off this lot first, shall we? ¶ ⟨0009⟩ All right, but don't try to be a hero like last time, all right? ¶ ⟨000C⟩ A hero? What did I do? ¶ ⟨0009⟩ Well, that's your homework. See if you can't remember.
