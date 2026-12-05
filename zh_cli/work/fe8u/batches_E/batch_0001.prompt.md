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

1. 先顺读同一条的所有片段，弄清人物在命令、求助、质问还是安抚。保留事件、立场、称谓和语气。在每个 `¶` 片段内按中文语序组织句子，可以重排短句、把被动句改成主动句，省略上下文已经交代的主语。源文的断行无需照搬。
2. 对白要能顺口念出来。危急时先说动作和结果，长句拆成短句。上级发令简洁，下属回话看场合保留敬称，熟人之间少用书面套话。避免逐字搬运英语里的代词、连接词、口头禅和重复称呼。禁止给所有人物统一加古风词、语气词或现代网络用语。
3. 按中文语气决定标点。普通陈述用句号，发问用问号，呼喊或强烈情绪才用叹号。句中只有确实停顿、迟疑或话未说完才用 `……`，被打断时可用 `——`。`？！` 留给明确的惊问。吞吐优先用短停顿表达，避免照抄 `W-wait` 一类连字符。标点用中文形式，中文标点前后不加西文空格。
4. 术语、人名、按键和指令按术语表统一。术语表缺项时，在回复末尾用 `# 新词: 英文=中文; 英文=中文` 提交候选。数字保留阿拉伯数字。
5. 对话和旁白写到意思完整为止。菜单和按钮使用短标签，通常 2–6 字。系统提示交代结果，教程先说按键或操作，再交代效果。
6. 如果条目附有 `现译`，逐段核对原文后通读一次，重点改生硬句式、机械停顿、连用标点和口吻问题。现译顺口且准确的片段可以原样交回。交回该条完整内容和原来的片段数。

对白示例（格式以正式输出为准）

| 场景 | 初稿 | 润色 |
|---|---|---|
| 哨兵急报 | 指挥官！我需要告知您，他们正在向大门发起进攻！ | 长官！他们攻到大门了！ |
| 同伴追问 | 等、等等！你打算独自一个人进去吗？！ | 等等。你要一个人进去？ |
| 安抚伤员 | 你必须相信我，我会让你安全地离开这里…… | 放心，我带你出去。 |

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

## 待翻译条目（共 40 条）

#0800 [4段] P Marisa became battalion leader for an ¶ elite mercenary force. Many men sought ¶ to challenge her to a duel, and none ¶ of them stood up to her blade.
#0801 [1段] P Saleh, the Well of Wisdom
#0802 [5段] P Saleh returned to Caer Pelyn, where he ¶ remained a faithful servant of the Manakete. ¶ His days were not spent in isolation, though. ¶ Many of the friends he met during the War of ¶ the Stones came to visit his village.
#0803 [1段] P Ewan, Enthusiastic Student
#0804 [5段] P Ewan continued his studies, modeling ¶ his life after the teachings of Saleh. ¶ Eventually, his education branched off into ¶ different paths. His insatiable curiosity ¶ led him on a trip to explore the world.
#0805 [1段] P L'Arachel, Queen of Light
#0806 [5段] P She succeeded her uncle as ruler of the ¶ Rausten Theocracy several years after ¶ the war ended. She never lost her...unique ¶ perspective on life. She spent much of her ¶ rule visiting the neighboring countries.
#0807 [1段] P Dozla of the Steady Axe
#0808 [4段] P As L'Arachel rose to become queen, he ¶ remained by her side. Watching L'Arachel ¶ grow to become the queen she was destined to ¶ be was Dozla's greatest joy in life.
#0809 [1段] P Rennac, Rich “Merchant”
#080a [5段] P L'Arachel summoned Rennac back to Rausten, ¶ and he was forced to return. He was never ¶ able to escape his service to the self- ¶ centered princess who became queen. ¶ Admittedly, he didn't try very hard.
#080b [1段] P Duessel, Obsidian General
#080c [5段] P Following the war, Duessel returned to Grado, ¶ where he was instrumental in its rebuilding. ¶ He spent his remaining years watching over ¶ Grado and sharing his wisdom with other ¶ nations as an expert combat instructor.
#080d [1段] P Myrrh, the Great Dragon
#080e [5段] P After bidding her farewells to Ephraim, ¶ she returned to Darkling Woods. She lived ¶ a long and full life, served by the people ¶ of Caer Pelyn and comforted by the memories ¶ of her dear friends.
#080f [1段] P Knoll, Watcher of Darkness
#0810 [5段] P Knoll returned to Grado, where he dedicated ¶ himself to rebuilding it and fulfilling ¶ Lyon's vision. When the country was restored ¶ to its former glory, he disappeared without ¶ a trace, never to be seen again.
#0811 [1段] P Joshua, the Tempest King
#0812 [5段] P Joshua returned to Jehanna and ruled over ¶ it as king. His skills as a leader had ¶ grown great, and Jehanna flourished as ¶ never before. He never outgrew his love ¶ of travel and games of chance.
#0813 [1段] P Graceful Syrene
#0814 [4段] P Syrene continued as commander of Frelia's ¶ pegasus knights. Her grace and beauty in ¶ flight were the subject of many songs ¶ and paintings, and her popularity soared.
#0815 [1段] P Tana, Winged Queen
#0816 [3段] P Tana lived happily in the prosperous post- ¶ war Frelia. She flew to Renais often to ¶ visit her dear friend Eirika.
#0817 [5段] P Busy days awaited Eirika and Ephraim as they ¶ struggled to rebuild Renais. Their work gave ¶ new hope to those ravaged by the war, and ¶ with Eirika's constant help, Ephraim grew to ¶ be a trusted and honorable king.
#0818 [5段] P Upon their return to Renais, Eirika and Seth ¶ were wed, with the blessings of Ephraim and all ¶ of the Knights of Renais. The tale of the love ¶ that grew between a princess and her loyal ¶ knight became a beloved romance in Renais.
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
