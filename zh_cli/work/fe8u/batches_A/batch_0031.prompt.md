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

#0b55 [5段] D ⟨000C0010@011400090010@01040009⟩ Ah, here we go. This lance can only be one of the Sacred Twins of Renais. ¶ Please, Prince Ephraim, take this sacred relic and feel its weight. ¶ ⟨000C⟩ So this is one of our Sacred Twin relics, is it? I've never seen them. ¶ Look, there's a name inscribed here. ¶ ⟨0002⟩ Siegmund, the Flame Lance.
#0b56 [5段] D ⟨000C0010@010200090010@01040009⟩ And this blade is sister to the lance, the other Sacred Twin of legend. ¶ Princess Eirika, if you would? ¶ ⟨000C⟩ Of course. ¶ There's a name carved here as well. ¶ ⟨0002⟩ Sieglinde, the Thunder Blade...
#0b57 [8段] D ⟨000C0010@0102000C⟩ These are the ancient weapons of our ancestors--the weapons of heroes. ¶ They were enshrined generations ago, to be used only by the king... ¶ and only in times of dire need. ¶ ⟨0002⟩ Such an awful power they possess, and yet we need them to restore peace. ¶ I've seen enough of the horrors of war, but I can't turn my back on it. ¶ If we merely turn our eyes away, we surrender our world to atrocity. ¶ And so, I must fight. ¶ I'll do whatever I must do to bring back the peace we once knew.
#0b58 [5段] D ⟨000C0010@0114000C⟩ These are the ancient weapons of our forefathers--the weapons of heroes. ¶ They were enshrined generations ago, to be used only by the king... ¶ I don't know if this is a burden I'm capable of bearing... ¶ but I do know that this is no time to curse my fate. ¶ ⟨0002⟩ I will fight. For my father, for my country, and for my people.
#0b59 [15段] D ⟨00090010@0102000B0010@0122000D0010@010F000B⟩ What is happening? Have you found the Sacred Stone? ¶ ⟨0009⟩ Yes. Here it is... ¶ ⟨000B⟩ Wow! It truly is spectacular. ¶ This goes some way to brighten the dark shadows that loom over us. ¶ ⟨000D⟩ Our countries' Sacred Stones have been shattered by Grado's men. ¶ The Stone of Renais is our last remaining weapon. ¶ ⟨000B⟩ No, it's not. You have forgotten the stone of my beloved Rausten. ¶ Remember, there were five Sacred Stones for our five nations. ¶ The Stones of Grado, Frelia, and Jehanna are gone, but hope is not. ¶ We have the Stone of Renais, after all, and that of Rausten is safe. ¶ Our road is clear, my friends. I must guide you to Rausten. ¶ ⟨0009⟩ You're right. L'Arachel, we're counting on you to lead the way. ¶ ⟨000B⟩ Of course. And you will all be welcome to stay in the palace. ¶ And, Eirika, you shall be my guest in my own private quarters! ¶ Let us be on our way.
#0b5a [13段] D ⟨00090010@0114000B0010@0122000D0010@010F000B⟩ What is happening? Have you found the Sacred Stone? ¶ ⟨0009⟩ We found it. Here it is. ¶ ⟨000B⟩ Wow! It truly is spectacular. ¶ This goes some way to brighten the dark shadows that loom over us. ¶ ⟨000D⟩ Our countries' Sacred Stones have been shattered by Grado's men. ¶ The Stone of Renais is our last remaining weapon. ¶ ⟨000B⟩ No, it's not. You have forgotten the Stone of my beloved Rausten. ¶ Remember, there were five Sacred Stones for our five nations. ¶ The Stones of Grado, Frelia, and Jehanna are gone, but hope is not. ¶ We have the Stone of Renais, after all, and that of Rausten is safe. ¶ Our road is clear, my friends. I must guide you to Rausten. ¶ ⟨0009⟩ Lead the way, L'Arachel. ¶ ⟨000B⟩ Of course. And you will all be welcome to stay in the palace.
#0b62 [8段] D ⟨000A0010@011400080010@0102000B0010@0122000D0010@010F001C000A⟩ We have the Stone of Renais. ¶ The final Sacred Stone is in Rausten. ¶ ⟨0008⟩ L'Arachel, can you tell us anything about the Stone of Rausten? ¶ ⟨000B⟩ Naturally! As Rausten's very own princess, I know a thing or two about our stone. ¶ The palace reliquary currently houses our Sacred Stone. ¶ Follow me, and I'll take you there. ¶ ⟨000D⟩ I sent the Frelian army ahead before us. They should be en route to Rausten. ¶ If we hurry, we can join up with them at the banks of the Narube River.
#0b63 [1段] D ⟨000D0010@016F000D⟩ Do not falter! Show them the might of Frelia!
#0b64 [9段] D ⟨00090010@012B000B0010@0162000D0010@0159001C000B⟩ Lady S-Syrene... The enemy is headed this way. ¶ ⟨0009⟩ Are you serious? ¶ Grado's been defeated, and still they fight on? And they're tough. ¶ ⟨000D⟩ You Frelian fools have been wiped out by those guys... ¶ Oh, no... Now we're finished as well. ¶ ⟨0009⟩ Everyone, please remain calm. ¶ If you panic and flee, the enemy will simply surround you. ¶ If you remain here and don't move, I promise to protect you all. ¶ ⟨000B⟩ Lady Syrene...
#0b65 [5段] D ⟨000A0010@011400080010@0102000B0010@0122000D0010@010F001C0008⟩ Brother! Look there! ¶ ⟨000A⟩ A skirmish! ¶ ⟨0080@0004000D⟩ Is that Syrene? ¶ What's going on? We must go to her aid. ¶ ⟨000B⟩ Everyone, hold! Something evil is afoot...
#0b66 [91段] D ⟨000A0010@011400080010@0102000C0010@0146001C000C⟩ ...... ¶ ⟨000A⟩ Lyon! ¶ ⟨000C⟩ Eirika... Ephraim... ¶ ⟨0008⟩ Lyon... Where have you been all this time? ¶ ⟨000A⟩ Eirika, stop! ¶ ⟨0008⟩ Brother? ¶ ⟨000A⟩ Lyon... ¶ We met recently in Grado Keep, right? Do you remember what you told me then? ¶ You told me this was all your doing, that you had started this war. ¶ ⟨000C⟩ What? ¶ Ephraim... Why are you so angry? ¶ We haven't seen each other in so long... What's happened? ¶ ⟨0008⟩ Lyon... ¶ ⟨000A⟩ Wait, Eirika! You said it yourself. ¶ Lyon must be under the control of someone or something else. ¶ ⟨0008⟩ Don't be ridiculous! There must be something wrong with you, Ephraim! ¶ Lyon is one of our dearest and closest friends, remember? ¶ He told me that, no matter what happened, he was still on our side. ¶ Isn't that right, Lyon? ¶ ⟨000C⟩ Yes, Eirika. Of course it is. ¶ So, please, come here... Closer... ¶ ⟨0002⟩ Ah! Gah...ahh... Uuuuhhaaah...ga... ¶ ⟨0008⟩ Lyon?! ¶ @0080@0025 ¶ ⟨000C⟩ Gah...rrrrraaa... ¶ Ev...ahh...evil... ¶ @0080@0025 ¶ ⟨0015000C⟩ Stay...back... Eirika... ¶ ⟨0008⟩ What? ¶ ⟨000C⟩ Get away...from me...quickly... ¶ If you...don't...I will surely... ¶ ...destroy you... ¶ ⟨0008⟩ What? Lyon... ¶ ⟨000C⟩ Flee...qui-quickly... GO! ¶ ⟨0002⟩ Gah...... Aaaaaaarrrrggggghhh! ¶ ⟨0008⟩ Ly-Lyon. Hold on! ¶ What is it? What's happening?! ¶ ⟨000C⟩ ... ... ... ¶ ⟨000C00110015000C0010@014A0080@0004000C⟩ Hi. ¶ It's been a while since I saw you two last, hasn't it? ¶ ⟨0008⟩ Lyon? ¶ Is that really you speaking, Lyon? ¶ ⟨000A⟩ Stay back, Eirika. ¶ Keep your guard up. That's not Lyon. ¶ ⟨0008⟩ Uh... ¶ ⟨000C⟩ I'm not Lyon? That's rich. A masterpiece. ¶ You always thought Lyon was kind, gentle, and weak, didn't you? Admit it. ¶ ⟨000A⟩ No! Lyon, Eirika, and I were friends. ¶ There were things we kept to ourselves, of course, but we shared so much. ¶ And no matter what happened, no matter how much time passed... ¶ We're still friends. ¶ Lyon would never ever betray us. Not in a million years. ¶ ⟨0002⟩ You're not Lyon. ¶ ⟨0080@0004⟩ @0080@0025 ¶ ⟨000C⟩ ...Hmph. ¶ ...Looks like I was wrong to disregard the value of human emotions. ¶ @0080@0025 ¶ ⟨0008⟩ What?! ¶ @0080@0025 ¶ ⟨000C⟩ I've had my fun pretending to be human, but the need for charades has passed. ¶ You are correct. This body no longer belongs to your young Lyon. ¶ I devoured his pathetic heart ages ago. ¶ @0080@0025 ¶ ⟨000A⟩ You monster! Who are you?! ¶ @0080@0025 ¶ ⟨000C⟩ Do you really not know me? What a poorly educated prince. ¶ ⟨0002⟩ Think about it. Remember the legends of your pitiful kind... ¶ What was sealed within the Stone of Grado? What is the name of terror? ¶ @0080@0025 ¶ ⟨0008⟩ No... It can't be! ¶ ⟨0008001100080010@01220008⟩ It's as we feared after all. That can only be... ¶ ⟨0008001100080010@0102000A⟩ The great adversary of antiquity... ¶ The Demon King... ¶ ⟨0080@0004⟩ @0080@0025 ¶ ⟨000C⟩ Heh heh...ha hahahahah! ¶ ⟨0002⟩ Lyon... Lyon... O prince of misery... ¶ Come out. Be not shy... ¶ This body is lost to you... It is mine to compel... ¶ @0080@0025 ¶ ⟨0008⟩ What's going... ¶ @0080@0025 ¶ ⟨000C⟩ Your dreams, Lyon... I am about to make them come true for you. ¶ I am about to crush Prince Ephraim and take Princess Eirika for my own. ¶ Isn't this all that you've ever prayed for, young fool of a prince? ¶ @0080@0025 ¶ ⟨000A⟩ Ah! ¶ @0080@0025 ¶ ⟨000C⟩ Rejoice, Lyon. The time has come... ¶ Ephraim, the man you envy... Eirika, the woman you desire... ¶ I will now grant you all of your darkest wishes! ¶ @0080@0025
#0b68 [7段] D ⟨000C0010@0102000C⟩ Lyon, please! You must stop! ¶ I... I have no wish to fight you! ¶ ⟨000C001100090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ Heh heh... Wretched girl. ¶ Are you listening, Lyon? Is this truly the girl you loved? ¶ Then I will use these hands to tear her limb from limb! ¶ @0080@0025
#0b69 [10段] D ⟨000C0010@0114000C⟩ Where's Lyon? What have you done with our friend?! ¶ ANSWER ME! ¶ ⟨000C001100090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ Heh heh... ¶ What a splendid fool you make. ¶ Shall I dress you in a jester's cap? ¶ Shall we watch you jape in my demons' court? ¶ Lyon is dead. I devoured him. Can you not understand? ¶ @0080@0025 ¶ ⟨00090011000C0010@0114000C⟩ Monster!
#0b6a [7段] D ⟨000C0010@0102000C⟩ Please, Lyon! You must stop! ¶ I...I don't want to fight you! ¶ ⟨000C001100090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ ...... ¶ The cries of children. ¶ Away with you, insects, if you wish not to die. ¶ @0080@0025
#0b6b [9段] D ⟨000C0010@0114000C⟩ Where's Lyon? What have you done with our friend?! ¶ ANSWER ME! ¶ ⟨000C001100090010@014A⟩ @0080@0025 ¶ ⟨0009⟩ ...... ¶ Heh heh... How foolish. The one you seek is already dead. ¶ I have cast him into the abyss from which I crawled. ¶ That weakling is gone. Only the Demon King remains! ¶ @0080@0025 ¶ ⟨00090011000C0010@0114000C⟩ Grr... Monster!
