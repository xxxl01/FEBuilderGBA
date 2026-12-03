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

#0a25 [11段] D ⟨000C0010@0102000E0010@0169000E0080@000B0009⟩ Princess Eirika! ¶ I bring dire tidings! ¶ ⟨000C⟩ I know you... You were a messenger riding with Prince Innes. ¶ ⟨0009⟩ Yes, and I have news of him. Prince Innes is in danger! ¶ Carcino's merchant army struck and cut through half our men. ¶ The prince is trapped in a siege. He has no means of escape, and-- ¶ ⟨000C⟩ No more! ¶ I understand. Return to Frelia and deliver your message! ¶ ⟨0009⟩ What of Prince Innes? ¶ ⟨000C⟩ Leave him to us. The prince's troubles should burden you no more. ¶ We will see him to safety.
#0a26 [10段] D ⟨000E0010@0124000D0010@0104000B0010@0102000E0080@000A0008⟩ ...Hey, you. ¶ Have Lady L'Arachel and her man, Sir Stubble-chin, gone yet? ¶ ⟨000B⟩ Aren't you-- ¶ Yes, they no longer appear to be in the city. ¶ ⟨0008⟩ Whew... I'm finally free! No more getting bossed around by that witless ninny! ¶ Thanks. I owe you one. Take this. ¶ Now that I'm free again. I think I'm just gonna wander about for a while. ¶ ⟨00080011000B⟩ ...What a strange relationship they have. ¶ ⟨000D⟩ Lady Eirika, I think we ought to be leaving soon. ¶ ⟨001C000B⟩ Yes. We must hurry to Prince Innes's side!
#0a27 [27段] D ⟨00090010@0106000C0010@01190009⟩ Oh, who are you? ¶ ⟨000C⟩ What? What? ¶ ⟨0009⟩ Are you one of the locals? This is a dangerous spot. You should hide. ¶ Here, come with me. ¶ ⟨000C⟩ But... But I'm... ¶ ⟨0009⟩ I'm Franz, a Knight of Renais. ¶ What's your name? What are you doing here? ¶ ⟨000C⟩ I-I'm Amelia. ¶ I'm... Actually, I'm a Grado soldier. I'm supposed to be fighting you. ¶ ⟨0009⟩ Really? ¶ So, uh, you're my enemy? ¶ ⟨000C⟩ ...I guess... ¶ Are you... ¶ Are you going to make me your prisoner?! ¶ ⟨0009⟩ No! No, I wouldn't do that. ¶ But...this is a problem. ¶ ⟨000C⟩ What should we do? ¶ ⟨0009⟩ First of all, you must listen to me and do as I say. ¶ We'll talk to Princess Eirika later. ¶ ⟨000C⟩ What? NO! ¶ My commander told me Eirika's a cruel and merciless fiend who-- ¶ ⟨0009⟩ Oh, that's utter nonsense. ¶ I've never heard the princess utter an unkind word to anyone. ¶ I understand why you're frightened. You think we're the enemy. ¶ But if you'd only trust me... Will you come with me? ¶ ⟨000C⟩ Mm... ¶ Well, all right. I'll trust you, Franz.
#0a28 [26段] D ⟨00090010@0102000C0010@01190009⟩ Who are you? ¶ ⟨000C⟩ What? What? ¶ ⟨0009⟩ Are you from around here? ¶ You should find someplace to hide. These men are after me. It's not safe. ¶ ⟨000C⟩ But... But I'm... ¶ ⟨0009⟩ Yes? ¶ ⟨000C⟩ I'm a Grado soldier. I'm here to stop the princess of Renais... ¶ ⟨0009⟩ Huh? ¶ You're with Grado? ¶ ⟨000C⟩ And you're Princess Eirika? ¶ But the commander said Eirika's a cruel and merciless fiend... ¶ ⟨0009⟩ What? No, I'm... ¶ ...I don't know what Grado's officers have been telling you, but... ¶ Our two countries are at war, so I suppose they can say what they want. ¶ ⟨000C⟩ ...Mistress Eirika... ¶ I, uh, I surrender. I won't fight you. ¶ ⟨0009⟩ Huh? ¶ ⟨000C⟩ I became a soldier because I admired General Duessel's sense of honor. ¶ But the general has been very opposed to this war from the beginning... ¶ And now I see you, and you look so sad about all of this. ¶ I don't know what's right anymore. ¶ ⟨0002⟩ I'm just a soldier, but I want to decide for myself. ¶ I want to understand the truth myself, to see it with my own eyes. ¶ ⟨0009⟩ ...I see. ¶ So...does this mean you're coming with us? I suppose I should ask your name then. ¶ ⟨000C⟩ Amelia. Amelia of Silva.
#0a2a [5段] D ⟨00090010@015C000C0010@FFFF0009⟩ Wh-what do you want? Gimme a break... ¶ Leave us out of this stupid war of yours! We don't want anything to do with it! ¶ ⟨0002⟩ Or...are you just another victim, like the rest of us here? ¶ Well, regardless... Here. ¶ Take this, and go do something about all this fighting, will you?
#0a2b [11段] D ⟨00090010@0140000C0010@014B0009⟩ General Glen of the Grado Imperial Army, also known as the Sunstone... ¶ ⟨000C⟩ Yes... ¶ ⟨0009⟩ Your orders. ¶ Capture the leader of the rebel army in Carcino. Capture Eirika. ¶ ⟨000C⟩ Eirika... ¶ Do you mean the princess of Renais? ¶ ⟨0009⟩ Eirika invaded Carcino. ¶ She massacred the citizens of Port Kiris. ¶ Then, she fled south. ¶ Glen. Go. Crush the rebels who brought ruin to Carcino. ¶ ⟨000C⟩ ...Understood, sire.
#0a2c [19段] D ⟨00090010@014B000C0010@01130009⟩ ...... ¶ ⟨000C⟩ What did the emperor say, Brother? ¶ ⟨0009⟩ I've been ordered to kill the princess of Renais. ¶ Cormag, I want you to remain here in the capital. I'll go alone. ¶ ⟨000C⟩ If that's what you want, Brother, so be it. But you seem troubled... ¶ Don't tell me you're concerned about fighting the princess of a ruined land! ¶ ⟨0009⟩ ...Hm... I never was able to slip anything past you, little brother. ¶ You're right. This duty falls heavily on my shoulders, more than any other. ¶ ⟨000C⟩ Tell me, Brother, do you know this princess? ¶ ⟨0009⟩ Yes. When Renais and Grado were still close... ¶ I met the girl-- I met Eirika only once. ¶ We spoke briefly, but I felt she was a woman of great kindness. ¶ I cannot bring myself to believe Princess Eirika is evil. I cannot. ¶ ⟨000C⟩ ...Glen. ¶ The emperor has ordered-- ¶ ⟨0009⟩ There's the rub, Cormag. That's it exactly. ¶ His Majesty has never spoken a falsehood in all the time I've served him. ¶ And as a servant of the empire, I am duty bound to obey his orders. ¶ But I can see no reason to think Princess Eirika's heart is any less gentle now.
#0a2d [23段] D ⟨000A0010@014B00080010@0113000C0010@0142001C000C⟩ What are these cowardly mutterings? ¶ It is because you three generals are weak that we others must work so hard. ¶ And yet you get the honor of killing the girl. How I long to do your duty for you! ¶ ⟨000A⟩ Rrrr! ¶ Valter, you treacherous swine... ¶ ⟨000C⟩ What's this? Is this how you speak toward your peer knights of the realm? ¶ Lest you've forgotten, I, too, am a general--the same rank as you. ¶ ⟨000A⟩ You wretch. You were cast out from the army for mistreating civilians. ¶ What lies have you told to receive pardon and reinstatement at the same time? ¶ ⟨000C⟩ Our beloved emperor felt my skills were needed, and his word is law. ¶ His Majesty has earned my sincerest and most undying gratitude. ¶ And then we have you three. Duessel, Selena, and you... ¶ The three of you have proven to be unreliable time and time again. ¶ We were brought in to plug the holes, don't you see? ¶ You ought to thank me, Glen! ¶ ⟨0008⟩ Valter! If you dare insult my brother further... ¶ ⟨000C⟩ Come now, Cormag. And what would you do to me if I did? ¶ Would you fight me? Here? Would you show such disloyalty to the emperor? ¶ ⟨0008⟩ ... ¶ ⟨000A⟩ Peace, Cormag. ¶ We are His Majesty's men. We will honor his commands. ¶ Mark my words, Valter: your crimes are neither forgotten nor forgiven. ¶ ⟨000C⟩ Hmph...
#0a2e [79段] D ⟨00090010@010F000B0010@011B000D0010@011C001C000B⟩ Prince Innes. What do you say? Can you continue? ¶ ⟨0009⟩ Yes, of course. Do you believe this is enough to make me give up? ¶ I am surprised you mercenaries haven't turned and fled, though. ¶ ⟨000B⟩ Naw. You see, Gerik's Mercenaries takes its name from me, Gerik. I'm the chief here. ¶ If I quit while our employer still fought on, they'd want a new name, you follow me? ¶ So... What's the plan? ¶ ⟨0009⟩ Same as before. We remain surrounded. ¶ They're not going to allow us simply to walk out of here... ¶ ⟨0002⟩ I sent a messenger off with news of our plight. ¶ However, even on the wings of a pegasus knight, Frelia is days away. ¶ We can expect no help from them. ¶ ⟨000B⟩ So we tighten our belts and survive, is that it? ¶ Or would you rather quit this place and rest in comfort? ¶ ⟨0009⟩ Surrender? ¶ I'm the prince of Frelia. I don't know the meaning of the word. ¶ The fate of the world rides on my shoulders, and I'll make it to Jehanna. ¶ Even if I have to crawl there to do it. ¶ ⟨000B⟩ Now, that makes me feel better. ¶ If you're so determined, we may all live a little while longer... ¶ ⟨000D⟩ Hey, Chief, Prince. ¶ ⟨000B⟩ What is it, Tethys? ¶ ⟨000D⟩ I've got bad news...and then I've got worse news. ¶ ⟨000B⟩ What's the bad news? ¶ ⟨000D⟩ We've no more weapons in reserve. What you're holding is what we've got. ¶ Once those are gone, there won't be much fight left in us. ¶ ⟨000B⟩ That is bad news... Well? What's the worse news? ¶ ⟨000D⟩ They've begun to move. They're going to attack again. ¶ Looks like they're sending up the whole lot of 'em this time. ¶ ⟨0009⟩ ...... ¶ Right. You two, you're done here. Discharged. Fired. Whatever. ¶ You can surrender or flee. The choice is yours. ¶ ⟨000B⟩ What? ¶ ⟨0009⟩ I'm the one they're after. ¶ Throw down your weapons, and you'll walk away alive. ¶ I don't need you here. You'll only be in my way. ¶ Who knows? You filthy sellswords'll probably sell me out anyway. ¶ ⟨000D⟩ Hold on there! That's not true, and you know it! ¶ ⟨000B⟩ Peace, Tethys. ¶ Hey, Prince. What are you going to do? ¶ ⟨0009⟩ I'm going to get out of here on my own. ¶ I'll break to the south and escape into the mountains. ¶ ⟨000B⟩ That ain't gonna be easy. How you plan on doing that? ¶ ⟨0009⟩ I'm not telling you. I've no idea when you'll decide to betray me. ¶ Go on. Get out of here. I'd rather do this alone. ¶ ⟨000B⟩ Sounds like you're trying to make sure you're the only one who dies. ¶ ⟨0009⟩ ...... ¶ Fool. I've no intention of dying. ¶ But there can be no false hope of reinforcements riding in to save the day. ¶ You and I are not the same. You're a commoner, and I'm Frelia's heir. ¶ We of noble birth do not shirk the duties to which we are born. ¶ ⟨000B⟩ ...... ¶ ⟨0009⟩ What are you waiting for? You may go. ¶ ⟨000B⟩ Well played, milord. ¶ I've always loved the melodrama of martyrdom... ¶ There's no way I can abandon you after that fine performance. ¶ ⟨0002⟩ I'm staying with you. To the end. ¶ ⟨0009⟩ To the-- What are you saying? ¶ You dare ignore the orders of the one who's paying your wages?! ¶ ⟨000B⟩ Tethys, I want you to go and surrender. ¶ Give my regards to Ewan and Marisa. ¶ ⟨000D⟩ Don't be ridiculous. I'm not going anywhere. ¶ Now would the two of you kindly stop acting like such...men? ¶ And you! You've already fired us. You can't order us to leave now. ¶ ⟨0009⟩ Unbelievable... ¶ And you people call yourselves mercenaries? ¶ I thought you fought for money, not for duty. ¶ ⟨000B⟩ Yeah, that's one of the rules. Guess we're lousy mercenaries, eh? ¶ Now let's get thinking. We still need a plan to get us all out of here alive. ¶ You're supposed to be a good tactician, so I figure I won't die easily. ¶ Tell us what to do, Prince. We'll follow your orders. ¶ ⟨0009⟩ ...... Hm. Very well. ¶ I'll see what I can do to avoid getting us filled with arrows. ¶ ⟨000D⟩ Ah... Say, Prince. ¶ If, by some miracle, aid were to come, from what direction would it arrive? ¶ ⟨0009⟩ ...From the north. But there's little or no hope of that. ¶ Even if Frelia were to send us aid, they would not arrive until... ¶ ⟨000D⟩ This may be good news... Then again, it may be more bad news. ¶ ⟨0002⟩ There. On that northern mountain path... ¶ Someone's coming.
#0a2f [4段] D ⟨00090010@0102000C0010@01040009⟩ Prince Innes! ¶ ⟨000C⟩ Princess Eirika, the prince is surrounded by the mercenary armies of Carcino. ¶ He looks vastly outnumbered. I doubt he can hold out much longer. ¶ ⟨0009⟩ I can see that. Let's hurry!
#0a30 [8段] D ⟨00090010@013A0009⟩ Heh heh... ¶ My plan to get rid of Klimt has yielded some unexpected fruit. ¶ The head of Frelia's Prince Innes will make a fine gift to Grado. ¶ ⟨000C0010@016B000C⟩ Lord Pablo, Prince Innes and his men have taken refuge in a mountain stronghold. ¶ Do we have your permission to finish them off? ¶ ⟨0009⟩ Yes. Flush the prince out and cut him down. ¶ We'll find Klimt later and roast his old bones as well. ¶ Heh heh heh...
#0a31 [10段] D ⟨00090010@0154000C0010@015C000C⟩ Lord Klimt, Pablo's troops are moving toward the stronghold. ¶ It looks like they're planning on chasing down Prince Innes and his men. ¶ ⟨0009⟩ Pablo, you mad, reckless imbecile... ¶ ⟨0002⟩ If Prince Innes dies here, the bond between Carcino and Frelia is sundered forever. ¶ Carcino will be nothing more than a vassal paying tribute to Grado... ¶ We must find some way to aid Prince Innes. ¶ ⟨000C⟩ Wait, my lord Klimt! ¶ Pablo is after you as well. If you reveal yourself here... ¶ ⟨0009⟩ Ahh... ¶ May fortune keep you safe, Prince Innes...
#0a32 [11段] D ⟨00090010@011E000C0010@016B000C⟩ Hey! You're up! ¶ You're getting paid a lot more than us common soldiers. ¶ Time you earned your gold! ¶ ⟨0009⟩ I hear you. ¶ Where do I start killing? ¶ ⟨000C⟩ Th-that way! The Frelian troops! ¶ Don't point that blade in our direction! ¶ ⟨0009⟩ I'll do what I can. No promises. ¶ Good day. ¶ ⟨00090011000C⟩ Whew... So that's Marisa, the Crimson Flash of Gerik's Mercenaries... ¶ She's a beauty, but I'll keep my distance...and keep my head.
#0a33 [5段] D ⟨00090010@013A0009⟩ Yahh...!? ¶ You! You're... Prince Innes! ¶ ⟨00090011000C0010@010F000C⟩ ...You're one of Carcino's councilmen. ¶ Trying to trap me is a mistake. Failing, an expensive one. ¶ I think it's time for you to learn how expensive.
#0a34 [3段] D ⟨00090010@013A0009⟩ No one can withstand the might of Grado... ¶ Logic dictates we join now or be subjugated later. ¶ I made the rational decision. The only decision!
