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

#0ac8 [22段] D ⟨00090010@0125000C0010@01130009⟩ Is that you, Cormag? ¶ ⟨000C⟩ Sir Duessel... ¶ You have abandoned your country and your lord. I must take your life. ¶ ⟨0009⟩ I know. I'm ready now. ¶ I have no duty anymore. But you, Cormag. You're a soldier of the empire. ¶ Follow your orders and fulfill your mission. I'm ready. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Cormag! ¶ ⟨000C⟩ To be honest, I'm confused. ¶ Must you truly die? Is your crime really deserving of death? ¶ I know my brother could have settled this, but... ¶ I've come here to stop you, and yet I find that I cannot. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ You see, I couldn't believe you would ever truly turn traitor. ¶ And now I stand here, looking at you, Duessel of the Imperial Three. ¶ And you do not have the eyes of a traitor. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ No. I cannot turn my lance on you, the empire's faithful son. ¶ General Duessel... ¶ Until this matter is sorted, you travel under my protection. ¶ ⟨0009⟩ Cormag... ¶ Forgive me...
#0ac9 [35段] D ⟨00090010@012C000C0010@01130009⟩ Wait. ¶ Please stop fighting. ¶ I'm sure we can reach an agreement if we just talk. ¶ ⟨000C⟩ You are...? ¶ ⟨0009⟩ My name is Tana. You're from Grado, aren't you? ¶ Why are you fighting against General Duessel? ¶ ⟨000C⟩ That's none of your-- ¶ ⟨0009⟩ Do you hate him? ¶ ⟨000C⟩ ...Do I hate him? This isn't some petty schoolyard squabble, girl. ¶ I'm a soldier of the empire, and I have my orders. ¶ I've been sent to punish a traitor, and that's what I aim to do. ¶ ⟨0009⟩ Are you telling me that General Duessel's a traitor? ¶ Don't you know him? Do you think that's really true? ¶ ⟨000C⟩ What I think isn't at question. Faith does not dictate my actions. ¶ I have my orders. ¶ ⟨0009⟩ Ephraim trusts your General Duessel. He's given him the benefit of the doubt. ¶ Have you chosen not to believe the reasons for his actions? ¶ ⟨000C⟩ Get out of my way! ¶ I'll waste no more time with this duel of words! ¶ ⟨0009⟩ Wait! Please... ¶ Protect General Duessel. ¶ It would be tragic if he died before his motives became clear. ¶ ⟨000C⟩ ...Move, please. ¶ If you won't get out of the way, I'll have to move you by force. ¶ ⟨0009⟩ Very well. If you must. ¶ But in exchange, I'm asking you to believe General Duessel. ¶ ⟨000C⟩ ...... ¶ ...You're an odd bird. ¶ To think I'd lose a fight not to a man's sword but to a woman's words... ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ You win. I will protect General Duessel. ¶ But I plan on sorting this whole mess out with the general himself. ¶ ⟨0009⟩ Do you mean that? ¶ ⟨000C⟩ I don't know if this is the right thing to do or not. ¶ But I think this is what my brother would have done.
#0aca [9段] D ⟨00090010@0159000C0010@FFFF0009⟩ This area of the ocean is often blanketed in a thick fog. ¶ I toiled under it myself for many hard years when I was still sailing. ¶ We always made sure we had torches and the like ready... ¶ ⟨0002⟩ Oh, yes... And there's this. ¶ This torch staff shines just as bright as any normal torch. ¶ Of course, if nobody you know can use it, it's just so much extra baggage. ¶ Will you take it? ¶ Oh, go ahead. ¶ I'm planning on resting my old bones here for good. My sailing days are done.
#0acb [9段] D ⟨00090010@011E0009⟩ ...No good. ¶ ⟨000C0010@FFFF000C⟩ What? ¶ ⟨0009⟩ ...... ¶ This. ¶ ⟨000C⟩ Huh? ¶ ⟨0009⟩ I found it. ¶ I can't use it yet. ¶ Good-bye. ¶ ⟨00090011000C⟩ Uh...
#0acc [4段] D ⟨00090010@015A000C0010@FFFF0009⟩ A strange man passed through here sometime back. ¶ He said something about looking for a girl with indigo hair... ¶ I asked if she was his girl, but he said she wasn't. ¶ I hope he's found her by now.
#0acd [4段] D ⟨00090010@0163000C0010@FFFF0009⟩ Do you know what I'm going to be when I get older? ¶ I'm going to be a splendid knight, just like General Selena. ¶ They call General Selena the Fluorspar, you know? ¶ She's really beautiful and really, really strong.
#0ace [33段] D ⟨000A0010@014000080010@0146000C0010@013F001C000C⟩ Your Majesty... I have returned. ¶ ⟨000A⟩ Selena... ¶ You coward. Why did you not execute Duessel? ¶ ⟨000C⟩ Forgive me... It was that Valter... ¶ ⟨000A⟩ Selena. Duessel has betrayed us. He has bent his knee to Ephraim. ¶ Are you a traitor, too? ¶ ⟨000C⟩ Never! ¶ I am Your Majesty's vassal. I am yours, body and soul. ¶ Your Majesty, please, another chance, I beg you! ¶ Any order you see fit to issue, I will complete! ¶ ⟨000A⟩ ...... ¶ ⟨0008⟩ ...... ¶ Selena. I have something for you. ¶ If I may, Father? ¶ ⟨000A⟩ Yes. ¶ ⟨000C⟩ What is it, Prince Lyon? ¶ ⟨0008⟩ I want you to go to Za'albul Marsh and retrieve something for me. ¶ It is a dragonstone, a very special kind of rock. ¶ ⟨000C⟩ A dragonstone? ¶ ⟨0008⟩ That's right. It's very rare. There are only two in the entire world. ¶ I've heard rumors of a collector there who has one for sale. ¶ It looks like nothing but a common gemstone. I need it for my research. ¶ If I have that stone...my... ¶ Urg...gaa... ¶ ⟨000C⟩ My prince, are you all right? ¶ ⟨0008⟩ I'm fine. Don't worry about me. ¶ Now, please, find me the dragonstone. Will you approve my request, Father? ¶ ⟨000A⟩ Yes. Do as my son asks. ¶ ⟨000C⟩ Yes, understood. ¶ Your Majesty, I...would like to renew my oath of service to you here today. ¶ I pledge that I shall never again falter in my duty to you or to Grado. ¶ I beg your leave, my lord. ¶ ⟨000C00110008⟩ ......
#0acf [16段] D ⟨000C0010@012600090010@0114000C⟩ ...... ¶ ⟨0009⟩ Is this the first time you've seen the ocean, Myrrh? ¶ ⟨000C0080@000E000C⟩ Yes. ¶ It's so blue, so vast. ¶ ⟨0009⟩ It is at that. ¶ You know, this is my first passage on a ship. ¶ I've never appreciated just how enormous the sea is. ¶ ⟨000C⟩ Really? ¶ I'd never have guessed you hadn't sailed before. You seem so calm. ¶ ⟨0009⟩ If I'm to lead us, I can't allow any weakness to show through. ¶ I must appear competent and capable at all times, you understand? ¶ ⟨000C0080@000D000B⟩ Ephraim... ¶ Um... ¶ ⟨000F0010@0104000F⟩ Prince Ephraim. ¶ ⟨0009⟩ Excuse me, Myrrh. We'll have to continue this later. ¶ ⟨000B⟩ Ah, all right.
#0ad0 [6段] D ⟨00090010@0114000C0010@01040009⟩ What is it, Seth? ¶ ⟨000C⟩ There's a ship following us, just on the edge of the fog. ¶ Should I ready the company for battle? ¶ ⟨0009⟩ Is it a Grado vessel? ¶ ⟨000C⟩ It's hard to say. The fog makes it difficult to see clearly. ¶ However, her crew seems not to be...human.
#0ad1 [5段] D ⟨000C0010@0148000C⟩ Heh heh heh... ¶ Rise and rage, my precious children of darkness. ¶ Ruin the wood and ride the sea! Drown your foes, and devour their flesh! ¶ Come celebrate the glorious rebirth of your lord and master, the Demon King! ¶ Heh, heh, heh.
#0ad2 [3段] D ⟨00090010@01140009⟩ There! ¶ ⟨0005⟩ The enemy is closing. ¶ ⟨0002⟩ Prepare for battle!
#0ad3 [3段] D ⟨00090010@01140009⟩ They've pulled alongside us... Those creatures are trying to board! ¶ That's fine--it'll bring 'em within reach of my lance. ¶ Push them back! Board their ship and seize the blasted thing!
#0ad4 [3段] D ⟨00090010@01140009⟩ What? ¶ ⟨0005⟩ Another ship?! ¶ Stay calm, everyone! We take the fight to them!
#0ad5 [11段] D ⟨000B0010@0122000D0010@0123001C000B⟩ Friends of justice! Allies of righteousness and order! ¶ Know that I, L'Arachel, have arrived! ¶ Now, I shall purge the seas of this vile vessel of villainy! ¶ ⟨000D⟩ Gwah ha ha! Nice alliteration, Princess L'Arachel! ¶ ⟨000B⟩ ...... ¶ ⟨0002⟩ Hm? I didn't hear Rennac's voice. How very odd. ¶ Dozla, where has Rennac run off to this time? ¶ ⟨000D⟩ Hmmm... He was with us at mealtime before we boarded, but... ¶ ⟨000B⟩ That man can be such a distraction. ...Oh well, never mind! ¶ Let's get started destroying these agents of chaos! ¶ ⟨000D0080@000F000D⟩ Gwah ha ha! Leave it to me!
#0ad6 [14段] D ⟨00090010@0114000C0010@0104000C⟩ We've destroyed the remaining monsters. The ship appears to be empty. ¶ ⟨000C0011000C0010@0122000C⟩ And once again, the forces of righteousness prevail! ¶ ⟨0009⟩ Thank you. We owe our victory to you. ¶ ⟨000C⟩ Don't mention it. ¶ My name is L'Arachel. ¶ I'm on a never-ending quest to defeat evil in the name of virtue and order. ¶ ⟨0015000C⟩ Wait... Your face has a certain familiarity. ¶ I recently met a young woman who greatly resembles you. ¶ ⟨0009⟩ Do you mean, Eirika? She's my sister. ¶ ⟨000C⟩ Eirika? ¶ Isn't that the name of the princess of Renais? ¶ And you have a very regal air about you yourself, don't you? ¶ ⟨0009⟩ My name is Ephraim, Prince of Renais. We're fighting to end Grado's invasion. ¶ To be honest...
