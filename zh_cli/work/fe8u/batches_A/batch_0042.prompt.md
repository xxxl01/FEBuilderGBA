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

#0c0a [4段] D ⟨000C0010@0143000C⟩ Hah! So this hunk of rock is a Sacred Stone, eh? ¶ So much fuss over something as fragile as this. ¶ Watch. It crumbles so easily. ¶ Do we gain anything by this? Not that I care, but...
#0c0b [7段] D ⟨00090010@016F0009⟩ Black-hearted...fool... What have...you...done? ¶ Without the stone's...protection... the horrors...will spread... ¶ ⟨000C0010@0143000C⟩ Huh? What's this? Still breathing, are you? ¶ Come. If you've any last words, I'll hear them, fool of Frelia. ¶ ⟨0009⟩ You...monster... ¶ ⟨000C⟩ You waste your last words on insults? And feeble ones, at that... ¶ ⟨0002⟩ Hardly the right note to enter the eternal on, wouldn't you say? Well then, die.
#0c0d [29段] D ⟨00090010@01520009⟩ How could this happen... ¶ How could I have allowed our Sacred Stone to be destroyed? ¶ ⟨0002⟩ Dark energies from the empire's capital... Evil monstrosities roaming our lands... ¶ Vigarde's mad invasion... And now this, the destruction of our sacred talisman. ¶ ⟨0002⟩ And we have no idea of Grado's goals. We are in dark times once again. ¶ But even so, we cannot sit here, wringing our hands. ¶ ⟨00150009⟩ First, we must warn the nations that house the remaining Sacred Stones. ¶ If Vigarde seeks to destroy the Stones, they are all in grave danger. ¶ Jehanna and Rausten must be warned. ¶ The nations must join together to fight our common foe. ¶ ⟨000C0010@0102000C⟩ Do you think they will believe us? ¶ ⟨0009⟩ Hm... ¶ It is a difficult tale to believe, I must agree. ¶ ⟨000C0011000C0010@010F000C⟩ I will go, Father. ¶ ⟨0009⟩ Innes? ¶ ⟨000C⟩ A direct visit from the Prince of Frelia is not something they can ignore. ¶ I will travel to Jehanna, where I will forge an alliance with her queen. ¶ If our Sacred Stone has been destroyed, then Frelia could be in greater danger. ¶ Father, I cannot let you leave the nation in such a time of crisis. ¶ It is imperative that I be the one to go. ¶ ⟨0009⟩ Hmmm... ¶ ⟨000C0011000C0010@0102000C⟩ And I will head for Rausten. ¶ ⟨0009001100090010@01140009⟩ Eirika? ¶ You know I can't let you put yourself in such danger. ¶ ⟨000C⟩ Rest easy, dear brother. ¶ I will journey to Rausten by ship across the North Sea. There will be no danger. ¶ ⟨0015000C⟩ And I have made a vow. ¶ I will fight as you have until the day Renais is liberated. ¶ ⟨0009⟩ ...I understand.
#0c0e [18段] D ⟨00090010@0152000C0010@0114000C⟩ King Hayden, I will take troops and march on the imperial capital from the west. ¶ ⟨0009⟩ The west?! Are you saying you will begin an assault on Grado from here? ¶ ⟨000C⟩ If we can take Grado Keep, the war will be over. The Sacred Stones will be safe. ¶ If we start here and press forward with all our might... ¶ ⟨0009⟩ And once you reach the capital? Vigarde's generals will be there waiting for you. ¶ ⟨000C⟩ If they oppose us, we will fight. ¶ ⟨0009⟩ ...You've got your father's foolhardy courage, don't you? ¶ ⟨00150009⟩ ...Very well. I entrust all our hope to you three. ¶ ⟨0002⟩ Innes, you will go to Jehanna, ¶ Eirika to Rausten, ¶ and Ephraim the imperial capital. ¶ Funding you will have, but of soldiers, we have few to spare. ¶ For each of you, a difficult road awaits. ¶ ⟨000C⟩ If any of us meets with defeat, the battle will turn to Grado's favor. ¶ There must be no errors. We must not fail. ¶ ⟨000C0011000C0010@010F000C⟩ Where I command, there are no mistakes. ¶ ⟨000C0011000C0010@0102000C⟩ I have no doubts. I'll succeed, I swear it. ¶ Come, it is time to go!
#0c0f [19段] D ⟨00090010@0102000C0010@01140009⟩ Farewell, Brother. I will return. ¶ ⟨000C⟩ Mm... ¶ ⟨0015000C⟩ To be honest, I still do not want you to go. ¶ I would rather you wait here for my return. ¶ ⟨0009⟩ Please, Ephraim... ¶ I will be fine. There's no need for you to worry. ¶ Mine is the easiest task,  and I'll be in no danger. ¶ ⟨00150009⟩ I'm far more worried about your mission. ¶ Challenging the might of an empire with a handful of men? ¶ ⟨000C⟩ What's this now? Have you lost your faith in me? ¶ ⟨0009⟩ No, of course not. ¶ I know your true strength, Ephraim. No one can defeat you. ¶ ⟨000C⟩ Ha ha! Hearing you say that fills me with confidence. ¶ ⟨0015000C⟩ I think I know my own limitations. ¶ I won't overextend my reach. I can't die and leave you on your own, can I? ¶ ⟨0009⟩ Ephraim... ¶ ⟨000C⟩ Let us both survive to be reunited. ¶ Give me your word, Eirika. ¶ ⟨0009⟩ You have it, Brother.
#0c11 [20段] D ⟨000C0010@0118000C⟩ Princess Eirika! ¶ Are you ready to depart? ¶ ⟨00090010@01020009⟩ I am, Kyle. ¶ I'm on my way to Rausten. ¶ I ask that you serve my brother well. ¶ ⟨000C⟩ Actually, milady, there's been a change of plans. I will be riding with you. ¶ ⟨0009⟩ What? But... ¶ ⟨000C⟩ Prince Ephraim rides with Frelia's finest at his back. ¶ I've been ordered to stay with you and keep you safe. ¶ ⟨0009⟩ No, my brother is the one riding into combat. His road is far more perilous. ¶ I will go and speak to him... ¶ ⟨000C⟩ Lady Eirika. ¶ Prince Ephraim said he is not concerned for his own safety. ¶ I am not merely following orders. I believe his words. I believe him. ¶ ⟨0009⟩ ...Kyle. ¶ ⟨0002⟩ I understand. Then I will believe as well. ¶ Kyle, you are my brother's most brave and trusted companion. ¶ I would be honored to have you ride at my side. ¶ ⟨000C⟩ The honor is mine. ¶ We ride for Renais and for Princess Eirika!
#0c12 [23段] D ⟨000C0010@0116000C⟩ Oh, Lady Eirika. Are you ready to depart? ¶ ⟨00090010@01020009⟩ I am, Forde. ¶ I'm on my way to Rausten. ¶ I ask that you serve my brother well. ¶ ⟨000C⟩ Actually, there's been a slight change of plans. ¶ I believe I will ride with you, milady. ¶ ⟨0009⟩ What? But... ¶ ⟨000C⟩ My apologies, but this was a personal order from the prince himself. ¶ He said, I don't need you loafing around here. Go keep Eirika safe. ¶ Since when is battling all of Grado loafing about? Honestly! ¶ ⟨0009⟩ You're right! My brother's mission is far more dangerous than mine. ¶ I will go and speak with him... ¶ ⟨000C⟩ There's no cause for worry, Lady Eirika. ¶ We know firsthand of the prince's tenacity. ¶ No matter how close death comes, the Pale Horse will not catch him. ¶ And while it's not the same as having me with him, he does ride with Frelia's army. ¶ ⟨0009⟩ ...Forde. ¶ ⟨0002⟩ I understand...and I will believe in him as you do. ¶ Forde, you are my brother's brave and trusted companion. ¶ I would be honored to have you ride at my side. ¶ ⟨000C⟩ Let's just take things nice and slow. ¶ When the time comes, I will be there to handle things. ¶ ⟨0009⟩ Of course. I'm depending on you, Forde.
#0c13 [22段] D ⟨000C0010@0104000C⟩ Prince Ephraim. ¶ ⟨00090010@01140009⟩ Is that you, Seth? I'm almost ready to depart. ¶ I'm leaving Eirika in your care. ¶ ⟨000C⟩ Actually, milord... ¶ We have the honor of riding with you. ¶ ⟨0009⟩ What? ¶ What about Eirika? ¶ ⟨000C⟩ The princess informs me that she will be accompanied by a Frelian escort. ¶ She tells me she does not need a large retinue on such a small ship. ¶ ⟨0009⟩ I understand, but we must be prepared for anything. ¶ I will be fine, Seth. Please go and attend Eirika. ¶ ⟨000C⟩ Lord Ephraim, this is Lady Eirika's wish. ¶ She implored us to lend our blades to you on the front lines... ¶ She spoke to each of us individually. She knelt before us and beseeched us to go. ¶ Her sincerity, her concern... We could not help but be moved by her plea. ¶ ⟨0009⟩ Oh, Eirika... ¶ Very well. You will all come with me. ¶ But steel yourselves. This will not be an easy journey. ¶ I want only volunteers who are unafraid of meeting death. ¶ ⟨000C⟩ I'll let the others know. ¶ I must tell you, milord--they are already preparing to depart. ¶ They know the risks they are taking, and not a one will be deterred.
#0c19 [5段] D ⟨00090010@01220009⟩ It is time for me to be on my way, my friends. ¶ As the princess of Rausten, I still have many duties to perform. ¶ ⟨00150009⟩ Oh, Princess Eirika... ¶ If it please you, I would be ever so delighted if you joined my tea club. ¶ I insist that you come. Oh, say you will, won't you?
#0c1a [4段] D ⟨00090010@012A0009⟩ I've much to do here in Jehanna. ¶ I'll start with what can be done and keep going from there. ¶ First, I must talk to Mother. ¶ She should know that we've won, so that she can rest easily.
#0c1b [5段] D ⟨00090010@01260009⟩ Lady Eirika... ¶ I must return to Caer Pelyn and meet with the grand elder. ¶ I'm sure she is most worried as well. ¶ But I was wondering... ¶ May I come to visit you from time to time?
#0c1c [4段] D ⟨00090010@010F0009⟩ We of Frelia will do what we can to aid in the restoration of Renais. ¶ If you have need of our assistance, you have but to ask. ¶ I seldom trust people who act from purely altruistic motives... ¶ But I'll grant you that friendships are a worthy exception to my distrust.
#0c1d [25段] D ⟨00080010@0102000D0010@01140008⟩ We've finally made it home, haven't we? ¶ ⟨000D⟩ Aaah. ¶ You must be exhausted after the journey. Shall we rest, Eirika? ¶ ⟨0008⟩ That would be nice... ¶ But first we must seal this away... ¶ ⟨00150008⟩ This stone banished the Demon King. ¶ With such power... ¶ Do you suppose we could bring back Father and Lyon... ¶ That everyone who died in this dreadful war could be-- ¶ ⟨000D0080@000E000C⟩ Eirika. ¶ ⟨00080080@000B0009⟩ I know, I know. Such things would be-- I cannot wish for such things. ¶ No matter how it hurts, or rather because it hurts, we must learn to accept sorrow. ¶ We must take it into our hearts and tame our grief... ¶ ⟨000C⟩ Eirika... ¶ ⟨0015000C⟩ Tell me, Sister... ¶ If Lyon were here with us, what do you think he would want? ¶ ⟨0009⟩ What he would want? ¶ ⟨000C⟩ Yes. You see, I think I know. It was the reason for his studies. ¶ It's why he wanted to know about the Sacred Stones--or rather the Fire Emblem. ¶ Let's take Lyon's dreams and fulfill them in his stead. ¶ We can do that, can't we? Without relying on any mystic power? ¶ ⟨0009⟩ You're right, Brother, we can. ¶ Let us fulfill his dreams. ¶ As Lyon wanted, as we all want... ¶ ⟨0002⟩ So we may live in peace and joy.
#0c1e [6段] D ⟨00090010@01220009⟩ Ephraim... ¶ It is time I must be going. ¶ I am still princess of Rausten, after all. There is much to which I must attend. ¶ Renais and Rausten are far apart, but that distance can be managed somehow. ¶ If you and I were to be betrothed, that is... ¶ I wonder if I appear too forward... No, how silly of me!
#0c1f [5段] D ⟨00090010@01260009⟩ Ephraim... ¶ I must return to Darkling Woods. ¶ With my father gone, much responsibility falls on my shoulders. ¶ Yet I would ask... ¶ May I come and visit you from time to time?
