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

#0a93 [10段] D ⟨000B0010@0102000D0010@012A00090010@016A0009⟩ Fire! ¶ Fires have broken out all through the hall! ¶ ⟨000D⟩ What? ¶ ⟨0009⟩ The curtains were soaked in oil, with torches set about the hall. It's a trap! ¶ Someone did this during all the fighting. ¶ You must flee! Quickly, before the flames engulf us all! ¶ ⟨0009001100150080@000400090010@01040009⟩ Princess Eirika. We must evacuate... ¶ ⟨000B⟩ I know. Joshua, we must go. Now. ¶ ⟨000D⟩ No... ¶ Mother... Forgive me.
#0a94 [35段] D ⟨000E0010@010200080010@010F000D0010@0104000B0010@0157001C0008⟩ Queen Ismaire! ¶ Is she... ¶ ⟨000D⟩ We're too late. ¶ Her injuries are... She will not last much longer. ¶ ⟨0080@0004000B⟩ ...Jo...Joshua... ¶ ⟨0002⟩ ...Joshua... ¶ ⟨000E0080@000C000A⟩ Queen Ismaire! ¶ ⟨000B⟩ @0080@001E ¶ ⟨000B⟩ Oh, Joshua... Where is that...child... ¶ ⟨000A⟩ Queen Ismaire... ¶ ⟨000B⟩ Missing...as always... ¶ Of course... Would that he were here. ¶ Who are...? ¶ ⟨000A⟩ Eirika... Princess Eirika of Renais. ¶ ⟨000B⟩ You must listen... ¶ ⟨0002⟩ The Stone of Jehanna has... been destroyed. ¶ The one who tempted Carlyle has crushed it... ¶ ⟨000A⟩ Jehanna's Sacred Stone, too? ¶ ⟨000B⟩ The dark stone... Carried a dark stone... ¶ It is...the origin of all this... ¶ It should not exist... ¶ ⟨000A⟩ A dark...stone? ¶ ⟨000B⟩ Princess Renais... Eirika... ¶ I have something... Something you need take... ¶ ⟨000A⟩ This... ¶ ⟨000B⟩ It's one of the Sacred Twin relics, unique to House Jehanna... ¶ He who would rule our land must possess it... ¶ I've watched over it since my husband passed away. ¶ I've kept it safe, waited for the day I could give it to Joshua... ¶ But...now... I... ¶ ⟨000A⟩ Queen Ismaire! ¶ ⟨000B⟩ Joshua... ¶ My...dear, sweet child... ¶ ⟨000B⟩ @0080@001D ¶ ⟨000B0011000A⟩ Queen...Ismaire...
#0a95 [8段] D ⟨000C0010@010200090010@016A0009⟩ Fire! ¶ Fires have broken out all through the hall! ¶ ⟨000C⟩ What?! ¶ ⟨0009⟩ The curtains were soaked in oil, with torches set about the hall. It's a trap! ¶ Someone did this during all the fighting. ¶ You must flee! Quickly, before the flames engulf us all! ¶ ⟨0009001100150080@000400090010@01040009⟩ Princess Eirika. We must evacuate... ¶ ⟨000C⟩ I understand. Come on, everyone! Let's go!
#0a96 [27段] D ⟨000B0010@0102000B⟩ Is everyone well? Did anyone get left behind? ¶ ⟨000A0010@0122000A⟩ We all made it. It's so smoky that it's hard to tell, but we're here. ¶ What a cowardly act, setting fire to the palace hall. ¶ But we've escaped without injury. The enemy's trap has failed. ¶ ⟨000D0010@010F000D⟩ ...No, it hasn't. ¶ Assemble the troops now. The enemy is coming. ¶ ⟨000A⟩ What did you say? ¶ ⟨000D⟩ This is the reason for the fire. To drive us from the palace. ¶ They'll be attacking soon. No other plan makes sense. ¶ ⟨000A⟩ How is it that you know that? ¶ ⟨00080010@0104001C0008⟩ Princess Eirika. ¶ ⟨0002⟩ I've just received word that Grado reinforcements are headed this way. ¶ ⟨0002⟩ There are two armies, led by Generals Valter and Caellach. ¶ ⟨000B⟩ No! ¶ ⟨000D⟩ Two armies... ¶ They're willing to send so many here and leave the capital defenseless? ¶ ⟨000A⟩ Why does everyone seem so distraught? It matters not who stands in our path. ¶ We shall smite them all with the power of righteousness! ¶ ⟨0008⟩ Princess Eirika... It's going to be very difficult for us to continue. ¶ One of Grado's generals alone is more than a match for us. ¶ Compound that with the exhaustion of our troops, and I'm not sure we can-- ¶ ⟨000D⟩ Bah... ¶ With Jehanna Hall in flames, we've no place to hole up and dig in for a siege. ¶ We have to retreat. We have to win ourselves time to form a plan. ¶ Grado sent two generals... What could be happening in their capital? ¶ And what of Ephraim? Is he still alive? ¶ ⟨000B⟩ ...Brother...
#0a97 [24段] D ⟨00090010@0124000C0010@0122000C⟩ Aha! ¶ So this is where you've wandered off to, Rennac! ¶ ⟨0009⟩ Princess L'Arachel? Uh-oh, um... ¶ ⟨000C0080@000E000C⟩ Come with me. ¶ ⟨0009⟩ Wait... Hold on now. Go with you where? ¶ Look, I'm sorry, but I've been hired by the Grado Empire, and... ¶ Hello! I'm talking to you! ¶ ⟨000C⟩ Rennac, whatever is the matter? ¶ I promise to listen to your story later, but now, we must be going! ¶ ⟨0009⟩ No, I'm no servant, like that kook Dozla. I'm a mercenary. ¶ I escorted you to Renais like I was hired to do, didn't I? ¶ You have no right to drag me across creation without any pay whatsoever! ¶ ⟨000C⟩ Is this about wages? I believe you've received ample compensation. ¶ ⟨00090080@000B0009⟩ Ample?! Do you even know what that word means? ¶ You're the princess of Rausten! I thought working for you would pay well. ¶ Yet your purse strings are knotted tight, and I've almost been killed so many-- ¶ ⟨000C⟩ The joy that comes from doing good is not something that can be purchased. ¶ There. All better? Let's go. ¶ ⟨000C00110009⟩ NO! I said I don't want to! ¶ Riding about with you is-- ¶ ⟨0005⟩ ...And there she goes. ¶ Oh... By the Stones, why did I ever take that job in the first place? ¶ ⟨000F0010@0122000F⟩ We must hurry, Rennac. ¶ ⟨0009⟩ Right, right. I'm coming...
#0a98 [18段] D ⟨00090010@0124000C0010@01020009⟩ Hey, that's a comely lass. Think I'll have a few words... ¶ ⟨0005⟩ Wait. ¶ Er, haven't I met you before? ¶ ⟨000C⟩ You... ¶ You were traveling with L'Arachel before, weren't you? ¶ ⟨0009⟩ Oh, yeah... Renais... ¶ I've got to get-- ¶ ⟨000C⟩ L'Arachel is traveling with us. ¶ Shall I let her know you're here? ¶ ⟨0009⟩ Uh, no! Wait a moment! You... You don't have to bother her. ¶ Actually I wanted to ask you something. How would you like to hire me? ¶ The name's Rennac. I'm a world-class thief, and proud of it. A man of many talents. ¶ Lockpicks are for amateurs. I can pick chests and doors with my bare hands. ¶ And I'm better with a blade than most swordsmen. ¶ ⟨000C⟩ Uh... ¶ ⟨0009⟩ I'm a useful fellow to have around. And cheap, too! Only 9,980 gold! ¶ Well, what do you think? ¶ ⟨000C⟩ 9,980 gold?
#0a99 [2段] D ⟨00090010@0124000C0010@01020009⟩ Oh, you again. ¶ How about it? Do you have 9,980 gold?
#0a9a [4段] D ⟨000C⟩ I'm afraid I only have... ¶ ⟨0009⟩ Oh, oh... I see. ¶ That's a bit surprising. I didn't figure you for having money problems. ¶ Such is life, eh? Come back and see me when you've raised the gold.
#0a9b [1段] D ⟨000C⟩ Should I hire him?
#0a9c [7段] D ⟨000C⟩ Fine. I'll pay the 9,980 gold. ¶ ⟨0009⟩ Very good! You know a bargain when you see one, don't you? ¶ Not at all like a certain pious princess I know. ¶ ⟨000C⟩ Were you speaking of L'Arachel? ¶ ⟨0009⟩ Uh, no... Idle chitchat about that lass is bound to land me in hot water. ¶ Right, then! You're my new boss. ¶ Point out any doors or chests, and get out of my way!
#0a9d [4段] D ⟨000C⟩ After a moment's thought... ¶ There's no way you can be worth that much gold. Never mind. ¶ ⟨0009⟩ Oh, no? What a shame. It's your loss. Truly, it is. ¶ Give a holler if you change your mind.
#0a9e [11段] D ⟨00090010@01400009⟩ The Stone of Frelia has already been taken care of... ¶ How is it the Stone of Renais continues to elude us? ¶ ⟨00150009⟩ Glen. Valter. ¶ Find the children of Renais. ¶ Find them and take from them the bracelets that they wear. ¶ Glen, take Eirika. Valter, take Ephraim. Find them. Conquer them. ¶ ⟨000C0010@014B000C⟩ Yes, Your Majesty... ¶ ⟨000C0011000C0010@0142000C⟩ Ha ha... Eirika, eh? ¶ She's a ripe little peach. ¶ And her brother, Ephraim... He's better prey than I'd imagined. ¶ I can feel my blood rushing at the thought. This might be fun after all.
#0a9f [8段] D ⟨00090010@01400009⟩ Caellach. Riev. ¶ Shatter the remaining Sacred Stones. ¶ Caellach, take Jehanna. Riev, take Rausten. ¶ Go. Crush the Sacred Stones they house. ¶ ⟨000C0010@0148000C⟩ Heh heh heh... As you will. ¶ I'll begin making arrangements for Rausten's downfall immediately... ¶ ⟨000C0011000C0010@0143000C⟩ Bah! Why am I stuck with Jehanna? Accursed ill luck. ¶ I became a mercenary to escape that wretched place, and now I must go back?
#0aa0 [13段] D ⟨00090010@01400009⟩ Duessel. ¶ Go to Frelia. ¶ Punish the Frelian army and their commander, Ephraim. ¶ ⟨000C0010@0125000C⟩ Begging your pardon, Your Majesty... ¶ Now that you've conquered Renais, what are your plans for her citizens? ¶ The country is in ruins. Thieves and bandits swagger about as if-- ¶ ⟨0009⟩ Leave them... ¶ ⟨0015000C0080@000D000B⟩ But, sire... ¶ ⟨000D0010@013F000D⟩ Sir Duessel. The emperor has spoken. Please... ¶ ⟨000B⟩ ...... ¶ ⟨000B00110009⟩ Selena. Remain here in the capital. ¶ We shall have new orders for you shortly. ¶ ⟨000D⟩ Understood.
#0aa1 [25段] D ⟨000D0010@0146000B0010@014000090010@0125001C0009⟩ Please, Your Majesty! ¶ Grant me the privilege of a single question. ¶ ⟨000B⟩ ...... ...You vex us. ¶ ⟨0009⟩ Your Majesty, you know that I will gladly lay down my life for an honorable cause! ¶ But these orders--and all of our recent actions--they are not just! ¶ If I saw any way in which this invasion protected Grado, I would hold my tongue. ¶ But now, Renais is left ungoverned to drown in chaos, and we gain nothing! ¶ Why do you wage this war? What is it you hope to achieve? ¶ You've sent our men to fight and die for nothing! This isn't war--it's murder! ¶ ⟨000B⟩ ...Duessel. ¶ This decision is ours to make. ¶ You have no voice in these matters. ¶ ⟨0009⟩ Punish me if you must, Your Majesty, but I implore you! ¶ Please rethink this!! If this continues, Grado will-- ¶ ⟨000B⟩ Duessel. ¶ Go to Frelia. ¶ Crush the Frelian army and he who leads them, Prince Ephraim. ¶ ⟨0009⟩ Your Majesty! ¶ ⟨000B⟩ Have you gone deaf? ¶ ⟨0002⟩ Duessel. ¶ Go to Frelia. ¶ Crush the Frelian army and he who leads them, Prince Ephraim. ¶ ⟨0009⟩ ...... ¶ Yes, Your Majesty. ¶ ⟨00090011000D⟩ ......
