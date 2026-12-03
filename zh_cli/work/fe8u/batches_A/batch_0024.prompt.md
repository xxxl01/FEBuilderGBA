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

#0ad7 [13段] D ⟨00090010@0114000C0010@0122000C⟩ Oh my! ¶ In that case, I  must accompany you. ¶ ⟨0009⟩ Do you understand that we alone are facing all the armies of Grado? ¶ We face untold numbers, and our odds of success are embarrassingly small. ¶ ⟨000C⟩ You clearly do not know who I am. ¶ Do not be startled by what I'm about to disclose to you... ¶ I am the princess of Rausten, theocracy of the righteous! ¶ ⟨0009⟩ You're the princess of Rausten? ¶ Hm. You certainly don't have the bearing of a commoner, but... ¶ ⟨000C0080@000E000C⟩ Ah, of course. My natural nobility gives me away every time. ¶ Truth to tell, dire circumstances have led me to begin this journey in secret. ¶ ⟨0002⟩ Prince Ephraim of Renais, please be assured that Rausten is your ally. ¶ Let us stand together against the villainous Grado Empire!
#0ad8 [8段] D ⟨0009001100090010@0123000C⟩ ...Well, that's that, Dozla. ¶ We will now be traveling with Ephraim and his companions. ¶ ⟨0009⟩ Gwah ha ha! Understood! ¶ For you, Princess L'Arachel, I would dive headlong into a sea of evil! ¶ Why, I'd even tie myself up with ropes and chains first! ¶ ⟨000C⟩ Such fabulous devotion! You are truly my most loyal attendant. ¶ Let us be off then. ¶ ⟨0009⟩ Gwah ha ha!
#0ad9 [18段] D ⟨00090010@0114000C0010@01220009⟩ You are... ¶ ⟨000C⟩ Fret not, O weary traveler, for I am here to save you! ¶ I grant you the favor of my divine aid. ¶ ⟨0009⟩ Who are you? What are you doing here? ¶ ⟨000C⟩ Ah! Can it be? Do you not know the tales of my deeds? ¶ Have you not heard of the beauteous young woman traveling to defeat evil? ¶ ⟨0009⟩ No, I haven't. ¶ ⟨000C0080@000F000D⟩ @0080@001D ¶ ⟨000D⟩ Oh... ¶ ⟨000D⟩ @0080@001C ¶ ⟨0009⟩ What is it? ¶ ⟨000D0080@000E000C⟩ It's nothing... Please pay me no mind. ¶ I just feel a bit like being alone and weeping for a while. ¶ ⟨0009⟩ What? No, you can't... This is no place for crying. ¶ I'm sure you've noticed, but we're under attack by monsters. ¶ If you can do anything to help, we would appreciate it. ¶ ⟨000C⟩ That's a good idea! I'll do it. ¶ Now, I want you to observe closely my graceful actions!
#0ada [5段] D ⟨00090010@0122000C0010@01230009⟩ Dozla. ¶ ⟨000C⟩ Yes? What is it, Princess L'Arachel? ¶ ⟨0009⟩ We're going to be working together with those people. ¶ I want you to stay close by. Are you ready? ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! Ready as always!
#0adb [6段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim, we've docked in Taizel. ¶ There's no sign of enemy troops at this time. ¶ ⟨0009⟩ Understood. Let's move quickly and prepare to go ashore. ¶ We've a straight road to the capital from here, but we'll be fighting for every step. ¶ ⟨000C⟩ Yes, and the fighting will only grow fiercer as we near the capital. ¶ If I may, my lord, I'd like to make a suggestion.
#0adc [15段] D ⟨000C0010@012000090010@0121000C⟩ This is the town, isn't it, Ewan? ¶ ⟨0009⟩ Yep. Thanks a lot, Teacher. ¶ This is where Marisa is supposed to be. ¶ I have to tell her what's going on, or she'll end up working for free. ¶ ⟨000C⟩ What happened? I heard there was some mistake, but... ¶ ⟨0009⟩ Yeah, the mercenary guild got Marisa mixed up with someone else. ¶ I don't know where she was supposed to go, but they sent her here instead. ¶ I figured I'd better let her know about the mix-up, right? ¶ So what are you going to do now? ¶ ⟨000C⟩ I'm heading back to the village. ¶ I've looked near and far, but I haven't been able to locate the Lord Dragon. ¶ I must report my findings. ¶ ⟨0009⟩ Oh, I see... ¶ ⟨000C⟩ I'll be going now. Remember what I told you, Ewan... ¶ ⟨00090080@000B0009⟩ I know, I know. Don't be reckless with magic.
#0add [2段] D ⟨00090010@01210009⟩ Well, I'd better get going and find Marisa. ¶ That looks like a good place to start asking around.
#0ade [17段] D ⟨000A0010@0114000C0010@0104000E0010@0126000E⟩ Ephraim... From the east... ¶ ⟨000E0080@000A000A⟩ ...That won't do, Seth. ¶ I cannot approve of sending reservists to the front lines. ¶ ⟨000C⟩ But...the Grado army outnumbers our own by a tremendous amount. ¶ We have talented soldiers, but that counts for nothing against those numbers. ¶ Currently, we have some ready reservists in the rear, protecting our supply convoy. ¶ What good is defending our convoy if it comes at the cost of losing the front? ¶ We must abandon our rear guard and strengthen the van, or we've already lost. ¶ ⟨000A⟩ This is enemy territory. We cannot surrender the convoy! ¶ ⟨000C⟩ But, Prince Ephraim... ¶ ⟨000A⟩ Seth, I know you only want to improve the odds of our success. ¶ And I know you make these suggestions in part to protect me from harm. ¶ However, I have no intention of changing my mind in this. I-- ¶ ⟨0002⟩ ...Myrrh? ¶ ⟨00080080@000A0008⟩ Oh, pardon...me... ¶ I-I... It's nothing. ¶ ⟨00080011000A⟩ Myrrh...
#0adf [4段] D ⟨000A0010@011400080010@0104000C0010@016A000C⟩ Prince Ephraim! It's a trap! ¶ The city's crawling with Grado men! We're under attack! ¶ ⟨0008⟩ Prince Ephraim. ¶ ⟨000A⟩ All troops prepare to fight! To arms!
#0ae0 [8段] D ⟨000C0010@0143000C⟩ Soldiers of Grado! You call yourself warriors? You're pathetic! ¶ Fort Rigwald? You lost it! Your General Duessel? A traitor! ¶ Where is the honor of the Grado Imperial Army? It wallows in filth and mud! ¶ Is this the ending you envisioned? Is this how you would be remembered? ¶ Will you let the bards sing of how you fell to the renegade Ephraim? ¶ ⟨0002⟩ I think not! ¶ Now get up and fight! Kill them all! ¶ And bring me Ephraim's head!
#0ae1 [21段] D ⟨00090010@0143000C0010@0148000C⟩ Heh heh heh... ¶ Caellach. Interesting. What are you doing here? ¶ You were ordered to loose your dogs of war on Jehanna, were you not? ¶ ⟨0009⟩ Keep silent, you decrepit sod. I told you, Jehanna's under control. ¶ My plan is in full effect. All we need do now is wait. ¶ You see, Jehanna is an overripe fruit. ¶ It's being devoured by worms from within. We can pluck it anytime we wish. ¶ ⟨000C⟩ Heh heh heh... Oh, how your plans seem to have gone awry. ¶ Even now, Eirika makes her way toward Jehanna. ¶ Your perfect fruit has turned to rot while you did nothing. ¶ It's time. You will return to the capital with me. ¶ ⟨0009⟩ What?! Are you truly serious, you old goat? ¶ Glen... ¶ No, it's that black-hearted Valter... What's he playing at now? ¶ ⟨000C⟩ There's no call for that sort of talk. That one has his uses after all. ¶ You can leave the defeat of Ephraim to your subordinates. ¶ Oh yes, and you can use the troops I brought with me as well. ¶ It will, no doubt, be an interesting battle. Heh heh heh... ¶ ⟨0002⟩ Let's go now, Caellach. ¶ You wouldn't want to hurt a certain someone's feelings, would you? ¶ ⟨0009⟩ Bah. What else can I do?
#0ae2 [3段] D ⟨000C0010@0114000C⟩ More of those fiends? ¶ What's going on? Their movements... ¶ It's... It's as though those creatures are cooperating with Grado's army...
#0ae3 [8段] D ⟨00090010@0114000C0010@0104000C⟩ The enemy troops have been defeated. We're taking care of the wounded now. ¶ ⟨0009⟩ Understood. We'll rest in this city until we're prepared to advance. ¶ Replenish supplies and rest the troops. ¶ Remind every soldier that anyone who breaks the city's laws will be severely punished. ¶ Anything else? ¶ ⟨000C⟩ We should prepare defenses along the east in case of assault. ¶ The capital's not far, and fresh troops could be here at any time. ¶ ⟨0009⟩ Good point. All right, set up three rotating watches. Then--
#0ae4 [2段] D ⟨00090010@01260009⟩ ... ¶ ⟨0002⟩ Pardon me, Ephraim...
#0ae6 [19段] D ⟨000E0010@0121000C0010@011E000C⟩ ...It's over. ¶ Looks like we lost. ¶ ⟨000E0080@000A00080080@000A0008⟩ Ah, Marisa! I found you! ¶ ⟨000C⟩ Ewan? ¶ What are you doing here? ¶ ⟨00080080@000B0009⟩ Marisa, the mercenary guild sent you here, didn't they? ¶ They assigned you to fight under Commander Gerik, right? ¶ ⟨000C⟩ That's right. ¶ But the chief's not here. ¶ ⟨0009⟩ I know! It was all a mistake. ¶ Your commander's over there, working on another job. ¶ He wants you to join him. ¶ ⟨000C⟩ Really? ¶ He said that? ¶ ⟨00090080@000B0009⟩ Yep. ¶ ⟨000C⟩ I'm on my way. ¶ ⟨0009⟩ Hey, wait! Wait! Take me with you. ¶ This group's headed east, too. Let's stick with them for now. ¶ ⟨000C⟩ Very well.
