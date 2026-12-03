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

#0aa2 [12段] D ⟨00090010@013D000C0010@016B000C⟩ Commander Gheb! ¶ We captured a pegasus knight snooping about outside. ¶ ⟨000C0011000B0010@012C000D0010@016B000B0080@000D000B⟩ Let me go! Stop it! That hurts! ¶ ⟨0009⟩ Ooooh... ¶ You didn't tell me she was such a treat for the eyes. ¶ Heh heh... This is a prize worth catching. ¶ ⟨000B⟩ I-I came for Ephraim. ¶ If you do anything to me, he will not be merciful. ¶ ⟨0009⟩ Heh heh... I like her. Throw her in a cell. ¶ I'll spend the evening giving her a thorough interrogation. ¶ Heh heh heh... ¶ ⟨000B0080@000D000B⟩ You b-beast!
#0aa4 [7段] D ⟨000E0010@016D000B0010@016B000E⟩ Attack! We're under attack! ...Looks to be Frelian troops. ¶ Their commander is... Prince Ephraim of Renais! ¶ ⟨000B⟩ Renais? This whole thing stinks. ¶ My younger sister and her husband were living in Renais... ¶ ⟨0015000B⟩ What is the emperor thinking, starting this war? I think-- ¶ ⟨000F0010@013D000F⟩ ...Hey. ¶ ⟨000B⟩ Ah!
#0aa5 [12段] D ⟨00090010@016B000C0010@013D000C⟩ Yeah, I heard you. Talking about not fighting, are you? ¶ Losing your nerve? ¶ The punishment for treason is harsh. You'll burn at the stake. ¶ ⟨0009⟩ B-but-- ¶ It's not just me! Even General Duessel is opposed to this war! ¶ ⟨000C⟩ Duessel? You'd side with that washed-up coward? ¶ And who is your commanding officer? Is it Duessel? ¶ Come on, out with it! ¶ ⟨0009⟩ Y-you are, Sir Gheb. ¶ ⟨000C⟩ That's right. So that should make it clear whose orders you follow, eh? ¶ ⟨0002⟩ You got that, dolts? If you do, then shut up and get in formation. ¶ No one cares whether you minnows live or die anyway. Got it?
#0aa6 [17段] D ⟨00090010@0119000C0010@013D00090080@000B0009⟩ W-wait a moment! ¶ That's a horrible thing to say! ¶ ⟨000C⟩ And who are you supposed to be? ¶ Your name! Out with it! ¶ ⟨0009⟩ I-I'm Amelia... ¶ I was assigned to this fort today! ¶ I am a soldier of Grado. I am not a slave! ¶ ⟨000C0080@000D000B⟩ What's this now? You're a girl? ¶ You've got a lot of nerve talking like that to your commander, recruit. ¶ Looks like I'm going to have to teach you about the chain of command. ¶ ⟨00090080@000A0008⟩ Ah... ¶ ⟨000F0010@016B000F0080@000F000D⟩ Commander Gheb! Enemy troops approaching! ¶ ⟨000B⟩ Grrr! Stinking interruptions... ¶ Form up, you useless worms. Don't let those dogs near the throne. ¶ ⟨0002⟩ Grado cannot afford to lose a brilliant tactician of my stature! ¶ No one will blink if any of you worthless toads dies. But if I die-- ¶ You should be happy to fight, kill, and die in my service!
#0aa7 [5段] D ⟨000C0010@011900090010@016B000C⟩ I became a soldier to honor the emperor, General Duessel, and the people of Grado. ¶ But this...this is wrong! ¶ ⟨0009⟩ That's the lot of a soldier. We're pawns in the games of kings and emperors. ¶ We fight as ordered, and we die as ordered. That's it. ¶ C'mon, time to go.
#0aa8 [4段] D ⟨000C0010@012C000C⟩ Oh, what a fool I've been... ¶ I came all this way to help Ephraim, and I end up getting captured again. ¶ ⟨0002⟩ That General Gheb had the creepiest eyes...and that laugh! Oh! ¶ Hurry, Ephraim... Please. Hurry and rescue me.
#0aa9 [4段] D ⟨00090010@013D0009⟩ Y-you wench... You're that recruit, aren't you? ¶ Do you think you can betray me and get away with it? ¶ ⟨00090011000C0010@0119000C⟩ Your threats no longer hold any power over me. ¶ I-I am not your pawn!
#0aaa [2段] D ⟨00090010@013D0009⟩ Wh-what was that? ¶ You piece of trash, what do you think you're doing?
#0aab [1段] D ⟨00090010@013D0009⟩ Th-that's not poss--
#0aac [2段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim, the rest of the enemy troops have been routed. ¶ ⟨0009⟩ Bring me one of the prisoners. I have a question I need answered.
#0ab0 [39段] D ⟨000C0010@013F00090010@01400009⟩ Selena. ¶ Your orders. ¶ ⟨000C⟩ I am ready, Your Majesty. ¶ In your service, I am prepared to do-- ¶ ⟨0009⟩ Duessel has left for Bethroen. ¶ Take a battalion and follow him. ¶ ⟨000C⟩ Understood. When I arrive, I will place my troops at his disposal. ¶ ⟨0009⟩ No... You will not. ¶ You will strike Duessel down. ¶ ⟨000C⟩ Wha... ¶ ⟨0009⟩ Duessel is a traitor. ¶ He has abandoned his country and sided with Renais. ¶ The punishment for treason is death. ¶ ⟨000C⟩ B-but... ¶ General Duessel a traitor? That's just not possible! ¶ There must be a mistake... ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ No... I did not mean that you are mistaken, Your Majesty. ¶ But...but... ¶ ⟨0009⟩ Selena. You have your orders. ¶ You will execute Duessel. ¶ ⟨000C⟩ @0080@001D ¶ ⟨0006000C⟩ @0080@001C ¶ ⟨000C⟩ ...... ¶ ...Your Majesty. ¶ Will you allow me to ask you a question? ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ When Your Majesty saw fit to make me a general, ¶ you shared with me some words of wisdom. I remember the moment quite clearly. ¶ You told me the role of an imperial general is that of the shield, not the blade. ¶ We are here to protect our citizens, you said--not to threaten our neighbors. ¶ I have never forgotten your words, Your Majesty. ¶ I have held them to my breast. They govern my every action as general. ¶ Your Majesty, that sentiment is still alive, and-- ¶ ⟨0009⟩ Go. ¶ ⟨00090011000C⟩ ...... ¶ I humbly acknowledge your orders. Your Majesty... ¶ ⟨0002⟩ I am the empire's servant. I am Your Majesty's vassal. ¶ I am General Selena, the Fluorspar of the Grado Empire.
#0ab1 [29段] D ⟨000C0010@011900090010@01060009⟩ You...you're a girl?! ¶ ⟨000C⟩ Ah! Don't make fun of me! I'm a soldier of Grado! ¶ Prepare yourself, Frelian dog! ¶ ⟨0009⟩ W-wait a minute! ¶ ⟨0015000C0080@000D00090080@000A0080@0004000B0011000600080080@000C0006000C0010@0119000C⟩ Oof... ¶ ⟨000A⟩ Are, are you all right? ¶ It's not surprising you fell over from that stance. ¶ Can you get up? ¶ ⟨000C⟩ Sh-shut up! ¶ ⟨000A⟩ Did you hurt your knee? ¶ I know how it feels. I did it often enough as a recruit myself. ¶ To be honest, I still do it more than I should. ¶ ⟨000C⟩ ...... ¶ ⟨000A⟩ I'm Franz. I'm a Knight of Renais. What's your name? ¶ ⟨000C⟩ I'm Amelia. ¶ ⟨000A⟩ Amelia, do you think I could ask you to surrender? ¶ This may be odd, but I really have no desire to fight you. ¶ ⟨000C⟩ ...... ¶ ⟨000A⟩ I get the feeling you don't want to fight either. Am I right? ¶ ⟨000C⟩ I... ¶ B-but... ¶ I've heard Prince Ephraim takes female prisoners and uses them as palace slaves. ¶ If I surrender, will I be forced to work in the palace, too? ¶ ⟨000A⟩ N-no, don't be silly! ¶ Prince Ephraim would never do such a thing... ¶ ⟨0004⟩ I think... ¶ ⟨000C⟩ You think? ¶ ⟨000A⟩ No, he wouldn't! Of course not. You have my word of honor. ¶ ⟨000C⟩ ...Well, you seem sincere. I'll trust you, Franz.
#0ab2 [19段] D ⟨00090010@0114000C0010@01190009⟩ You're a Grado soldier? But you're just a child. ¶ ⟨000C⟩ I am not a child! ¶ I'm a soldier of Grado, and I will defeat every soldier of Frelia I meet! ¶ ⟨0009⟩ Is that so? ¶ Guess I'm ready then. ¶ ⟨000C⟩ Um... ¶ ⟨0009⟩ ...Is that the stance you're going to use? You'll drop your lance that way. ¶ I'm Prince Ephraim of Renais. Why don't you surrender and come with me? ¶ ⟨000C⟩ Wha-what are you going to do to me?! ¶ ⟨0009⟩ Calm down. ¶ As long as you don't try to stab me, I won't do a thing to harm you. ¶ ⟨000C⟩ You lie! You're a liar! Everyone knows about Prince Ephraim of Renais. ¶ He's a beast who attacks any woman he sees... ¶ ⟨0009⟩ ......Right, this has gone far enough. ¶ I am not going to hurt you. If you're scared, throw down your weapon and run away. ¶ But...if you're willing to listen, I'd like to ask for your help. ¶ You must realize this whole war is madness, right? Something is wrong in Grado. ¶ ⟨00090011000C⟩ ...... ¶ I-I'm...
#0ab3 [16段] D ⟨00090010@0114000C0010@012C0009⟩ Tana?! ¶ What are you doing here? ¶ ⟨000C⟩ I came here in hopes of helping you in some way. ¶ But while I was looking for you, I got captured by Grado troops. ¶ ⟨0009⟩ Is that so? Well, I'm glad to see you're unharmed. ¶ Tana, you should head back to Castle Frelia immediately. ¶ King Hayden must be worried about you. ¶ ⟨000C⟩ No! Ephraim, I came all this way so I could help you! ¶ ⟨0009⟩ And yet, here I am, helping you. ¶ ⟨000C⟩ Ah, well... Yes, that may be true, but-- ¶ But I've been so worried about you, Ephraim! ¶ ⟨0009⟩ I see. Oh, please don't look at me with those teary eyes. ¶ If you're really determined to help, then you're welcome to come with us. ¶ But you must promise me not to try anything reckless. ¶ ⟨000C⟩ Ephraim... Thank you. ¶ I knew that you would understand how I feel.
#0ab5 [15段] D ⟨00090010@01140009⟩ ...What?! ¶ ⟨0002⟩ Was that an earthquake? ¶ I think it's passed. ¶ ⟨000B0010@0104000B⟩ Prince Ephraim. ¶ ⟨0009⟩ I'm fine. There's nothing to worry about. ¶ I was surprised, that's all. You're not shaken in the slightest, are you? ¶ ⟨000B⟩ Actually, it surprised me as well. ¶ I'd heard that tremors such as those were commonplace in Grado. ¶ Apparently, they are usually weak and cause little, if any, damage. ¶ ⟨0009⟩ Now that you mention it, I remember a while back, when I was first in Grado. ¶ Eirika and I were startled by a tremor just like that one. ¶ Lyon said he had grown used to them, and he just laughed. ¶ ⟨000B⟩ ...... ¶ ⟨0009⟩ We don't have any time to tend to injuries just now. ¶ We must press forward. We must see to the capital.
