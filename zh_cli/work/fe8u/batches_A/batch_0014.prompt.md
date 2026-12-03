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

#0a35 [3段] D ⟨00090010@013A0009⟩ Urrgh... N-no. ¶ I cannot die when there is such wealth to be had... ¶ Re-retreat! Mercenaries, to me!
#0a36 [6段] D ⟨000A0010@0142000E0010@016B000A⟩ ...I've found you, Eirika. ¶ Seems you're as skilled as reports say. This is going to be fun. ¶ Yes, yes, yes. I do so love strong women. ¶ ⟨000E0080@000A001C0008⟩ Shall we attack, General Valter? ¶ ⟨000A⟩ No, we'll pass on dessert for now. ¶ Allow them to escape. We're leaving.
#0a37 [35段] D ⟨000C0010@010200090010@010F000C⟩ Prince Innes, are you well? ¶ ⟨0009⟩ Eirika...I'm sorry for troubling you. ¶ ⟨000C⟩ No, it was no trouble. ¶ ⟨000F0010@0154000F⟩ Oh, Prince Innes! Thank goodness, you're unharmed! ¶ ⟨000C001100090080@000C00080010@0102000F0080@000F0008⟩ Who are you? ¶ ⟨000D⟩ Oh, where are my manners? ¶ I am a member of Carcino's Council of Elders. My name is Klimt. ¶ ⟨0008⟩ A council member? ¶ ⟨000A⟩ So you're one of the traitors who ordered-- ¶ ⟨000D0080@000F000D⟩ P-peace, please! ¶ I have no intention of opposing you or quarreling with you. ¶ I, too, have been marked for death by Pablo... ¶ ⟨0008⟩ What is this all about? ¶ ⟨001C000D0080@000E000C⟩ It's a shameful tale... Carcino is a nation divided. ¶ As you know, Carcino has no king but is ruled by a council. ¶ But now the council has broken apart into factions mired in discord... ¶ ⟨0008⟩ Factions... ¶ You're saying that the whole of Carcino has not betrayed Frelia? ¶ ⟨000C⟩ Correct. The moderate factions prefer to preserve our alliance with Frelia. ¶ Pablo's faction wishes to endear us to Grado, to surrender us to their armies. ¶ ⟨0002⟩ Once Pablo realized he couldn't ply us with bribes, he began to have us assassinated. ¶ Those of us who remain have taken refuge underground. We oppose him where we can. ¶ If you hadn't shown up, I'm not certain I would still be breathing... ¶ ⟨000A⟩ I do recall enemy troops combing this area when I arrived... ¶ They were searching for you, is that it? ¶ ⟨000C⟩ Pablo has usurped rule of the council. We had no choice but to hide. ¶ Not all of Carcino's council has gone over to Grado's side, though... ¶ You must believe me--the whole of Carcino does not believe as Pablo does. ¶ ⟨000A⟩ ...I see. ¶ ⟨0008⟩ Lord Klimt... I understand the hardships you've endured. ¶ I am pleased to hear all of Carcino is not our foe. ¶ ⟨000C⟩ I will depart at once for Frelia to explain our circumstance to the king. ¶ I think it is best if you return to Frelia as well. ¶ Pablo has considerable wealth, and he commands a vast mercenary force. ¶ I'm sure he'll send more of them this way as soon as he is able.
#0a38 [12段] D ⟨000B0010@010F000D0010@010200080010@011C000A0010@011B001C000A⟩ Prince Innes. ¶ Tethys and I are staying with you. Is that gonna work? ¶ ⟨000B⟩ Yes, I would appreciate the help. ¶ Starting now, you've got a new contract, though--the pay's double. ¶ If the two of you hadn't stayed with me back there, I would not have survived. ¶ Gerik, Tethys... Thank you. You have my gratitude. ¶ ⟨0008⟩ Tell me something, Prince. ¶ Did you get...er...hit on the head during that last skirmish? ¶ ⟨000B⟩ ...That's unkind. My neck is not so stiff that I cannot show gratitude. ¶ I would ask for your continued support in the days ahead. ¶ ⟨000D⟩ We both ask for your help. ¶ ⟨000A⟩ We've got a deal. Let's keep each other alive.
#0a39 [22段] D ⟨00090010@0121000C0010@011C0009⟩ Ah! There you are, Sister. ¶ ⟨000C⟩ Ewan! ¶ How is it... What are you doing here? ¶ I told you to wait in the inn and behave yourself, didn't I? ¶ ⟨0009⟩ Yeah, but you always run off and disappear. ¶ It's not fair. I want to have adventures, too. ¶ ⟨000C⟩ You are such an imp... ¶ I am not out here running about having fun, you know? ¶ ⟨0009⟩ I know. ¶ That's why I came to see you. ¶ ⟨0002⟩ I can help. ¶ My teacher finally got around to teaching me some magic. ¶ Check this out. ¶ ⟨000C⟩ H-hey! Knock it off. ¶ You shouldn't be using magic here! ¶ ⟨0009⟩ Well, I just thought maybe I could help you work is all. ¶ I can protect you now, Sis. ¶ Come on, take me with you. I don't wanna stay in that inn anymore. ¶ ⟨000C⟩ Oh...all right. ¶ I'll go and speak to the Chief and Princess Eirika. ¶ Don't wander off while I'm gone. ¶ ⟨0009⟩ Yahoo!
#0a3a [35段] D ⟨000A0010@010200080010@010F000C0010@0104001C000C⟩ Princess Eirika, Prince Innes. ¶ I think we should follow the advice we've been given and return to Frelia. ¶ Continuing on through Carcino like this is too great a risk to your safety. ¶ ⟨0008⟩ The peril is self-evident. ¶ However, I have to reach Jehanna, and the only way is through Carcino. ¶ If I don't hurry, nations will fall, one after another, to Grado's hunger. ¶ ⟨000A⟩ Innes is right. ¶ And the road to Rausten leads me through both Carcino and Jehanna. ¶ However, pressing on will only invite more mercenary attacks. ¶ ⟨000C0011000B0010@0121000B⟩ Hey, I've got an answer. ¶ I know a way that leads over the mountains straight to Jehanna! ¶ Want me to guide you? ¶ ⟨000A⟩ ...And who might you be? ¶ ⟨000D0010@011C000D⟩ Ewan! Shush! ¶ You know better than to interrupt people when they're talking. ¶ I'm so sorry. Please let me take my brother out of the way. ¶ Come on, Ewan. Let's go. ¶ ⟨000A⟩ No, no--wait, please. ¶ Do you really know a route through the mountains? ¶ ⟨000B⟩ That's what I said. ¶ At the top of that mountain, there's a village named Caer Pelyn. ¶ That's where my teacher lives. ¶ I'm sure he'll lead you through if you ask him nicely. ¶ ⟨0008⟩ What is your teacher's name? ¶ ⟨000B⟩ My teacher? His name is Saleh. ¶ ⟨0008⟩ Saleh... ¶ I've heard that name on the lips of Frelia's spy network lately. ¶ He's a powerful wielder of magic who has been fighting bandits and monsters. ¶ The spies mentioned something about a Caer Pelyn, if I remember. ¶ ⟨000A⟩ What do you think? ¶ ⟨0008⟩ Hm. If my spies are accurate, this Saleh is someone we can trust. ¶ ⟨000A⟩ Very well, Ewan. Will you take us to meet your teacher? ¶ ⟨000D⟩ Are you sure you can do this, Ewan? ¶ ⟨000B0080@000D000B⟩ Not a problem! ¶ All right, everyone. See if you can keep up!
#0a3b [35段] D ⟨000A0010@010200080010@010F000C0010@0104001C000C⟩ Princess Eirika, Prince Innes. ¶ I think we should follow the advice we've been given and return to Frelia. ¶ Continuing on through Carcino like this is too great a risk to your safety. ¶ ⟨0008⟩ The peril is self-evident. ¶ However, I have to reach Jehanna, and the only way is through Carcino. ¶ If I don't hurry, nations will fall, one after another, to Grado's hunger. ¶ ⟨000A⟩ Innes is right. ¶ And the road to Rausten leads me through both Carcino and Jehanna. ¶ However, pressing on will only invite more mercenary attacks. ¶ ⟨000C0011000B0010@0121000B⟩ Hey, I've got an answer. ¶ I know a way that leads over the mountains straight to Jehanna! ¶ Want me to guide you? ¶ ⟨000A⟩ ...And who might you be? ¶ ⟨000B⟩ I'm Ewan. ¶ And you're adventurers, right? ¶ Tell you what--take me with you, and I'll help out. I'm a mage! ¶ ⟨0008⟩ ...A mage? You're a child. And a beggar, more like than not. ¶ Off with you. You're wasting our time. ¶ ⟨000B0080@000D000B⟩ A child? Good luck then. ¶ ⟨000A⟩ No, wait. Hold on a moment. Do you really know of a mountain path? ¶ ⟨000B⟩ That's what I said. ¶ At the top of that mountain, there's a village named Caer Pelyn. ¶ That's where my teacher lives. ¶ I'm sure he'll lead you through if you ask him nicely. ¶ ⟨0008⟩ What is your teacher's name. ¶ ⟨000B⟩ My teacher? His name is Saleh. ¶ ⟨0008⟩ Saleh... ¶ I've heard that name on the lips of Frelia's spy network lately. ¶ He's a powerful wielder of magic who has been fighting bandits and monsters. ¶ The spies mentioned something about a Caer Pelyn, if I remember. ¶ ⟨000A⟩ What do you think? ¶ ⟨0008⟩ Hm. If my spies are accurate, this Saleh is someone we can trust. ¶ ⟨000A⟩ Very well, Ewan. Will you take us to meet your teacher? ¶ ⟨000B0080@000D000B⟩ Not a problem! ¶ All right, everyone. See if you can keep up!
#0a3c [14段] D ⟨00090010@0102000C0010@010F0009⟩ Prince Innes! Are you well? ¶ ⟨000C⟩ Eirika... Is that you? ¶ ⟨0009⟩ We've come to aid you. ¶ You must be exhausted. Please fall back and rest. ¶ We'll take care of these dogs. ¶ ⟨000C⟩ I cannot allow that. ¶ I will not run and hide while a woman protects me... ¶ We will continue to fight. You can join us. ¶ ⟨0009⟩ If that's how you want it. Let's go then. ¶ ⟨000C⟩ ...Eirika, a moment. ¶ ⟨0009⟩ Prince? ¶ ⟨000C⟩ I would give you my thanks. ¶ You, the princess of Renais, came to my aid... ¶ ...I am in your debt.
#0a3d [12段] D ⟨00090010@012C000C0010@010F00090080@000B0009⟩ Brother! ¶ ⟨000C⟩ Tana?!? ¶ What? How did... What are you doing here? ¶ ⟨0009⟩ I came with Eirika. ¶ Wait here, Brother. It's my turn to protect you. ¶ ⟨000C⟩ Stop playing the soldier, Tana. You will return to the palace at once. ¶ ⟨00090080@000A0008⟩ I will not! ¶ Eirika, Ephraim, and you are all risking so much... ¶ I can't sit at home and watch! I have to do something to help. ¶ ⟨000C⟩ Tana... ¶ ...We'll talk about this later. For now, we join forces with Eirika. ¶ ⟨00080080@000B0009⟩ Thank you, Brother.
#0a3e [6段] D ⟨00090010@010F000C0010@011B0009⟩ Reinforcements have arrived, Gerik. ¶ ⟨000C⟩ Lucky us, eh? Good thing we held out as long as we did. ¶ ⟨0009⟩ That was your doing. Thank you. ¶ ⟨000C⟩ Don't let your guard down now, Prince. ¶ There are still enemies to fight, and it'd be such a shame to die now. ¶ ⟨0009⟩ I agree completely. Let's go.
#0a3f [6段] D ⟨00090010@010F000C0010@011C0009⟩ Reinforcements have arrived, Tethys. ¶ ⟨000C⟩ Really? Perhaps faith is a good thing. ¶ I've never had much before, but perhaps good things do happen to good people. ¶ ⟨0009⟩ Faith had nothing to do with this. ¶ Let's go. We must join them. ¶ ⟨00090011000C⟩ What a strange nobleman.
#0a40 [6段] D ⟨00090010@011B000C0010@011C0009⟩ Hey, Tethys. Looks like help is on the way. ¶ ⟨000C⟩ Really? Perhaps faith is a good thing. ¶ I've never had much before, but perhaps good things do happen to good people. ¶ ⟨0009⟩ Good things? I like the sound of that. What do you suppose might come my way? ¶ ⟨000C⟩ Ha ha... I wonder... ¶ ⟨000C⟩ @0080@001F
#0a41 [8段] D ⟨00090010@011C000C0010@011B0009⟩ Say, Chief. ¶ I've got good news, and I've got better news. ¶ ⟨000C⟩ Eh? What's the good news? ¶ ⟨0009⟩ Within our band of mercenaries... ¶ There are two women enamored of you. ¶ ⟨000C⟩ Huh? What're you talking about? You a fortune-teller now? ¶ And what's the better news? ¶ ⟨0009⟩ Help has arrived. Looks like we may survive after all.
#0a42 [17段] D ⟨00090010@011B000C0010@011E0009⟩ Is that you, Marisa? ¶ ⟨000C⟩ Chief. ¶ ⟨0009⟩ What a mess... Looks like the guild bungled. ¶ ⟨0002⟩ They're usually diligent about making sure this sort of thing doesn't happen. ¶ But here we are, two people of the same troop, working for opposite sides. ¶ ⟨000C⟩ What should we do? ¶ ⟨0009⟩ Aye, well, that's a good question... ¶ As a mercenary, your loyalty should always lie with the person paying your wages. ¶ You decide. We can cross blades if you want, but I'd rather you retreat. ¶ 'Course, if you betray your employer, you'll soil your sterling name. ¶ ⟨000C⟩ C'mon, Chief. ¶ What would YOU like me to do? ¶ ⟨0009⟩ Well, that's easy. I'd like you to come over and join my side. ¶ ⟨000C⟩ Right. Done. ¶ ⟨0009⟩ Ho-hold on... Is that it? Just like that? ¶ You know what this will do to your reputation, right? ¶ ⟨000C⟩ Uh-huh.
#0a43 [3段] D ⟨00090010@0161000C0010@FFFF0009⟩ Elder Pablo used his fortune to build his own private army. ¶ Now he's using it to wrest control of Carcino from the council's hands... ¶ Please...help Lord Klimt, so that he can help us.
