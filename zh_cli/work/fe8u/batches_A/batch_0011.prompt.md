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

#0a05 [18段] D ⟨00080010@0102000A0010@0104000C0010@0144000C⟩ Princess Eirika. And... is that you, Seth? ¶ ⟨000A⟩ Sir Orson... ¶ Why are you here? You should be with Prince Ephraim. ¶ ⟨000A00110008001100080010@0104000A0010@0102000A⟩ Are you all right, Orson? ¶ If you're here, my brother must be here as well, right? ¶ ⟨000C⟩ Yes... ¶ Prince Ephraim and I were both captured by Grado forces and held here as prisoners. ¶ I just managed to escape my cell... A chance to escape-- ¶ It's what I had prayed for... ¶ ⟨000A⟩ Orson...are you well? ¶ Your face is so pale. Grado's men, don't tell me they've-- ¶ ⟨000C⟩ No... It's nothing. ¶ But Lord Ephraim... I cannot say whether he's still unharmed. ¶ ⟨000A⟩ What!? Where is he? Where is my brother? ¶ ⟨000C⟩ If he lives still, he will be in one of the deeper cells, where I was held. ¶ Head down this corridor to the dungeons. Quickly, before reinforcements arrive. ¶ ⟨000A⟩ Thank you... ¶ ⟨001C0008⟩ ......
#0a06 [4段] D ⟨00090010@015D000C0010@FFFF0009⟩ Tirado's the new master of Castle Renvall. ¶ He's supposed to be an adjutant to General Valter of Grado. ¶ Who knows, though... Rumors say he's been plotting behind Valter's back. ¶ You should watch where you step.
#0a07 [4段] D ⟨00090010@015F000C0010@FFFF0009⟩ Prince Ephraim? Well, gracious me... I haven't heard anything about him. ¶ But now that you mention it, there was a big commotion a few days back. ¶ I guess the soldiers were chasing somebody, but... ¶ Well, I was so tired, I fell asleep and missed the whole thing.
#0a08 [53段] D ⟨000B0010@010200090010@01440009⟩ This way, Princess Eirika. ¶ Prince Ephraim is being kept in a cell back here. ¶ ⟨000B⟩ Very well, let's go. ¶ ⟨000D0010@0104000D⟩ ...Sir Orson. ¶ How long ago were you taken prisoner? ¶ ⟨0009⟩ Some two weeks past. Prince Ephraim and I were forced to surrender. ¶ We've been held captive here in this dungeon since that black day. ¶ ⟨000D⟩ Did you gain any news from your captors during that time? ¶ ⟨0009⟩ Unfortunately, no. Not a word... ¶ Our daily meal was brought to us by servants from the neighboring village. ¶ They were instructed not to speak to us, and we heard nothing of the war. ¶ Tell me, Seth. How fares Renais? ¶ ⟨000D⟩ ...Renais has fallen. King Fado... The king is dead. ¶ ⟨0009⟩ Dead... My king... ¶ My apologies, Princess Eirika. I have served you poorly... ¶ ⟨000B⟩ You're not to blame, Sir Orson. ¶ We must look to the future, not find fault in the past. ¶ The Grado army pursues me in  hopes of acquiring my bracelet. ¶ My brother wears this bracelet's twin, and he is in danger, too. ¶ ⟨0009⟩ Bracelet? ¶ Ah, I remember... Prince Ephraim still wears the bracelet. ¶ And Grado is after them? ¶ If that's the case, Princess... ¶ Perhaps you should entrust the bracelets to someone else. ¶ ⟨000B⟩ Perhaps, but... ¶ ⟨0009⟩ Give them to me or to Seth. Let someone you trust guard them. ¶ If the empire desires your bracelet, you are in danger as long as you hold it. ¶ For your own safety, Your Highness, please. What say you? ¶ We must not allow the Sacred Stone of Renais to be taken. ¶ ⟨000B⟩ Everything you say is true and sensible, yet... ¶ ⟨0080@0004000D0011000B0011000D0010@0102000B0010@0104000B⟩ ...Sir Orson. ¶ I am sorry for this, but please give me your weapons. ¶ ⟨000D⟩ Seth? ¶ ⟨0009⟩ What are you talking about, Seth? ¶ Can't you see I'm unarmed? Do you think they allow prisoners weapons? ¶ What kind of injury have you taken that you suggest such foolishness? ¶ ⟨000B⟩ If I am mistaken, then I will give you all due apologies. ¶ However, there are questions I have that I cannot answer. Too many questions. ¶ ⟨0002⟩ Why did no enemy reinforcements come from the castle during our battle outside? ¶ Why would you escape your cell and yet leave Prince Ephraim in chains? ¶ How do you know of the tie between the bracelets and the Sacred Stone? ¶ ⟨0009⟩ Seth, there is some misunderstanding here. I... ¶ ⟨000B⟩ And why... ¶ Why do you conceal a blade within your doublet? ¶ ⟨000D⟩ ...What? ¶ ⟨0009⟩ ...Very well. ¶ You haven't changed a bit, Seth. ¶ If only Eirika had been alone. You, however, simply will not be deceived. ¶ ⟨000D⟩ Orson! What is the-- ¶ ⟨000B⟩ Orson. Why did you betray Renais? ¶ ⟨0009⟩ My fondest wish will be granted... ¶ To spend the rest of my days in the embrace of my loving wife once more... ¶ ⟨000D⟩ What are you saying?
#0a09 [2段] D ⟨00090010@0138000C0010@01440009⟩ That's enough. You've done well, Orson. ¶ I'll take over now. You may return to your beloved wife.
#0a0b [1段] D ⟨00090010@01380009⟩ All soldiers to arms! Kill the princess! Take her bracelet!
#0a0c [4段] D ⟨000C0010@010200090010@01040009⟩ Princess Eirika, we have to get away from this place! ¶ ⟨000C⟩ But how? The bridge is gone! ¶ ⟨0009⟩ Blast! ¶ ⟨000C⟩ Oh, Brother... I'm so sorry. I...
#0a0d [17段] D ⟨00090010@01140009⟩ Eirika! ¶ ⟨000D0010@0118000D⟩ Prince Ephraim, I hear sounds from the east corridor. Sounds like fighting. ¶ ⟨000B0010@0116000B⟩ Do you think it could be General Seth and Princess Eirika? ¶ ⟨0009⟩ We have two goals here, men: save Eirika and vanquish the enemy. ¶ Kyle. Forde. Are you ready? ¶ ⟨000D⟩ Yes, Your Highness. ¶ ⟨000B⟩ As always. ¶ ⟨000D⟩ Lord Ephraim, we should join forces with Princess Eirika first. ¶ We should be able to reach them by way of the eastern corridor. ¶ ⟨000B⟩ Come now, Kyle. ¶ That seems like a lot of trouble when we could just crush Grado between us. ¶ ⟨000D⟩ A lot of trouble? Forde, you're as insolent as you are careless! ¶ If anything were to happen to Princess Eirika, we Knights of Renais would... ¶ ⟨000B⟩ Fine, fine. I see where you stand. Calm down, before you boil over. ¶ Prince Ephraim will decide. How shall we proceed, Your Highness? ¶ ⟨000D⟩ We await your command, Prince Ephraim. ¶ ⟨0009⟩ Both of you, follow me!
#0a0e [2段] D ⟨00090010@01380009⟩ Hmm... My men were unable to finish the job, were they? ¶ It falls on me to show you my own special brand of power.
#0a0f [3段] D ⟨00090010@01380009⟩ Very...impressive... However... ¶ I expect you'll wish you'd died here on my steel. ¶ Lord Valter is...not nearly as merciful as I...
#0a10 [19段] D ⟨000A0010@0114000E0010@0126000D0010@0102000B0010@0104001C000D⟩ Brother... ¶ ⟨000A⟩ I worried you, didn't I, Eirika? ¶ And you as well, General? ¶ ⟨000B⟩ Not at all. We're happy you're safe. ¶ But tell me, Prince, do you know of Orson's treachery against you and all of Renais? ¶ ⟨000A⟩ Yes, though I learned of it all too late, after we'd been trapped at Renvall. ¶ I still find it difficult to believe that after all his years of service to Renais... ¶ I am morally responsible for his plight. ¶ ⟨000D⟩ Ephraim... ¶ ⟨000E0080@000A0008⟩ ...Ephraim. ¶ ⟨000A⟩ What is it, Myrrh? ¶ ⟨0008⟩ Something's coming... It's drawing near. ¶ Dark...big...and great in number. ¶ ⟨000A⟩ I understand. It looks like we should get out of here. ¶ ⟨000D⟩ Um, Brother? This girl... ¶ Her hair is indigo... Where did... ¶ ⟨000A⟩ Ah, that's a long story. For now, we must move. ¶ Suffice to say Emperor Vigarde has enlisted some...otherworldly powers. ¶ ⟨0002⟩ We must warn everyone of the danger.
#0a11 [13段] D ⟨000C0010@010200090010@01140009⟩ Eirika, are you well? ¶ ⟨000C⟩ Brother!? Is it really-- ¶ You're alive! You're alive! ¶ ⟨0009⟩ Well, of course I am. ¶ After we escaped Renvall, I thought I'd strike a blow against the emperor himself. ¶ When I heard that you'd been waylaid by the enemy, however, I turned back to find you. ¶ Looks like my timing was impeccable. ¶ ⟨000C⟩ I'm so sorry. The irony is that I was trying to rescue you. ¶ All I did was interfere with your plans... ¶ ⟨0009⟩ What are you talking about? You came to help me, didn't you? ¶ Your efforts alone are enough to inspire me. ¶ Come on, Eirika! The enemy awaits! ¶ ⟨000C⟩ All right!
#0a12 [8段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim. ¶ ⟨0009⟩ General Seth! You're safe! ¶ ⟨000C⟩ Princess Eirika is safe as well. ¶ I'm afraid I have much news to relate to you. ¶ That will have to wait, though. For now, we must cut our way out of here. ¶ ⟨0009⟩ Yes. Let's conclude our business here before we talk of other matters. ¶ Come on! ¶ ⟨000C⟩ Yes, sire!
#0a13 [11段] D ⟨00090010@0104000C0010@0118000C⟩ General Seth! ¶ ⟨0009⟩ Well met, Kyle. ¶ I never thought for a moment that you could be bested easily. ¶ ⟨000C⟩ No, sir! And I never doubted that I would see you again. ¶ ⟨0009⟩ Kyle. About Orson... ¶ ⟨000C⟩ We heard it all. ¶ Unbelievable, isn't it? But facts are facts. ¶ ⟨0009⟩ Yes. If Orson can turn his back on Renais... ¶ We remaining knights will have to work all the harder to prove ourselves! ¶ Let's go, Kyle. ¶ ⟨000C⟩ Yes, sir!
#0a14 [13段] D ⟨00090010@0116000C0010@0106000C⟩ Brother! ¶ ⟨0009⟩ Ha! Franz! How've you been? ¶ ⟨000C⟩ I should ask you! ¶ We'd heard you were captured by Grado's men. I was worried. ¶ ⟨0009⟩ Worried? I ride with Prince Ephraim, little brother. ¶ Death will have a tough time catching anyone who rides with our prince! ¶ But it's not like we've avoided trouble altogether, that's for sure. ¶ Hm? Say, have you grown taller on me? ¶ ⟨000C⟩ I have. I've also finished my training. I'm now a sworn Knight of Renais. ¶ You just watch--I'm going to be on par with General Seth one day! ¶ ⟨0009⟩ You want to be like the general, eh? ¶ ...What about me? ¶ ⟨000C⟩ Oh, I... I still want to be like you, too, Brother!
