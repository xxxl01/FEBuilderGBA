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
```

## 待翻译条目（共 25 条）

#0819 [5段] P After the war, Eirika and Saleh returned to their ¶ respective homes. Eirika visited Caer Pelyn ¶ when she could. Eventually, she left Renais in ¶ the care of her brother and wed Saleh. Their ¶ daughter resembles the legendary Nada Kuya.
#081a [5段] P Following the war, Tana and Eirika remained ¶ the best of friends. They visited one another ¶ when time permitted, and as they grew older, ¶ their children shared a bond of friendship ¶ as close as Eirika and Tana themselves did.
#081b [5段] P After the war, Eirika and Forde returned to ¶ Renais. Eirika spent her days toiling in ¶ the reconstruction of Renais, and he was her ¶ faithful supporter. His portrait of Eirika ¶ captured the smile he had thought lost forever.
#081c [5段] P After the war, Ephraim returned to Renais and ¶ Myrrh to Darkling Woods. They both turned their ¶ attention to their respective duties but never ¶ forgot one another. Though Myrrh never again ¶ left Darkling Woods, Ephraim often visited her.
#081d [5段] P Ephraim and L'Arachel each returned home ¶ after the war, but L'Arachel visited Renais ¶ often. Over time, the two were wed. Their ¶ marriage threw Rausten into turmoil, but ¶ L'Arachel's self-centeredness carried the day.
#081e [5段] P Once Renais was stable again, Ephraim and ¶ Tana were wed. Innes protested vocally, but ¶ when he saw how happy Tana was, he gave the ¶ marriage his blessings. Renais and Frelia ¶ are now bound by blood as well as friendship.
#081f [5段] P Natasha returned to Renais with Seth, where ¶ the two were wed. The reconstruction of Renais ¶ kept them busy, but when all the work was ¶ done, they settled down to live their days ¶ in peace and happiness.
#0820 [5段] P Franz brought Amelia home with him to Renais. ¶ Amelia spent a short time in Renais's army, ¶ but once she and Franz were married, she ¶ retired her commission. The two had a daughter ¶ who grew to be a great knight herself.
#0821 [5段] P Gilliam and Syrene returned to Frelia, where they ¶ were married. All agreed they were a perfect ¶ match, and their union was blessed by the ¶ crown and the order of knights. The two ¶ continued their unwavering service together.
#0822 [5段] P At Innes's request, Vanessa moved into ¶ Castle Frelia where she continued her duties ¶ as a knight of the realm. Thereafter, they ¶ had a child and lived happily with the ¶ blessing of all around them.
#0823 [5段] P Forde's love for Vanessa grew after the war, ¶ and although she loved him as well, she ¶ placed her duty to Frelia first. Undeterred, ¶ Forde moved to Frelia himself. Over time, ¶ the two were wed.
#0824 [5段] P Father and son returned to Ide, where they ¶ toiled together to rebuild their village. ¶ Ross grew to become a greater warrior than ¶ even his father. When he himself had a son, ¶ that child continued his family's legacy.
#0825 [5段] P The childhood friends became lovers first, ¶ then husband and wife. Worried for Neimi's ¶ well-being, Colm gave up his adventurer's ways. ¶ Neimi passed on her grandfather's skill in ¶ archery to her own son and daughter.
#0826 [5段] P Artur and Lute were married upon their return. ¶ Artur handled the housework, but otherwise, ¶ their lives were unchanged. When they had a ¶ son, Lute's interests shifted from studying ¶ Artur to studying her son's baffling habits.
#0827 [5段] P After the war, Kyle and Lute were married in ¶ Renais. Kyle's friends were disturbed by his ¶ choice of brides, but they could not deny ¶ his happiness. Before long, they had a son, ¶ and Kyle dedicated himself to his upbringing.
#0828 [5段] P When Joshua returned to Jehanna, he took ¶ Natasha as his bride and claimed the throne ¶ as its rightful heir. Natasha was the perfect ¶ companion, and together, they carried the ¶ mighty desert nation to great glory.
#0829 [5段] P Sometimes, the greatest friends also differ ¶ greatly in personality. When Kyle and Forde ¶ returned home, they were celebrated in song ¶ and story. They lived their days in happiness, ¶ as dearest friends and toughest rivals.
#082a [5段] P Cormag returned to Grado to assist in the ¶ reconstruction of his country. Shortly ¶ after, he left to wander on his own. Tana ¶ spent years looking for him. In time, she ¶ found him and knighted him in Frelia's service.
#082b [4段] P Stories tell of the sparks that flew between ¶ L'Arachel and Innes when they first met. As ¶ the love between them flourished, so too did ¶ the bond that united their two nations.
#082c [5段] P Gerik and Tethys remained bound to no nation ¶ and beholden to no authority. They bought ¶ themselves a leisurely retirement. Gerik ¶ taught fencing to city youths, and Tethys ¶ found many stages on which to dance.
#082d [5段] P Gerik remained a mercenary, and Marisa ¶ became his company's fencing instructor. ¶ Gerik returned the affection she gave ¶ him, although he was troubled to learn she ¶ was clumsy at everything but fighting.
#082e [5段] P Myrrh returned to Darkling Woods, but at ¶ Saleh's request, she eventually moved to Caer ¶ Pelyn. In time, the townsfolk learned to ¶ treat her not as the Great Dragon but ¶ rather as a normal girl, and she was happy.
#082f [5段] P Master and student returned to Caer Pelyn to ¶ study in peace. Ewan worked hard, and in time, ¶ his power grew to rival Saleh's. As equals, ¶ the two continued their studies together and ¶ expanded their knowledge ever more.
#0830 [5段] P Joshua returned to Jehanna with Marisa, where ¶ she pledged service to the crown and became ¶ the top swordfighter in the land. Joshua still ¶ loved games of chance, but when it came to ¶ Marisa, she was ever the winner.
#0831 [5段] P L'Arachel was, in time, made queen of Rausten, ¶ with Dozla at her side, as always. Later, Dozla ¶ wept like a baby when L'Arachel was wed. His ¶ emotional outburst is remembered as much as, ¶ if not more than, the ceremony itself.
