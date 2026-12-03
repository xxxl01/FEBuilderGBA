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

#0cb3 [30段] D ⟨00090010@01090009⟩ Hmm... ¶ ⟨000C0010@010E000C⟩ Ross. ¶ ⟨0009⟩ Oh! Hi, Dad. ¶ ⟨000C⟩ What are you thinking about? ¶ ⟨0009⟩ Nothing... ¶ Well, maybe just... What was Mom like? ¶ ⟨000C⟩ Your mother... Well... Where do I start? ¶ In many ways, she was very similar to Princess Eirika. ¶ ⟨0009⟩ Princess Eirika? ¶ ⟨000C⟩ Yes. She was gentle, but also very strong. She could share others' pain. ¶ ⟨0009⟩ I see. ¶ ⟨000C⟩ What's wrong? Do you miss her? ¶ ⟨0009⟩ I was just thinking... ¶ When was the last time we  visited her grave? ¶ Not since we left the village and started this journey... ¶ It's been so long. She must be lonely... ¶ ⟨000C⟩ Ross... ¶ ⟨0009⟩ When the bandits attacked the village, we had to leave. ¶ But Mom's grave is still there. ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ Dad... ¶ ⟨000C⟩ Ross. Let's go home when the war is over. ¶ To the village where Risa rests. ¶ ⟨0009⟩ Dad... ¶ ⟨000C⟩ We can rebuild the village again, just the two of us. ¶ After all, that's where we belong... You, me, and...your mother. ¶ ⟨0009⟩ Yes! ¶ ⟨00090080@000B0009⟩ All right. But I'll have to be a lot stronger to help with that. ¶ ⟨00090080@000C000A⟩ So we'd better start training, Dad! ¶ ⟨000C⟩ If you insist. Show me what you've got!
#0cb4 [27段] D ⟨000C0010@010E00090010@01090009⟩ Eeeyeeergh! ¶ ⟨00090080@000D000C⟩ That all you got? ¶ ⟨000B0080@000C000A⟩ Awww! ¶ ⟨0006⟩ Mmmmgrrrr... Ha! ¶ ⟨000A0080@000D000C0080@000F000D⟩ Gah! ¶ ⟨0006⟩ Ha! ¶ ⟨000D0080@000E000B0080@000B0009⟩ Gah... ¶ ⟨0006⟩ Wahhhhhh!! ¶ ⟨00090080@000D000C0080@000F000D⟩ Hm?! ¶ ⟨0006⟩ Haaaah! ¶ ⟨000D0080@000E000B⟩ Whoa! ¶ ⟨0015000B0080@00100007000C⟩ All right... ¶ ⟨0005⟩ Good. That's it for today. ¶ ⟨000E001100090010@01090009⟩ Whew! Wow! ¶ ⟨000C⟩ Whew. ¶ ⟨0009⟩ You're so strong, Dad. ¶ ⟨000C⟩ Ha ha ha! You're finally getting the  hang of it, boy! ¶ Your stroke is heavier, and your swing has definitely improved. ¶ ⟨0009⟩ Yes. ¶ I've been practicing all the time, even when I'm not in battle. ¶ Maybe someday, I'll even surpass you! ¶ ⟨000C⟩ You're getting stronger, no doubt about it. But I'm not going to LET you win. ¶ You'll have to get there yourself. ¶ ⟨0009⟩ Now you're talking! The higher the hurdle, the bigger the reward. ¶ All right, I'm gonna go practice my swing! See you later, Dad! ¶ ⟨000C⟩ All right, boy. ¶ ⟨000200090011000C⟩ Risa, you'd be so happy. Ross has grown into a strong young man.
#0cb5 [20段] D ⟨00090010@0109000C0010@010E000C⟩ Ross. ¶ ⟨000C0080@000D0009⟩ What is it, Dad?! Ow... Ow! Ow! What are you doing? ¶ That hurts! You're crushing my shoulder! ¶ ⟨000B⟩ Ross... ¶ ⟨0009⟩ What's wrong, Dad? ¶ ⟨000B⟩ Ross... I'm going to be sentimental for a moment. Bear with me. ¶ ⟨0009⟩ Huh? ¶ ⟨000B⟩ You may be almost grown, but you're all I've got in this world. ¶ It's true that your skills have improved, but don't act foolishly. ¶ ⟨0009⟩ Huh? ¶ ⟨000B⟩ There's no greater tragedy than when a parent must bury his child. ¶ Do you see where I'm going with this? ¶ ⟨00070009⟩ Yes...I understand. It's just weird to hear you talking like this... ¶ I guess I have been getting a big head.  No one is invincible. ¶ ⟨000B⟩ Yes, that's right. ¶ And when you start to think you are, that's when you're the most vulnerable. ¶ ⟨0009⟩ I was just all puffed up when you said I had improved. I'll be careful from now on. ¶ I haven't told this to anyone, but I guess dads can see these things. ¶ ⟨000B⟩ No matter how old you get, you'll  always be my son. ¶ ⟨0009⟩ Yes, and I'll always look up to you!
#0cb6 [31段] D ⟨00090010@0123000C0010@010E000C⟩ You must be Dozla. ¶ ⟨0009⟩ That's right! Who are you? ¶ ⟨000C⟩ My name is Garcia. Sir Dozla, I've  been hearing a lot about you lately. ¶ ⟨00090080@000B0009⟩ Only good things, I hope! Ha ha ha! I've heard of you, too, Sir Garcia. ¶ Mostly about your incredible strength! Hey, would you mind lifting this boulder? ¶ Just kidding! Ha ha ha! ¶ ⟨000C⟩ Ha ha. It's not a big deal. Are you normally this...energetic? ¶ ⟨0009⟩ Well, I stuffed myself, so  I'm feeling pretty great! ¶ ⟨000C⟩ You can't fight on an empty stomach. ¶ Eating is very important to keep up  your strength. Especially breakfast. ¶ I've heard that in some cultures, they call breakfast first break. ¶ ⟨0009⟩ What's that? What do they break? ¶ ⟨000C⟩ A fast. ¶ ⟨0009⟩ A fast what? Huh? Speak plainly! I don't understand all this talking in circles. ¶ ⟨000C⟩ We don't eat anything while we sleep, so it's as if we are fasting. ¶ So, the meal you eat in the morning breaks that fast. ¶ This means that breakfast is an  especially important meal. ¶ ⟨0009⟩ Huh. Who would have thunk it? ¶ The only thing I consumed this morning was knowledge! ¶ ⟨000C⟩ What do you mean? ¶ ⟨0009⟩ Just that I make it a point to learn other disciplines. ¶ You have to if you want to grow as a fighter. ¶ ⟨000C⟩ I completely agree. ¶ Young men in this army are strong in  their specific fields, but weak in others. ¶ The art of complete training has been lost on the younger generation, I'm afraid. ¶ ⟨0009⟩ Yes, that's right! Back in our day, fighters had to learn many disciplines ¶ in case they had to fill in for a  wounded teammate. ¶ I've always wanted to learn archery. ¶ The delicate precision is the opposite of fighting with an axe. ¶ ⟨000C⟩ Me, too. Why don't we meet sometime and study it together? ¶ ⟨0009⟩ That's a great idea!
#0cb7 [30段] D ⟨00090010@010E000C0010@0123000C⟩ Garcia! ¶ ⟨0009⟩ Hello there, Dozla! ¶ ⟨000C⟩ I had a great time last time! ¶ ⟨0009⟩ Yes, indeed. ¶ ⟨000C⟩ I just love sparring! It's like having a conversation, except with weapons! ¶ ⟨0009⟩ You DO know that you're not supposed to swing the bow like an axe, right? Ha ha! ¶ ⟨000C⟩ I was only clowning around! ¶ I'm recalling that a certain someone loaded the arrow in the wrong direction ¶ and nearly impaled his shoulder. Hmmm. Now, who could that have been? ¶ ⟨0009⟩ That was a defect in the arrow! ¶ ⟨000C0080@000E000C⟩ Ha ha ha ha ha! I'm sure! ¶ ⟨0009⟩ Maybe you just can't teach old dogs new tricks. ¶ ⟨000C⟩ I don't believe that's true at all. ¶ You're magnificent with an axe. How  hard can it be to learn something new? ¶ ⟨0009⟩ No, you're the great one.  You're a menace to the enemy! ¶ ⟨000C⟩ Where did you learn to fight like that? ¶ ⟨0009⟩ Well, I used to lead troops in Renais. I learned the basics there... ¶ Once I retired, I was living on a mountain. ¶ My daily chores involved swinging an axe, although just for splitting firewood. ¶ ⟨000C⟩ See? You learned how to apply your skills to different fields. ¶ Maybe archery just isn't our thing. We should try something else. ¶ ⟨0009⟩ What do you suggest? ¶ ⟨000C⟩ How about magic? ¶ ⟨0009⟩ Hmmm... ¶ ⟨000C⟩ It can't be that difficult to learn. ¶ As far as I can tell, it's just a bunch of arm waving and shouting gibberish. ¶ ⟨0009⟩ You do have a point. ¶ ⟨000C⟩ Let's practice sometime soon. ¶ ⟨0009⟩ I'm looking forward to it...Mage! ¶ ⟨000C0080@000E000C⟩ Ha ha ha ha! Yes, indeed!
#0cb8 [23段] D ⟨00090010@0123000C0010@010E000C⟩ That did not go as well as I had hoped. ¶ ⟨0009⟩ Well, that's not entirely true, is it. ¶ ⟨000C⟩ It would have helped if you hadn't whacked me in the head with the staff. ¶ ⟨0009⟩ I didn't mean to hit you! You just got in the way when I was...conjuring. ¶ ⟨000C⟩ I still have a lump on my head. ¶ ⟨0009⟩ I feel badly about it, all right? ¶ Besides, I think you're forgetting that I also healed you with that staff! ¶ ⟨000C⟩ No, you didn't!  You burned my beard clear off! ¶ ⟨0009⟩ Oh, yes. That's right. ¶ ⟨0005⟩ I'm sorry. ¶ ⟨000C⟩ Hmph. ¶ ⟨00090080@000B0009⟩ You have to admit, though, you looked quite dashing without that beard. ¶ It took at least ten years off of your appearance. No, at least twenty! ¶ ⟨000C⟩ You really think so? ¶ ⟨0005⟩ I can't stop smelling burnt hair. ¶ ⟨0009⟩ But, wait! At least give me credit for  making it grow back that quickly. ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ Very well. ¶ It grew back nicely. Thank you. ¶ ⟨0009⟩ You're welcome! ¶ ⟨000C⟩ This little foray into other disciplines  has certainly taught me a lot. ¶ ⟨0009⟩ Me, too! ¶ After all this, sword fighting should be a piece of cake!
#0cb9 [18段] D ⟨00090010@010E000C0010@010A000C⟩ Sir? ¶ ⟨0009⟩ ... ¶ ⟨000C⟩ Sir...Garcia...? ¶ ⟨000C0080@000D0009⟩ Don't come near me right now, Neimi! ¶ ⟨000B0080@000D000B⟩ Oh! ¶ ⟨000B0080@000E000C⟩ I-I'm sorry! I was just...wondering what  you were doing. ¶ ⟨0009⟩ I'm preparing myself for the battle. Please don't come near me right now. ¶ ⟨000C⟩ Are you trying to get psyched? ¶ ⟨0009⟩ Yes. ¶ To prepare myself for battle, I visualize the enemy in front of me. ¶ Then, during battle, I can focus all my attention on them. ¶ If you want to survive this war, you must focus all your attention on the enemy. ¶ ⟨000C⟩ I-I see. Please excuse me now! ¶ ⟨0009⟩ Wait! ¶ ⟨000C⟩ Y-yes, sir? ¶ ⟨0009⟩ I apologize for yelling at you. ¶ ⟨00090011000C⟩ That must be how he became such a  brilliant warrior! ¶ I must go focus now...
#0cba [33段] D ⟨00090010@010A000C0010@010E000C⟩ Neimi! ¶ ⟨000C0080@000D000B⟩ That gauntlet... ¶ ⟨0009⟩ Y-yes? ¶ ⟨000B⟩ That gauntlet! The one embroidered with the gold falcon... ¶ ⟨0009⟩ Huh? Oh, this? My late grandfather gave it to me. ¶ It was too big for me, so I resized it to fit my hand. ¶ He was the one who taught me how to use  a bow... ¶ This is a keepsake he gave me. ¶ ⟨000B0080@000E000C⟩ Is your grandfather's name Zethla? ¶ ⟨0009⟩ How in the world...? Did you know him? ¶ ⟨000C⟩ Of course. He was THE master archer. He was known as Single-Arrow Zethla. ¶ He had amazing accuracy and could shoot any target, moving or still, with one shot. ¶ No second arrow for Zethla was what  people would say. ¶ Renais tried to recruit him many times... ¶ ⟨0009⟩ Now that I think about it, ¶ when Grandpa went hunting, he would take only one arrow with him. ¶ Me, I always took many arrows... ¶ ⟨000C⟩ So, it WAS true! ¶ ⟨0009⟩ He never did join the army, even though recruiters did come by often. ¶ He said that it wasn't in his nature... ¶ ⟨000C⟩ I know. In fact, I visited him once when  I was young. ¶ He was wearing the gauntlet that day, and it left an impression. ¶ ⟨0009⟩ I see... ¶ Renais is such a big country, I never  would have thought that you knew him. ¶ It's a small world. ¶ ⟨000C⟩ Indeed. ¶ I can't believe Single-Arrow Zethla's granddaughter is fighting in this war. ¶ I'm encouraged by this fact. I'm counting  on you, Neimi. ¶ ⟨0009⟩ What? YOU'RE counting on...ME? ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ Um...I'm...happy to hear that. I-I'll do my best not to let you down! ¶ ⟨000C⟩ Good. Then let's go. ¶ ⟨0009⟩ Yes, sir!
#0cbb [37段] D ⟨00090010@010E000C0010@010A0009⟩ Neimi, I'm sorry if I startled you yesterday. ¶ ⟨000C⟩ Huh? Oh, you mean when you were  preparing yourself for the battle? ¶ ⟨0002⟩ No... I was just surprised by  your...enthusiasm for this war. ¶ ⟨0009⟩ I used to be like this all the time. ¶ I was always preoccupied with battles, to  the point of neglecting my family. ¶ And now, here I am, back on the  battlefield. ¶ I'm sure my wife is somewhere sighing. ¶ ⟨000C⟩ Oh, no, Sir Garcia. I'm sure your wife understood how you felt. ¶ ⟨0009⟩ I think it's hard to understand when you are not a soldier. ¶ ⟨000C⟩ In times like this, you have to fight to  stay alive. ¶ ⟨0009⟩ You've lost family too, didn't you? ¶ ⟨000C⟩ Yes. ¶ ⟨0005⟩ But, I can't keep crying. ¶ I have to be strong and keep going. ¶ ⟨0009⟩ Neimi... ¶ ⟨000C⟩ You quit the army and lived in a  mountain village with Ross because ¶ Renais was not at war, didn't you? ¶ ⟨0009⟩ Yes. ¶ ⟨000C⟩ You don't seem to be the type of person  who enjoys fighting for its own sake. ¶ I think you know the emptiness and pain of war more than anyone else. ¶ I can see that just by looking at you! ¶ ⟨0005⟩ Em... ¶ I'm sorry if I'm being presumptuous. ¶ ⟨0009⟩ No, Neimi. Thank you. ¶ You are very perceptive. You'll make some lucky guy very happy someday. ¶ ⟨000C⟩ Oh... Um... This is kind of embarrassing. ¶ ⟨0009⟩ Don't be embarrassed! Oh, by the way, please take this. ¶ ⟨000C⟩ What is it? ¶ ⟨0005⟩ Oh, this haircomb is lovely! ¶ ⟨0009⟩ I bought this for my wife when I was still in the Renais army. ¶ But...I never had the chance to give it to her. ¶ ⟨000C⟩ Sir Garcia... ¶ ⟨0009⟩ I buried her with some of the things I'd brought back. ¶ I don't know why, but I couldn't bring myself to bury this, though. ¶ I don't need it. What would I do with it? You'd make better use of it. ¶ It will give you a reason to keep using that mirror of yours, too. ¶ ⟨000C⟩ Sir Garcia! This is too much! Thank you! I will take good care of it!
#0cbc [26段] D ⟨00090010@0110000C0010@0109000C⟩ Hey, you! ¶ ⟨0009⟩ I hope that maniac isn't talking to me. I'll pretend I can't hear him. La la la. ¶ ⟨000C⟩ You, over there! Mage woman! ¶ ⟨0009⟩ Are you talking to me? Firstly, my name isn't Mage Woman, nor is it You. ¶ Why don't you lower your voice and act a little more civilized? Who are you? ¶ ⟨000C⟩ I'm son of the warrior Garcia, Ross. ¶ ⟨0009⟩ So you're Son-of-warrior-garcia-ross. That's an unusual name. ¶ I'm Lute, genius mage extraordinaire.  You've probably heard of me. ¶ So, Sir Son-of-warrior-garcia-ross,  how may I be of service to you? ¶ ⟨000C0080@000E000C⟩ My name is ROSS! You're kind of weird. ¶ ⟨0005⟩ Hey, you can use magic, right? ¶ ⟨0009⟩ Yes, although to be more accurate, I don't just use magic. ¶ I am a master of all magic.  Please don't make that mistake again. ¶ ⟨000C⟩ Wow, that's really great. ¶ ⟨0009⟩ Well, maybe for you. For me, I'm just that good. It's normal. ¶ ⟨000C⟩ Isn't it hard to remember all those spells? ¶ ⟨0009⟩ Well, I think for the average person, it probably is a difficult task. ¶ But for me, it is as simple as using a hint of fragrance when baking a cake. ¶ ⟨000C⟩ I...have no idea what you mean. ¶ ⟨0005⟩ Wait a second! ¶ Does that mean even I could learn magic? ¶ ⟨0009⟩ No. ¶ ⟨000C0080@000E000C⟩ Hey! At least pretend to ponder the question for a little bit before you answer. ¶ ⟨0009⟩ OK. Bye. ¶ ⟨00090011000C⟩ Hey! ¶ ⟨000C0080@000E000C0080@000D000B⟩ Hey, wait a minute!
#0cbe [37段] D ⟨00090010@0109000C0010@01100009⟩ Yo, Lute. ¶ ⟨000C⟩ Hi, Son-of--I mean--Ross. ¶ ⟨0009⟩ Hey, you remembered my name finally! ¶ ⟨000C⟩ Because I'm good. ¶ ⟨0009⟩ Huh? ¶ ⟨000C⟩ Are you here to insult me today? ¶ ⟨0009⟩ Where'd you get that from?! You are as  strange as ever. ¶ ⟨000C⟩ Thank you very much. ¶ ⟨0009⟩ That wasn't a compliment! ¶ ⟨0005⟩ Have you always been like this? ¶ ⟨000C⟩ You mean, have I always been brilliant? Well, I've been me. So, yes. ¶ I've been surrounded by books for as long  as I can remember. ¶ ⟨0009⟩ You studied magic since you were a kid?!  Did you do anything for fun? ¶ ⟨000C⟩ Well, there's my monk-watching habit. ¶ ⟨0009⟩ Huh? Never mind. How about your mother and father? ¶ ⟨000C⟩ I don't have any memory of my parents. ¶ But according to my grandmother, they are traveling in distant lands. ¶ ⟨0009⟩ Oh... ¶ So you have a grandmother.  What is she like? ¶ ⟨000C⟩ She's like an elegant goldfish that's been sun-dried with a wildflower. ¶ ⟨0009⟩ I have no idea what you're talking about. ¶ ⟨000C⟩ OK then. So long. ¶ ⟨000C00110009⟩ Hey! ¶ ⟨000400090080@000C000A⟩ Hey, Lute! ¶ ⟨000C0010@0110000C⟩ Yes? ¶ ⟨000A⟩ You may be a great mage, but  you don't seem to be physically strong. ¶ So, from now on... Well... I'll be at your side to protect you. ¶ ⟨000C⟩ Well, that's very kind. ¶ But you know that the more likely scenario  is that I'll be protecting you. ¶ ⟨000A0080@000C000A⟩ That's not what you're supposed to say! You're just supposed to say Yes! ¶ ⟨000C⟩ OK. Yes. ¶ ⟨000A⟩ Man... ¶ I might not seem that tough now, ¶ but someday I will grow up to be a man as strong as my dad. You wait and see! ¶ ⟨000C⟩ OK. I'll look forward to it. ¶ But I won't get my hopes too high. Disappointment is a cruel mistress. ¶ ⟨000A⟩ You! Grrr! I'll show you!
#0cbf [41段] D ⟨000A0010@0109000E0010@01190007000E0080@000A00080080@000A0008⟩ Zowie! ¶ ⟨000A⟩ Ugh! ¶ ⟨0015000A0080@000D000B001100080011000E0010@0119000F0010@0109000F⟩ Hey! Ow! What the heck?! ¶ ⟨000E⟩ I'm so sorry! I'm just very clumsy. Are you all right? ¶ ⟨000E001100090010@0119000F⟩ Oooooow! ¶ ⟨000F0011000C0010@01090009⟩ E-excuse me. ¶ ⟨000C⟩ You! You're from Grado, aren't you! This was a sneak attack, wasn't it! ¶ Then prepare yourself for battle! ¶ ⟨0009⟩ Oh, no! Please listen to me! ¶ It's true that I am from Grado,  but I am now on your side! ¶ ⟨000C⟩ You must think I'm pretty gullible! You can't trick me like that! ¶ ⟨00090080@000B0009⟩ But I'm telling the truth! I am on your side!  I didn't attack you. ¶ I tripped and fell into you, but it was an accident! ¶ ⟨000C⟩ Right... ¶ ⟨0005⟩ Let's say for a second I buy this story. ¶ But how can you explain tripping when there's nothing around to trip on? ¶ ⟨0009⟩ There was a dent over there, and-- ¶ ⟨000C⟩ Huh? ¶ ⟨0005⟩ Oh, you mean that. ¶ I see. You tripped on that thing, huh? ¶ ⟨0009⟩ Y-yes! ¶ ⟨000C⟩ How could you have tripped on that? I can barely even see it! ¶ Hey, isn't that spear a little heavy for you? You're so small. Need a little help? ¶ ⟨0009⟩ Not really. It's much lighter than  other knights'. ¶ I'm working on building up more power, but I'm getting the hang of it. ¶ ⟨000C⟩ Hmmm... I noticed that your armor is very shiny. ¶ ⟨0009⟩ Um, yes. Thanks, I guess. I'm always polishing it. ¶ ⟨000C⟩ That's a sure sign of a new recruit! Watch out for hazing. ¶ You might as well be wearing a sign taped to your forehead that says I'm a rookie! ¶ ⟨0009⟩ Oh... Um... ¶ ⟨000C⟩ Don't worry. I've got your back. ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ But in exchange, you must cover ME when someone attacks me with a sword! ¶ ⟨0009⟩ Oh... OK. I'll do my best! ¶ ⟨0005⟩ Um... Say... ¶ ⟨000C⟩ What is it? ¶ ⟨0009⟩ Thank you... ¶ ⟨0005⟩ for believing me that I'm not your enemy. ¶ ⟨000C⟩ There's no point in fighting with someone on your own side. ¶ OK, let's go! ¶ ⟨0009⟩ Yes!
#0cc0 [43段] D ⟨00090010@0119000C0010@0109000C⟩ Hey! ¶ ⟨0009⟩ Oh, hi, um... ¶ ⟨000C⟩ I guess I haven't told you my name, huh. I'm Ross, the son of the warrior Garcia. ¶ ⟨0009⟩ I'm Amelia. Nice to meet you, Ross. ¶ ⟨000C⟩ Likewise. By the way, it looks like you're getting better at battle. ¶ ⟨0009⟩ Yes. It's mostly because you and others  are helping me out. ¶ I'm also getting the hang of my spear. ¶ ⟨000C⟩ I see. I was once a rookie too. Everyone has to start somewhere. ¶ We're young, and we start at the bottom of the chain, you know? ¶ But we'll get stronger, both of us. So let's work hard, all right? ¶ ⟨0009⟩ Yes! ¶ ⟨000C⟩ Good, good. Oh, by the way... ¶ ⟨0009⟩ Yes? ¶ ⟨000C⟩ I have something for you. Now, where did I put it? Hmm... ¶ Ah, here it is. ¶ ⟨0009⟩ Thanks... Um, what is it? ¶ ⟨000C⟩ Isn't it obvious? It's a necklace. ¶ ⟨0009⟩ I can see that, but... Why? ¶ ⟨000C⟩ I bought it. I mean, I bought it a long time go. ¶ There was a kid selling this on the street,  and he just wouldn't leave me alone. ¶ I didn't need it, but he seemed really  hungry, so... ¶ ⟨0009⟩ That's very kind of you, Ross. ¶ ⟨000C0080@000E000C⟩ Oh, it's not a big deal.  A-anyway, it's yours now. ¶ ⟨00090080@000B0009⟩ What?! I couldn't! ¶ ⟨000C⟩ No, it's yours. ¶ ⟨0009⟩ But... ¶ ⟨000C⟩ Don't you like it? ¶ ⟨0009⟩ It's not that. It's very pretty! It's just... ¶ ⟨000C⟩ Then keep it. ¶ ⟨0009⟩ Thank you. ¶ ⟨0009⟩ @0080@001E ¶ ⟨00090002⟩ It's so lovely. ¶ ⟨000C⟩ You should have just accepted in the first place. Why are you acting so reluctant? ¶ ⟨00090080@00170009⟩ Well, I've always lived very...modestly. ¶ ⟨000C⟩ Huh? What's that got to do with it? ¶ ⟨0009⟩ I could never afford something like this... So to me, everything is so very precious... ¶ And I couldn't take something that was  precious to you... ¶ ⟨000C⟩ I see. Please just take it and enjoy it. ¶ ⟨0009⟩ If you're sure... Thank you. ¶ ⟨000C⟩ Of course! ¶ Besides, I've always looked better in  earrings than necklaces. Just kidding! ¶ OK, let's go, Amelia. ¶ ⟨0009⟩ Ha ha ha! Sure.
#0cc1 [63段] D ⟨00090010@0119000C0010@01090009⟩ Hi, Ross. ¶ ⟨000C⟩ Hey, Amelia. I heard you're getting better. ¶ ⟨0009⟩ Yes, I'm getting there. ¶ ⟨000C⟩ Well, it's a hard road to get to where  we think we should be. ¶ ⟨0009⟩ Yup, that's true. ¶ ⟨000C⟩ As for me, my father was always the warrior in the family. ¶ I've always wanted to be just like him. ¶ I think I'm just finally starting to get  close to that goal. ¶ But anyways, how are your parents? ¶ ⟨0009⟩ Well... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ I don't talk about them much... ¶ ⟨000C⟩ Oh! Um... ¶ ⟨000C⟩ @0080@001E ¶ ⟨000C⟩ I'm sorry. I didn't mean to... ¶ ⟨0009⟩ No, no. It's fine. ¶ My father has been gone for as long as  I can remember... ¶ ⟨000C⟩ I see. ¶ ⟨0009⟩ I was living with my mother, but... ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ But she is...no longer with me. ¶ ⟨000C⟩ I see... Sounds like you've had a rough life... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ Well... ¶ ⟨000C⟩ I'm sorry I brought up something painful. ¶ ⟨0009⟩ Um... ¶ ⟨000C⟩ Um... ¶ ⟨0005000C⟩ @0080@001C ¶ ⟨000C0080@0017000C⟩ I've got it! I'll be your big brother! ¶ ⟨0009⟩ @0080@001C ¶ ⟨00090080@00170009⟩ What in the world are you talking about? ¶ ⟨000C⟩ Your brother! And you'll be my sister! Yeah! This is the best idea I've had in a while! ¶ It doesn't matter that we're not blood relatives. ¶ The army is like a family, so we are like siblings! ¶ So it's decided, then. You're my little sister  from now on. So you're not alone anymore. ¶ You can call me big brother, OK? ¶ ⟨0009⟩ Um... This is all kind of...sudden. I don't know if I'm ready to-- ¶ ⟨000C⟩ Never mind all that! We're brother and sister from now on. All right, Sis? ¶ ⟨0009⟩ How old are you anyway? ¶ ⟨000C⟩ Huh? What's that got to do with it? ¶ ⟨000C0080@000D000B⟩ You know...  Old enough to show you the ropes. ¶ ⟨00090080@000C000A⟩ Wait a minute... ¶ ⟨0005⟩ You're probably the same age as me! ¶ ⟨000B0080@000D000B⟩ What?! ¶ ⟨000A⟩ In fact, I'll bet I'm a little older... ¶ ⟨000B⟩ Grrrrrr! Be quiet! I said I'm the big brother. ¶ It doesn't matter the exact date we're born. I'm the big brother. ¶ Any way you look at it, I'm the older one! ¶ ⟨000A⟩ Ha ha! You're too funny! It's so cute when you get mad! Hee hee hee! ¶ ⟨000B⟩ Grrrrr. ¶ ⟨000A⟩ Thanks for the laugh. ¶ ⟨000B⟩ Hmph! When this war is over, I'll take you  to my village. ¶ ⟨000A⟩ What? ¶ ⟨000B⟩ Haven't you been listening to anything? We're brother and sister now, remember? ¶ ⟨000A⟩ Um, right. ¶ ⟨000B⟩ From now on, you and I are going to share  both joy and sorrow as a family. OK? ¶ ⟨000A⟩ If I didn't know better, I would think that you were proposing to me. Ha ha ha! ¶ ⟨000B⟩ What! ¶ ⟨0006000B0080@000D000B0080@000D000B⟩ That's not what I'm talking about at all! You twisted my words up! Just forget it! ¶ Anyways, let's go! ¶ ⟨000B0011000A⟩ Ha ha ha! ¶ ⟨000A⟩ @0080@001E ¶ ⟨000A⟩ Thanks...BIG BROTHER! Hee hee!
#0cc2 [44段] D ⟨00090010@0121000C0010@0109000C⟩ Here you are. I finally tracked you down. ¶ ⟨0009⟩ Hi. Um. Who are you? ¶ ⟨000C⟩ I'm Ross. You? ¶ ⟨0009⟩ I'm Ewan. ¶ ⟨000C⟩ Hey, Ewan. Nice to meet you. ¶ I've been looking for someone around my age. Let's hang out sometime, OK? ¶ ⟨0009⟩ Sure, but do we have to wait until sometime? How about now? ¶ ⟨000C⟩ What are you saying? We're in the middle of a battle! ¶ ⟨0009⟩ The others are fighting well, so the two of us won't make much difference. ¶ Besides, even though I just started using  magic the other day, I'm pretty good. ¶ If something does happen, we'll be OK. ¶ ⟨000C⟩ Well, I'm pretty confident in my  skills, too. ¶ But, you know--how to put this delicately-- it's the matter of morale. ¶ ⟨0009⟩ You certainly are dedicated. ¶ ⟨0005⟩ That's a surprise. ¶ ⟨000C⟩ Hey! ¶ ⟨0009⟩ Why don't you prove your dedication by answering this brainteaser? ¶ ⟨000C⟩ Like a riddle? Sounds fun! ¶ ⟨0009⟩ Yes. It'll be really fun to watch you struggling to come up with an answer. Ha! ¶ ⟨000C⟩ Hey! What's that supposed to mean? Well, whatever. Let's do it. ¶ ⟨0009⟩ OK, here it is. Ross, do you know what a balance is? ¶ ⟨000C⟩ Of course I do! Who doesn't? ¶ It's a type of scale with small plates on both sides to put weights. ¶ When both sides are the same weight, it balances. ¶ So that was the riddle? Easy! ¶ ⟨0009⟩ Ha ha ha! You're too funny! No, that was  just the setup for the brainteaser. ¶ Here's the real question. Assume there are 25 pebbles. ¶ ⟨000C⟩ Pebbles? ¶ ⟨0009⟩ Yes, they're really small. As small as peas. They are all the same color and shape. ¶ In this group, there's one pebble that's lighter than all the other pebbles. ¶ ⟨000C⟩ And I must tell you the way to  find that pebble? ¶ ⟨0009⟩ Of course not.  What kind of challenge is that? ¶ The question is, how many times do you need to use the balance to find that one rock? ¶ ⟨000C⟩ How many times? Uh... It's not...24, is it? ¶ ⟨0009⟩ What?! ¶ ⟨000600090080@000B00090080@000B0009⟩ Oh! Ha ha ha ha ha! That's the first time I've heard that one! ¶ I see. So you were thinking that you'd  measure the pebbles one by one! ¶ That's great, Ross! You're too funny! ¶ ⟨000C⟩ That's not a compliment, is it. You think I'm an idiot! ¶ ⟨0009⟩ That's not true. ¶ ⟨0005⟩ Actually, it is. Ha ha ha! ¶ And did I mention how perceptive you are, too? ¶ ⟨000C⟩ Oh, you! Just you wait! I'll figure it out! I just need some time to think about it. ¶ ⟨0009⟩ The anticipation is killing me.
