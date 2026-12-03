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

#092a [6段] D ⟨00090010@016B000C0010@01310009⟩ Commander Breguet, the enemy appears to be fortifying its position in the castle. ¶ ⟨000C⟩ Hmph. ¶ They're tenacious, but they have no hope of stopping our advance. ¶ ⟨0009⟩ What are your orders, sir? ¶ ⟨000C⟩ Ha! Orders? You just stand here and watch. I'll crush them myself! ¶ ⟨0009⟩ As you command, sir.
#092b [1段] D ⟨00090010@01310009⟩ Ha! That's what happens when you face my lance!
#092c [13段] D ⟨000C0010@012C00090010@0131000C0080@000D000B⟩ St-stop right there! ¶ Call off your forces and turn back, or you'll have me to deal with! ¶ ⟨0009⟩ Is that so? And who might you be? ¶ ⟨000B⟩ Who--? I am Tana, Princess of Frelia. ¶ I will not permit you to abuse my country any longer. ¶ ⟨0009⟩ Frelia's royal brat, huh? How convenient... ¶ ⟨000B⟩ Leave this castle immediately. ¶ If you harm me, my father and brother will chase you to the earth's end. ¶ ⟨0009⟩ Yes, I've heard how King Hayden dotes on his precious little daughter. ¶ Let's see how true that is. You'll make us a fine hostage, my dear. ¶ Seize the girl and lock her up! ¶ ⟨000D0010@016B000D⟩ Right away, sir! ¶ ⟨001C000B0080@000D000B⟩ No! Let me go!
#092d [15段] D ⟨000C0010@010200090010@0104000C⟩ Seth, look... ¶ ⟨0009⟩ I see it. It seems like Grado's army has already reached Frelia. ¶ Princess, this place is perilous. ¶ We should bypass Mulan altogether and head straight to the castle. ¶ ⟨000C⟩ But we can't just ignore this... ¶ ⟨0002⟩ You were there when Renais was invaded... You saw what I saw. ¶ You saw how the people suffered  at the hands of Grado's soldiers. ¶ Homes were destroyed, possessions stolen, women kidnapped... ¶ Anyone who resisted was executed without question, without hesitation. ¶ ⟨0009⟩ ... ¶ ⟨000C⟩ Please, Seth. I can't allow that to happen here. ¶ I don't want to see any more people harmed by Grado's atrocities. ¶ ⟨0009⟩ All right, Princess. I understand. Perhaps we can retake Mulan. ¶ But, Princess, you must act with caution. Your people need you, too. ¶ ⟨000C⟩ Of course, Seth. Come on! Let's go!
#092e [2段] D ⟨000C0010@0102000C⟩ Seth. ¶ I need to know what's happening here. I'm going to visit that home.
#092f [1段] D ⟨000C0010@010200090010@01040009⟩ Lady Eirika, what are your orders?
#0930 [3段] D ⟨00090010@01310009⟩ Hm? Is that the princess of Renais? ¶ Ha ha! It really is my lucky day! Fame and fortune ride to meet me! ¶ Move on, you slugs! Bring that girl to me!
#0932 [8段] D ⟨00090010@0106000C0010@0105000C⟩ Thanks, lad. ¶ ⟨0009⟩ Please, sir... ¶ When I was a raw recruit, General Seth taught me something. ¶ He said every soldier can serve a role, even the most inexperienced. ¶ ⟨0002⟩ Wait... ¶ ⟨000C⟩ What is it? ¶ ⟨000C00110009⟩ That knight... Is that General Seth? And his companion... ¶ ⟨0005⟩ must be Lady Eirika!
#0933 [4段] D ⟨00090010@0106000C0010@01050009⟩ Sir Gilliam! Are you all right? ¶ ⟨000C⟩ It's just a scratch. ¶ ⟨0009⟩ Wait! I...I have a vulnerary with me. ¶ Let me give it to you.
#0934 [1段] D ⟨00090010@016B0009⟩ I've found them! Stragglers from Renais! Don't let them get away.
#0935 [1段] D ⟨00090010@01310009⟩ Bah, what a worthless lot of curs I've been assigned!
#0936 [2段] D ⟨00090010@01310009⟩ This...this can't be... ¶ ⟨0005⟩ I...
#0937 [15段] D ⟨00090010@012C000B0010@0105000F0010@0102000B⟩ Princess Tana. ¶ ⟨0009⟩ Sir Gilliam... ¶ I'm sorry. I never meant to cause you such trouble. ¶ ⟨000B⟩ It was no trouble. I live to serve, Princess. ¶ ⟨000F0080@000F000D⟩ Tana! ¶ ⟨0009⟩ ...Eirika?!? ¶ Is that really you? ¶ ⟨000D⟩ Tana, what are you doing, so far from Castle Frelia? ¶ ⟨0009⟩ I heard that Renais had fallen, and I was so worried... ¶ But I'm glad to see that you're safe... ¶ ⟨0002⟩ Wait! Where is Ephraim? Is he well? ¶ ⟨000D⟩ I wish I knew. ¶ ⟨0009⟩ You haven't heard from him? Oh, I  hope he's not been harmed... ¶ Come, we must go to Castle Frelia. My lord father may know something. ¶ ⟨000D⟩ Thank you, Tana.
#0938 [12段] D ⟨000E0010@012C000B0010@0102000E0080@000B0009⟩ Eirika! ¶ ⟨000B⟩ Tana!? What are you doing here? ¶ ⟨0009⟩ I heard that Renais had fallen, and I was so worried... ¶ I'm so happy to see you're safe. ¶ ⟨000D0010@0104000D⟩ And it's our great pleasure to see that you are well yourself, Lady Tana. ¶ ⟨0009⟩ Seth! You're all right! ¶ Wait! Where is Ephraim? Is he well? ¶ ⟨000B⟩ I wish I knew. ¶ ⟨000D⟩ We still have no word of Lord Ephraim. ¶ ⟨0009⟩ You haven't heard from him? Oh, I hope he's not been harmed... ¶ Come, we must go to Castle Frelia. My lord father may know something. ¶ ⟨000B⟩ Thank you, Tana.
#0939 [9段] D ⟨00090010@0106000C0010@01020009⟩ Princess Eirika, it is good to see you're well. ¶ ⟨000C⟩ Franz, you made it through unscathed... ¶ ⟨0009⟩ Y-yes, Your Highness! ¶ I met up with Sir Gilliam of Frelia and explained the situation in Renais. ¶ He told me that Princess Tana was in danger as well, here at Mulan. ¶ We rode as swiftly as we could. ¶ ⟨000C⟩ Tana is here? ¶ Franz, we must hurry! ¶ ⟨0009⟩ Understood!
