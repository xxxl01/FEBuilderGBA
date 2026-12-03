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

#0ae7 [17段] D ⟨000E0010@0121000C0010@011E000E0080@000A00080080@000A0008⟩ There you are, Marisa. ¶ ⟨000C⟩ Ewan? ¶ What are you doing here? ¶ ⟨00080080@000B0009⟩ Marisa, the mercenary guild sent you here, didn't they? ¶ They assigned you to fight under Commander Gerik, right? ¶ ⟨000C⟩ That's right. ¶ But the chief's not here. ¶ ⟨0009⟩ I know. It was all a mistake. ¶ Your commander's over there, working on another job. ¶ He wants you to join him. ¶ ⟨000C⟩ Really? ¶ He said that? ¶ ⟨00090080@000B0009⟩ Yep. ¶ ⟨000C⟩ I'm on my way. ¶ ⟨0009⟩ Hey, wait! Wait! Take me with you. ¶ This group's headed east, too. Let's stick with them for now. ¶ ⟨000C⟩ Very well.
#0ae8 [5段] D ⟨00090010@0121000C0010@FFFF00090080@000B0009⟩ Er, hello. My name's Ewan. I'm training to be a sage. ¶ I need to find a woman by the name of Marisa. I don't know where she's gone. ¶ If you'll help me find her, I'll gladly travel with you. ¶ I'm a useful guy to know. In a pinch, I can use the magic I've learned so far. ¶ So what do you say? Do we have a deal?
#0ae9 [4段] D ⟨00090010@015C000C0010@FFFF0009⟩ Ah... I wonder if that dancer will ever come this way again. ¶ I don't know why, but her dances really pepped me up. ¶ Even after a hard day's work, I felt as fresh as if I'd just woken up! ¶ It sure would be nice if she would dance for me again someday.
#0aea [39段] D ⟨00090010@013F000F0010@01260009⟩ So this is a dragonstone... ¶ The description was accurate. It looks like an ordinary gemstone. ¶ ⟨0002⟩ If only His Majesty hadn't ordered me to bring this to the capital immediately... ¶ I've heard reports that Prince Ephraim and a Frelian army have landed nearby. ¶ If I didn't have those blasted restrictive orders, I could-- ¶ ⟨000F⟩ ...Return it... ¶ ⟨0009⟩ What? ¶ ⟨000F0080@000E000C⟩ The stone... Please. Return it to me. ¶ ⟨0009⟩ You... You're-- ¶ ⟨0080@0004000C⟩ Return the stone to me... Please...I'll do anything. ¶ ⟨0009⟩ Why do you want the stone? ¶ Who are you? You're not from Grado, that's for sure. ¶ ⟨000C⟩ Without the stone, I... ¶ Please, give it back to me. ¶ ⟨0009⟩ Answer my questions! ¶ ⟨000C⟩ My name is Myrrh. I come from Darkling Woods. ¶ I was betrayed, and my stone was taken from me. ¶ I was imprisoned, caged, to be transported somewhere. ¶ Prince Ephraim came to my rescue. ¶ I've been traveling in his care ever since. ¶ ⟨0009⟩ You're with Ephraim? ¶ I can't let you leave. Maybe I should take you back to the capital with me. ¶ ⟨000C⟩ Wait... ¶ You're from Grado? ¶ Tell me, has anyone around you-- ¶ Have you noticed any changes in the people around you recently? ¶ ⟨0009⟩ Changes? ¶ What do you mean by that? ¶ ⟨000C⟩ Anyone near you... ¶ Has anyone been transformed, either in spirit or demeanor? ¶ Does anyone act in such a way as to appear a different person altogether? ¶ ⟨0009⟩ ...... ¶ How could you know... ¶ ⟨000C⟩ The darkness is to blame. ¶ I've come here to stop it. ¶ ⟨0009⟩ ...You will tell me more. ¶ If I find you are lying, I will punish you. Do you understand? ¶ ⟨000C⟩ Yes. Are you ready? ¶ I will tell you everything I know.
#0aeb [57段] D ⟨00090010@013F000C0010@01260009⟩ ...... ¶ ⟨0002⟩ ...I see. ¶ Myrrh, I think I understand everything you've told me. ¶ ⟨000C⟩ Good. ¶ ⟨0009⟩ But I cannot believe it. ¶ How can I allow myself to believe it? If it's true, then... ¶ then His Majesty is already-- ¶ ⟨000C0080@000D000B⟩ Dame Selena... ¶ What's that? ¶ ⟨0080@00040009⟩ It is a fluorspar... ¶ His Majesty presented it to me when I was promoted to general. ¶ This gemstone is proof of my commission. It's one of Grado's treasures... ¶ I received it years ago, but I remember that day like it was yesterday. ¶ His Majesty smiled so kindly. His voice was filled with dignity and affection... ¶ ⟨000B⟩ Dame Selena, you love your emperor, don't you? ¶ ⟨0009⟩ What are you-- ¶ ⟨000B⟩ I can see it. ¶ Dame Selena, I can see how much you treasure... ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ ...... ¶ His Majesty is most compassionate. ¶ ⟨0002⟩ You see, I'm a commoner. I was raised in a desolate, impoverished village. ¶ My family couldn't afford our taxes. No one could. We were desperate. ¶ Some of us considered...horrible things to make enough money to survive winter. ¶ Then, supplies began to arrive. We were told they came from the emperor himself. ¶ He sent them to us, a poor frontier town who couldn't even afford to pay taxes. ¶ ⟨000B⟩ ...... ¶ ⟨0009⟩ Neighboring kingdoms must have thought the emperor mad, I can only guess. ¶ But His Majesty did not care about his standing among kings. ¶ He cared for his people. He saved us. ¶ ⟨000B⟩ ...... ¶ ⟨0009⟩ That spring, I went to the capital and became a soldier, then a knight. ¶ I wanted to dedicate my life to the emperor who had saved it. ¶ I felt I understood his dream. I felt I shared his vision... ¶ ⟨000B⟩ Dame Selena... ¶ ⟨0009⟩ Myrrh, this wave of dark energy you spoke of... ¶ Can its evil really change a person that completely? ¶ ⟨000B⟩ Yes... ¶ All trace of this person would be consumed...destroyed. ¶ ⟨0009⟩ How can the process be reversed? ¶ ⟨000B⟩ ...I'm sorry. ¶ That is...impossible. ¶ ⟨0009⟩ @0080@001D ¶ ⟨00050009⟩ @0080@001C ¶ ⟨0009⟩ ...I see. ¶ ⟨000D0010@016B0080@0004000D⟩ Dame Selena. Enemy troops are heading this way! ¶ We await your orders. ¶ ⟨0009⟩ Understood. Tell the men we meet them head on. ¶ ⟨0015000D00110009⟩ Myrrh. I release you. ¶ Return to Prince Ephraim's side. ¶ ⟨000B⟩ Dame Selena... ¶ ⟨0009⟩ I apologize, but I cannot return your dragonstone to you. ¶ I vowed never again to fail in my duty to His Majesty. ¶ If you want the dragonstone back, tell Ephraim he must defeat me. ¶ ⟨000B⟩ But that's-- ¶ ⟨0009⟩ Go now! This place will soon run red!
#0aec [2段] D ⟨000C0010@013F000C⟩ All troops to arms! ¶ For the glory of Grado!
#0aed [7段] D ⟨00090010@0114000D0010@0122000B0010@0104000B⟩ Prince Ephraim, the Grado troops are lining up to the fore. ¶ Their commander is a Grado general... ¶ ⟨0005⟩ It's Selena Fluorspar. ¶ ⟨000D⟩ Selena... ¶ ⟨0005⟩ I've heard she wields the power of the thunderstorm... ¶ that she uses its might to attack from afar without mercy. ¶ ⟨000B⟩ Prince Ephraim, I urge you to exercise caution when faced with such magic.
#0aee [22段] D ⟨000B0010@011B000D0010@011C000E0010@0126001C000B⟩ Prince Innes said they would be around here somewhere. ¶ Now where in the blazes is this Ephraim? ¶ ⟨000D⟩ From this distance, I can't tell which army is Frelia and which Grado. ¶ We'll have to move in closer if we're to sort this all out. ¶ ⟨000E0080@000B0009⟩ Ah... ¶ ⟨000B⟩ Hm? ¶ ⟨000D⟩ Oh, what an adorable girl. ¶ It's all right. Come here... ¶ ⟨000B⟩ You're a bit young to be on your own. Did you get lost then? ¶ ⟨00090080@000A0008⟩ ...... ¶ ⟨000D⟩ There's no reason to be afraid. ¶ This fellow's a bit scary to look at, but he's not so bad. ¶ ⟨000B⟩ Come now... Hmph. But she is right, you know. ¶ If you keep looking so scared, you're likely to hurt my feelings. ¶ ⟨000D⟩ Please, little one, tell us your name. ¶ ⟨0008⟩ I am Myrrh. ¶ I wish to return to Ephraim's side. ¶ ⟨000B⟩ Ephraim? ¶ We're supposed to be guarding someone by that name... ¶ Can you help us find him? ¶ ⟨0008⟩ Yes... He's over there. ¶ ⟨00080011000B⟩ Hey! Hold on!
#0aef [14段] D ⟨00090010@0114000F0010@0126000F0080@000E000C⟩ Ephraim. ¶ ⟨0009⟩ Myrrh! You're safe. Thank goodness. ¶ ⟨000C⟩ Ephraim... I'm sorry. ¶ I... I... ¶ ⟨0009⟩ Myrrh... ¶ ⟨000C⟩ It's because I forced you to bring me with you... ¶ I didn't want to be a burden to you any longer. ¶ But all I've done is made you worry... ¶ I'm...sorry... ¶ ⟨0009⟩ It's fine, Myrrh. ¶ I'm the one who should be sorry. I failed in my promise to watch over you. ¶ The battle's about to begin. I want you to move to the rear. ¶ ⟨000C⟩ Ephraim... Those aren't bad people. I spoke to one, and she listened-- ¶ ⟨0009⟩ All right. I'll do my best to persuade them to join us.
#0af0 [2段] D ⟨00090010@013F0009⟩ Fluorspar... His Majesty gave me this name. ¶ Therefore, I...
#0af1 [2段] D ⟨00090010@013F0009⟩ I am so...very tired... ¶ Now I, too...will...
#0af2 [31段] D ⟨00090010@0114000C0010@0126000C⟩ Dame Selena... ¶ ⟨0009⟩ ...... ¶ ⟨0002⟩ General Selena possessed a curious stone. ¶ Myrrh, is this the dragonstone you lost? ¶ ⟨000C⟩ Yes, it is. ¶ But I'm saddened by its return. ¶ My dragonstone is here and yet... ¶ My heart is heavy with remorse... ¶ ⟨0009⟩ Myrrh... ¶ ⟨000C⟩ Ephraim, can you tell me why this had to happen? ¶ Dame Selena was a good person. ¶ She was filled with joy when she spoke of the emperor. ¶ Why did Dame Selena have to die? ¶ Why did we have to take up arms against her? ¶ ⟨0009⟩ I'm sorry... ¶ If I could have convinced her to lay down her arms, I would have. ¶ It was simply not possible. I had no choice. She had to die. ¶ I know you don't approve, but you must know I have my reasons. ¶ ⟨000C⟩ My apologies... ¶ Ephraim, I... I am not seeking to blame you. ¶ It's just that...I grieve for her. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ I ventured out of the forest, chasing after that dark energy. ¶ I thought perhaps that I could negate its evil force. ¶ Is your cause so different from Selena's? ¶ How many good people must die alongside the wicked? ¶ ⟨0009⟩ Myrrh... ¶ ⟨000C⟩ What can we do to end this without any more good people dying? ¶ ⟨0009⟩ I don't have any answer for you. ¶ But I will continue on toward the capital, and perhaps I will find one there. ¶ I will learn the truth behind this madness.
#0af4 [14段] D ⟨00090010@0125000C0010@013F0009⟩ Well met, Selena. ¶ ⟨000C⟩ General Duessel... ¶ I must offer you my apologies. ¶ I called you a traitor, but I was mistaken. ¶ Your loyalty never wavered, not for an instant. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ And yet you must know that I have no intention of withdrawing. ¶ So let us not waste words. Let us settle this with steel, my friend. ¶ ⟨0009⟩ That's how it is to be, then? One of us dies by the other's hands? ¶ ⟨000C⟩ Yes. It's the path I've chosen. ¶ I have no regrets. ¶ ⟨0009⟩ I see... ¶ Well. I, too, must follow the path that I have chosen. ¶ ⟨000C⟩ Very well.
#0af5 [11段] D ⟨000A0010@0114000C0010@011B000C⟩ Are you Ephraim? ¶ ⟨000A⟩ Yes, I am, but... ¶ ⟨000C⟩ I'm Gerik, mercenary commander. ¶ ⟨0002⟩ Prince Innes bought our swords and sent us here to join you. ¶ Any problem with that? ¶ ⟨000A⟩ Innes sent you? ¶ ⟨000C⟩ Yeah, and the prince had a message for you as well. ¶ He said, I've no need of assistance, Ephraim, but I'm sure you do. ¶ That's all. I figured you would know what he was talking about. ¶ ⟨000A⟩ Well, that's definitely from Innes. ¶ Regardless, your aid is welcome. Please join us in our fight.
#0af6 [14段] D ⟨000C0010@011B00090010@011E0009⟩ Chief. ¶ ⟨000C⟩ Oh, Marisa! So Ewan found you after all, eh? ¶ Sorry for the trouble. Appears the guild made an error. ¶ Blast it all. I should have  double-checked everything myself. ¶ ⟨0009⟩ No worries. ¶ I'm with you now. ¶ ⟨000C⟩ Have you taken any wounds? ¶ They sent you all the way to Taizel, after all. What ill luck that was... ¶ ⟨0009⟩ I'm fine. ¶ I'll fight at your side. ¶ ⟨000C⟩ Ah, that's comforting. We've been hired to guard a Prince Ephraim. ¶ Before we do, though, we'd better take care of these enemy troops, huh? ¶ Let's move, Marisa. ¶ ⟨0009⟩ Understood.
