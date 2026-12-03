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

#0a16 [11段] D ⟨00090010@01400009⟩ Frelia's Sacred Stone has been destroyed. ¶ And yet you still cannot locate the Stone of Renais. ¶ ⟨00150009⟩ Glen. Valter. ¶ Find the children of Renais. ¶ Find them and take from them the bracelets that they wear. ¶ Glen, take Eirika. Valter, take Ephraim. Find them. Conquer them. ¶ ⟨000C0010@014B000C⟩ Yes, Your Majesty... ¶ ⟨000C0011000C0010@0142000C⟩ Ha ha... Eirika, eh? ¶ She's a ripe little peach. ¶ And her brother, Ephraim... He's better prey than I'd imagined. ¶ I can feel my blood rushing at the thought. This might be fun after all.
#0a17 [8段] D ⟨00090010@01400009⟩ Caellach. Riev. ¶ Shatter the remaining Sacred Stones. ¶ Caellach, take Jehanna. Riev, take Rausten. ¶ Go. Crush the Sacred Stones they house. ¶ ⟨000C0010@0148000C⟩ Heh heh heh... As you will. ¶ I'll begin making arrangements for Rausten's downfall immediately... ¶ ⟨000C0011000C0010@0143000C⟩ Bah! Why am I stuck with Jehanna? Accursed ill luck. ¶ I became a mercenary to escape that wretched place, and now I must go back?
#0a18 [6段] D ⟨00090010@0140000C0010@01250009⟩ Duessel. ¶ Go to Frelia. ¶ Take the Frelian army and punish Ephraim. ¶ ⟨0015000C0011000C0010@013F0009⟩ Selena. Remain in the capital. ¶ Soon, I will have new orders for you. ¶ ⟨000C⟩ Yes, sire.
#0a19 [19段] D ⟨000E0010@012C000D0010@0102000E⟩ Eirika! Wait! ¶ ⟨0015000E0080@000B000D0080@000E000C⟩ Tana? What are you doing? ¶ You were supposed to remain in the palace. ¶ ⟨0009⟩ You left so abruptly, without any warning or farewell. ¶ You and Ephraim have only just arrived, and already you leave on another quest? ¶ Well, I'm your friend, Eirika, and I won't let you go into danger without me. ¶ ⟨000C⟩ Does King Hayden know of this? ¶ ⟨0009⟩ No. He'd just say, I forbid you to go on this foolish errand, like always. ¶ But I'm so worried about you. ¶ ⟨000C⟩ Thank you, Tana. ¶ I appreciate your concern, but King Hayden would-- ¶ ⟨0009⟩ You and Ephraim, my father and my brother... ¶ You're all fighting together, fighting for a noble cause. ¶ I cannot be left out. I will not be left out. ¶ Please, Eirika. ¶ ⟨000C⟩ ...Oh... ¶ All right. I never could refuse you anything. ¶ Come on. Let's go, Tana. ¶ ⟨0009⟩ Thank you, Eirika!
#0a1a [12段] D ⟨00090010@0102000C0010@0104000C⟩ Your Highness, we've reached Port Kiris. ¶ If we can find passage across the North Sea, we will reach Rausten in 10 days. ¶ ⟨0009⟩ It smells of the tides... This is a busy place, isn't it? ¶ ⟨000C⟩ It's a trade center. Peoples of all nations pass through here. ¶ Do not become so enthralled with the sights and sounds that you forget your mission. ¶ ⟨0009⟩ I won't. ¶ I'm a mercenary by the name of Erina. ¶ I'm traveling to Rausten to receive a commission. ¶ ⟨000C⟩ Let us look for a ship then, Erina. The docks are this way. ¶ ⟨00090080@000C0080@0004000A⟩ Hm? ¶ ⟨000C⟩ Is something amiss? ¶ ⟨000A⟩ Seth, that woman over there? Is that...
#0a1b [43段] D ⟨000B0010@0122000D0010@0123000B⟩ Oh, these dainty sugar pastries! They're delightfully scrumptious! ¶ Flavorful without being overwhelming, refined without being banal... ¶ ⟨000D⟩ Gwah ha ha! Right you are, Lady L'Arachel! ¶ ⟨000E0010@0102000E0080@000A0008⟩ You look familiar... ¶ ⟨000B⟩ Oh! Aren't you-- ¶ ⟨0008⟩ We've met before, haven't we? ¶ You arrived with your companions when we encountered those creatures... ¶ Your name is L'Arachel, is it not? ¶ ⟨000B⟩ A wonder and pleasure that we should meet again so soon! It is providence! ¶ ⟨000D0011000D0010@0124000D⟩ Bad luck is the only thing the divine has ever provided you! ¶ ⟨000B⟩ Oh, and if you have not yet tried one, these pastries are also divine. ¶ Would you care for one? ¶ ⟨0008⟩ Uh, thank you... ¶ No, wait... That's not why-- ¶ ⟨0080@0004⟩ We're actually on our way to the Theocracy of Rausten. ¶ We're rather in a rush and need to find passage on a ship... ¶ ⟨000B⟩ Oh, dear. I'm afraid you'll find none to assist you. No ships are leaving port. ¶ ⟨0008⟩ Pardon? ¶ ⟨000B⟩ You see, I find myself heading home once more to my beloved Rausten as well! ¶ And actually, I'm quite well known with the powers-that-be here in Port Kiris. ¶ So I ordered them to ready the finest passenger vessel for me. ¶ ⟨0002⟩ But both merchants and passenger ships alike are too frightened to set sail. ¶ It seems a giant ghost ship has been sinking every ship it finds... ¶ Would that I could confront it, I could stop its foul villainy in a moment. ¶ Alas. It's such a shame. ¶ ⟨0008⟩ Yes, yes... Uh... ¶ That is troublesome. Still, I must get to Rausten somehow. ¶ ⟨000B⟩ You needn't worry too much. ¶ After all, if the sea is closed to you, simply follow the overland route! ¶ ⟨0008⟩ The overland route? ¶ I've heard that's a terribly roundabout path to travel. ¶ ⟨000B⟩ Oh, it is, but don't you see? The hardships of the road, they are truly blessings! ¶ They will toughen you and strengthen your resolve when you need to face great evil. ¶ For example, I have been tasked with a great trial in order to better me. ¶ I understand my path, O unknowable forces of providence! ¶ I, your faithful servant L'Arachel, shall overcome! With faith and divine strength! ¶ ⟨000D⟩ Now, listen, L'Arachel! You might be thrilled about going the long way, but-- ¶ ⟨000B⟩ Come now, we're leaving. Dozla? Rennac? ¶ Don't fall behind! ¶ ⟨000B0011000B0010@0123000B⟩ Gwah ha ha! Wait for us, Lady L'Arachel! ¶ Come on, Rennac! We run 'til we drop! ¶ The first one to collapse from exhaustion is the winner! ¶ ⟨000B0011000D⟩ Help... Why is this happening to me?
#0a1c [7段] D ⟨00090010@0104000D0010@0102000D0080@000E000C⟩ ...Uh, Seth? ¶ Isn't Rausten in the other direction? Aren't they heading toward Frelia? ¶ ⟨0009⟩ ...It's nothing you need concern yourself with, milady. ¶ ⟨00150009⟩ Our only concern now is to decide our next course of action. ¶ An overland journey would be very long. ¶ However, it seems that may be our only choice at the moment... ¶ ⟨000C⟩ I agree. Whatever shall we do...
#0a1d [6段] D ⟨000D0010@0102000B0010@010400090010@01390009⟩ ...You're Eirika, the princess of Renais, ain't ya? ¶ ⟨000D⟩ What? ¶ ⟨000B⟩ Dastard! Away with you! ¶ ⟨0009⟩ No need to get personal! ¶ You know, there's a pretty price on your pretty head. ¶ Sorry, but I need that gold.
#0a1e [15段] D ⟨000C0010@011900090010@016B0009⟩ Attention! ¶ Carcino's mercenaries will arrest the princess of Renais shortly. ¶ Our duty here is nearly ended, and I expect no further hostilities. ¶ If you must fight, however, remember that the whole empire fights with you! ¶ ⟨000C⟩ Um, Commander? ¶ What should I do? ¶ ⟨0009⟩ Who are you? ¶ ⟨000C⟩ Sir! I'm Amelia of Silva, sir! ¶ I'm new. I was only assigned to your command today. I wanted to fight for the empire! ¶ ⟨0009⟩ I don't need your life story, fool! Recruits are in front! Grab a lance and move! ¶ ⟨000C⟩ Sir, yes sir! ¶ ⟨0002⟩ This lance... Stab the enemy. ¶ I'm not afraid... ¶ I'm a citizen of Grado. It's my duty to fight. ¶ And I'll fight my best!
#0a1f [8段] D ⟨000C0010@011900090010@016B0009⟩ Hrm... This battle isn't going well at all. ¶ Stinking mercenaries! All a bunch of worthless slugs. ¶ I could smash the whole lot of 'em if I had the time, but... ¶ I've got to follow orders. That's the lot of a soldier, ain't it? ¶ Let's move out, troops! We're returning to the capital! ¶ ⟨00090011000C⟩ What? ¶ Are we really supposed to leave with the enemy right there? ¶ Well...at least that means the fighting is finally over.
#0a20 [2段] D ⟨00090010@01390009⟩ Blast! This ain't right! These guys are too tough... ¶ 5,000 gold ain't nearly enough for this!
#0a21 [1段] D ⟨00090010@01390009⟩ Th-that stinkin' Pablo... He...lied to me...
#0a22 [7段] D ⟨00090010@0104000C0010@01020009⟩ Your Highness, are you well? ¶ ⟨000C⟩ Yes, I believe so... ¶ ⟨0015000C⟩ Who are these men? ¶ They don't appear to be Grado Imperial troops. ¶ ⟨0009⟩ Judging by their crude swordplay, I'd say they're mercenaries. ¶ We can expect more of them in the area, too, I think. ¶ Wait here.
#0a23 [15段] D ⟨00090010@0104000C0010@016D000C⟩ W-wait! I give up! ¶ I don't want to fight anymore! We were just doing a job. ¶ ⟨0009⟩ Who hired you? ¶ ⟨000C⟩ I may be nothing but a hired blade, but I have my honor. I won't say a word. ¶ ⟨00090080@000C000A⟩ I admire your professionalism. I guess we have no use for you. ¶ ⟨000C0080@000F000D⟩ No, wait! I'll talk! Carcino! ¶ It was Pablo of the Carcino Council of Elders! ¶ ⟨000A⟩ Councilman Pablo? ¶ ⟨001C00080010@01020008⟩ That doesn't make sense! ¶ Carcino and Frelia are allies. Why would they target me? ¶ ⟨000D⟩ I don't know... ¶ Could be they've decided Grado's going to win. They want to be on the winning side. ¶ Some of the others opposed Pablo, but I heard he had 'em all silenced but quick. ¶ That's all I know, I swear it. ¶ ⟨000A⟩ I believe you. Go.
#0a24 [7段] D ⟨00090010@0102000C0010@0104000C⟩ We were careless. We should have seen this coming. ¶ Carcino's a young and ambitious nation ruled by power-hungry merchants. ¶ And Grado grows more powerful with every passing day. ¶ So it's no surprise Carcino's merchant lords would throw in with Grado now. ¶ ⟨0009⟩ Wait! Prince Innes... ¶ Prince Innes was to pass through Carcino on his way to Jehanna... ¶ If Carcino has betrayed us, then he ran headlong into enemy territory...
