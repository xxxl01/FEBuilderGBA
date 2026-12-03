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

#0bbb [19段] D ⟨00090010@012E000C0010@01500009⟩ Don't make that face. ¶ We'll see each other again. All three of us--you, me, and Eirika. ¶ ⟨000C⟩ Yeah... I know. ¶ But when we get older, when we each take the reigns of our nations, ¶ we probably won't meet again... Not like this, I mean. Not as friends. ¶ ⟨0009⟩ What's that got to do with anything? ¶ Kings are humans, too. Emperors need not be friendless, you know. ¶ ⟨000C⟩ I suppose you're right. You have a knack for cutting to the heart of things. ¶ But becoming a king or an emperor is not something you can take lightly. ¶ I really don't think we'll be the same people we are right now... ¶ ⟨0002⟩ What if Renais and Grado went to war? What if we were forced to fight? ¶ ⟨0009⟩ Don't be ridiculous. That would never happen. ¶ ⟨000C⟩ If... If it did... ¶ We'd still be friends, wouldn't we? ¶ ⟨0009⟩ Even if that happens, yes. ¶ We're friends forever. Nothing can change that. You'll see. ¶ ⟨000C⟩ Hm... ¶ All right, Ephraim. ¶ ⟨0002⟩ Then I will see you again.
#0bbc [26段] D ⟨00090010@0102000C0010@01460009⟩ Lyon! ¶ ⟨000C⟩ ...... ¶ Eirika? ¶ ⟨0009⟩ Lyon... It is you, isn't it, Lyon?! ¶ ⟨000C⟩ Yes... ¶ But I'm... I'm almost completely gone. ¶ ⟨0015000C⟩ Before I'm lost entirely, I want to apologize. ¶ I'm sorry, Eirika. This is all my fault. ¶ I was too weak... ¶ ⟨0009⟩ You're not to blame, Lyon. ¶ It was the Demon King. He was controlling you... ¶ ⟨000C⟩ No, that's not true, Eirika. ¶ When the Demon King reached into me from inside the Dark Stone... ¶ When he whispered he would see all my dreams and desires made true... ¶ I...I did not reject him. ¶ ⟨0015000C⟩ In the shadows of my heart, he saw jealousy...vanity... ¶ It was my weakness that put these emotions there, allowed them to thrive. ¶ ⟨0009⟩ Everyone has weaknesses, Lyon. ¶ You're not the only one. I do. I'm sure my brother does... ¶ Don't hate yourself for having these feelings, please. ¶ ⟨000C⟩ Thank you, Eirika. ¶ You were always...so kind. ¶ ⟨0015000C⟩ The Demon King will claim my flesh as a vessel for his resurrection. ¶ Before that can happen... I want you to kill me. ¶ I'm sorry, Eirika. I'm already-- ¶ ⟨0009⟩ ......
#0bbd [15段] D ⟨00090010@0102000C0010@014A⟩ @0080@0025 ¶ ⟨000C⟩ Oh, please... ¶ Are you done turning your failings into some sad epic of personal tragedy? ¶ It's time we started then. ¶ I have a ritual to complete... and some nuisances to kill. ¶ @0080@0025 ¶ ⟨0009⟩ Shut your mouth. ¶ I won't allow you to desecrate Lyon's body any further. ¶ You will not return to this world. I will stop you myself if I must. ¶ @0080@0025 ¶ ⟨000C⟩ Ah, is that so? And do you honestly think yourself capable, wench? ¶ You once prayed for this fool's salvation. Can you bring yourself to kill him? ¶ @0080@0025 ¶ ⟨0009⟩ I can and I will. ¶ I made a promise to Lyon, and I intend to honor it.
#0bbe [23段] D ⟨00090010@0114000C0010@01460009⟩ Lyon. ¶ ⟨000C⟩ You came after all, Ephraim. I'm glad. ¶ ⟨0009⟩ Lyon. ¶ Is this... Is this my fault? ¶ Am I responsible for how much you've changed? ¶ I haven't seen you for two years now... ¶ Have you...hated me that entire time? ¶ ⟨000C⟩ No, Ephraim. ¶ I was never dishonest. I liked you both. I still do. ¶ But I was envious of you, too. ¶ That's why I...desired this. ¶ You may not believe me when I tell you this, but... ¶ Even now, after all this, I still consider you a friend. ¶ ⟨0009⟩ Lyon... ¶ ⟨0002⟩ You know that I do, too. I spoke the truth to you... ¶ I truly thought that we would always be friends. ¶ ⟨0002⟩ That's why I... ¶ I have to stop you. ¶ ⟨000C⟩ Of course. I know... ¶ You are Ephraim, after all. You could do no less, my friend. ¶ Well, come then, Ephraim. Try and stop me. ¶ I will defeat you, and then I will save the people of Grado. ¶ No one... No one will stand in my way.
#0bbf [6段] D ⟨000C0010@0102000C⟩ Lyon... I hope you're watching. ¶ I will defeat the Demon King. ¶ ⟨000C001100090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ Hah, do you really think your blade can hurt me? ¶ Cut me and see! If you can even hit me, that is. ¶ @0080@0025
#0bc0 [15段] D ⟨00090010@01460009⟩ Tell me, Ephraim: do I look like I've grown stronger? ¶ The last time we dueled, I was too weak to test you. ¶ Why, I was so weak, I even lost to Eirika... ¶ ⟨00090011000C0010@0114000C⟩ ...... ¶ ⟨000C001100090010@01460009⟩ I've sacrificed the lives of many good people. ¶ I've committed many unforgivable sins. ¶ The caring heart I once possessed died long ago... ¶ ⟨0002⟩ And I've grown stronger because of it. ¶ I've grown strong enough to defeat even you, Ephraim. ¶ ⟨00090011000C0010@0114000C⟩ ...No, you haven't. You're still no match for me. ¶ You were never one for combat. It's not in you. ¶ You should never have chosen this path. ¶ ⟨000C001100090010@01460009⟩ ...... ¶ ⟨00090011000C0010@0114000C⟩ ...... ¶ Here I come, Lyon.
#0bc1 [4段] D ⟨00090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ Come, and face your death! I'm waiting, you miserable fool. ¶ Your corpse will make a perfect offering in my resurrection! ¶ @0080@0025
#0bc2 [6段] D ⟨00090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ Ha... ¶ Ha ha... ¶ ⟨0002⟩ HAAA HAHAHAHA! ¶ @0080@0025 ¶ ⟨0009⟩ @0080@001D
#0bc3 [2段] D ⟨00090010@01460009⟩ I am the Demon King... ¶ I know nothing of human frailty. I am supreme...
#0bc4 [3段] D ⟨00090010@01460009⟩ Where... ¶ Where did I go wrong... ¶ ⟨0009⟩ @0080@001D
#0bc5 [14段] D ⟨00090010@0102000C0010@0146000C⟩ ...... ¶ ⟨0009⟩ Lyon! ¶ ⟨00090080@000C00080010@0114001C0008⟩ Be careful, Eirika! ¶ ⟨000A⟩ It's all right. He's Lyon. ¶ Lyon... ¶ ⟨0080@0004000C⟩ Ei...Eirika... Is...that you...? ¶ ⟨000A⟩ Yes, Lyon. It's me. ¶ ⟨000C⟩ Eirika... You stopped me, didn't you? I'm glad... ¶ ⟨000A⟩ Lyon... Lyon... ¶ ⟨000C⟩ Listen...Eirika... ¶ I never had the courage to tell you, but... ¶ ⟨0015000C⟩ I've always loved you... ¶ ⟨000C0011000A⟩ ...Lyon... ¶ ⟨0008⟩ ......
#0bc6 [24段] D ⟨00090010@0114000C0010@0146000C⟩ I guess that proves it. ¶ You're too strong, Ephraim... ¶ I've always... admired... ¶ ⟨0009⟩ Lyon! ¶ ⟨0080@0004000C⟩ You know, Ephraim... ¶ I always wanted to be you. ¶ ⟨0015000C⟩ I wanted to be strong and handsome... ¶ With Eirika always at my side... ¶ That's what I wanted to be. ¶ I had... I had nothing... ¶ ⟨0009⟩ Don't be ridiculous, Lyon. ¶ Who was it that taught me history? ¶ Who covered for me when I stumbled? ¶ Didn't you see how I looked up to you? ¶ I admired your compassion, your wisdom, your thoughtfulness... ¶ ⟨000C⟩ Oh, yeah... ¶ That seems so long ago... I did keep you out of trouble, didn't I? ¶ Thanks for remembering. See? You're thoughtful, too... ¶ ⟨0009⟩ Lyon... Wait! Don't close your eyes! ¶ I'm going to save you! I'll find a way! I... ¶ ⟨000C⟩ No, don't... Thanks, anyway. ¶ It was all my fault... Don't look so sad. ¶ ⟨0015000C⟩ C'mon, Ephraim, smile. Like you used to... ¶ ⟨000C00110009⟩ ...Lyon...
#0bc7 [2段] D ⟨00090010@0114000C0010@01020009⟩ What?! This... ¶ ⟨000C⟩ Brother! Lyon's body! It's...
#0bcb [9段] D ⟨000A0010@010200080010@0114001C000A⟩ Is...is that... ¶ ⟨0002⟩ the...Demon King? ¶ ⟨0008⟩ Eirika. ¶ ⟨000A⟩ Brother... ¶ ⟨0008⟩ Don't be afraid, Eirika. ¶ ⟨0002⟩ I'm here. Our friends are here. ¶ We have the Sacred Stone, and we have each other. We will not lose. ¶ We will defeat him. ¶ ⟨000A⟩ You're right, Brother!
#0bcc [9段] D ⟨000A0010@011400080010@0102001C000A⟩ Demon King! You are responsible for all the misery we've seen! ¶ Lyon... My friend... You're the one... ¶ ⟨0008⟩ Brother... ¶ This power...  It's different. ¶ ⟨000A⟩ I know. This power is greater than anything we've ever faced... ¶ But none of that matters. ¶ I've learned so much... My lance is stronger than ever. ¶ That thing deceived and murdered my friend... ¶ ⟨0002⟩ No matter what happens, I'm going to destroy it!
