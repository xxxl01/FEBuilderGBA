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

#0a64 [9段] D ⟨00090010@0121000C0010@010200090080@000B0009⟩ Ah, hello! ¶ ⟨000C⟩ Ewan! How wonderful. So you're safe, are you? ¶ ⟨0009⟩ Yep. I took care of a whole mess of those things. ¶ More of 'em might show up at any time, so I'll just follow you to the village. ¶ That's all right, isn't it? ¶ ⟨000C⟩ I guess so... ¶ It's probably safer than leaving you here by yourself. ¶ Let's stick together, Ewan. ¶ ⟨00090080@000B0009⟩ Wahoo!
#0a65 [13段] D ⟨00090010@0121000C0010@0120000C⟩ Ewan... You're safe. ¶ ⟨00090080@000B0009⟩ Oh, Teacher! It's you! ¶ You probably had to fight a ton of creatures to get here! ¶ You're the best! I hope I can study with you forever. ¶ ⟨000C⟩ I've told you before... My mission is my life. ¶ If you wish to learn magic, you'd be better served by another. ¶ ⟨0009⟩ No way. I wanna be just like you. Why would I go study somewhere else? ¶ Wait... You've gotta go out on a mission again, don't you! ¶ Take me with you! I've practiced a lot. I can already use all the magic you taught me! ¶ ⟨000C⟩ ...... ¶ Well, you seem quite adamant. All right. You may accompany me. ¶ I think being with me might be safer than remaining on your own. ¶ ⟨00090080@000B0009⟩ Yahoo!
#0a66 [12段] D ⟨00090010@0121000C0010@011C0009⟩ Oh, Sister! ¶ ⟨000C⟩ Ewan! ¶ Are you all right? ¶ ⟨0009⟩ Yeah. ¶ I tried to fight those monsters. ¶ And you know what? I killed four of 'em! With my magic! ¶ That's pretty good, huh? ¶ ⟨000C⟩ What am I going to do with you? ¶ Anyway, it's not safe here. Come with me, Ewan. ¶ ⟨00090080@000B0009⟩ ...... ¶ You-you don't believe me... ¶ You watch and see. I'll show you how far I've come!
#0a67 [3段] D ⟨00090010@0121000C0010@FFFF0009⟩ You were one of the people with my teacher, weren't you? ¶ You think I can fight at your side? I can use the magic my teacher taught me. ¶ Well, what do you say?
#0a68 [21段] D ⟨00090010@0113000C0010@01420009⟩ My brother is...dead? ¶ That can't be! That's impossible! ¶ ⟨000C⟩ There's no mistake. Look for yourself. ¶ I've brought his corpse with me. That's him right over there, isn't it? ¶ ⟨0009⟩ No... ¶ Brother... ¶ ⟨000C⟩ Not a pretty sight, eh? You'll be hard pressed to ready that for a proper burial. ¶ But listen, Cormag. There's no reason for you to grieve. ¶ After all, who better than you to replace your brother in His Majesty's service? ¶ Picture it: General Cormag, the new and improved Sunstone, eh? ¶ ⟨0009⟩ Who did this... ¶ Who is responsible? Who!? ¶ ⟨000C⟩ Glen's last orders were to find and subdue Eirika. ¶ 'Tis a pity I was delayed. I arrived to witness the final blow myself. ¶ I watched Eirika run her blade right through his chest and then flee. ¶ ⟨0009⟩ Eirika?! ¶ Where is she now? ¶ ⟨000C⟩ Hm? What would you do if I told you? Without orders from His Majesty... ¶ ⟨0009⟩ ANSWER ME! ¶ ⟨000C⟩ ...In the eastern mountains of Carcino. ¶ The forests are thick in that region. It won't be easy finding her, but...
#0a69 [4段] D ⟨00090010@01420009⟩ Gone already? ¶ I've sent a gift your way, Eirika, but I trust you can handle it. ¶ You're my girl after all. I need you to be strong for me... ¶ ⟨0002⟩ Heh heh... Ha ha ha ha ha!
#0a6a [27段] D ⟨000B0010@0102000D0010@010F000E0010@0169000E0080@000B001C0009⟩ Messenger! Messenger! ¶ I bring word from Frelia! ¶ ⟨000D⟩ Go on. What news do you bring? ¶ ⟨0009⟩ Prince Innes! You're alive and well! ¶ ⟨0002⟩ When the reinforcements rode into Carcino, you were nowhere to be seen... ¶ We thought perhaps the enemy forces had reached you and... ¶ It's good to see you well, milord. ¶ ⟨000D⟩ I'm sorry to have troubled you. ¶ But remember, the duty I bear is a harsh master. It will not let me die easily. ¶ ⟨0009⟩ Of course. Prince Innes... ¶ ⟨000D⟩ Yes, what word do you bring of Frelia? Speak! ¶ ⟨0009⟩ Yes, Your Highness! ¶ Frelia has invaded Carcino and engaged the traitor Pablo's mercenary army. ¶ With aid from Elder Klimt, we are crushing the foe where we find them. ¶ Pablo's faction is retreating ever southward, toward Jehanna... ¶ ⟨000D⟩ Towards Jehanna? ¶ They must be planning to join with the Grado forces there. ¶ ⟨000B⟩ Pardon me, but I must know... ¶ Do you have word of my brother? ¶ ⟨0009⟩ Yes. ¶ Prince Ephraim has forced the surrender of Grado's fortress at Rigwald. ¶ He is now marching onward toward the imperial capital. ¶ ⟨000B⟩ Toward the capital... ¶ ⟨000D⟩ That fool... Emperor Vigarde himself and his imperial guard are in the capital. ¶ It's too strong a force... Even for Ephraim. ¶ ⟨000B⟩ No... I believe in my brother. ¶ I know he fights still. This bracelet tells me so.
#0a6c [23段] D ⟨00090010@013B000C0010@0143000C⟩ They should be arriving anytime now. Are you ready, Aias? ¶ ⟨0009⟩ Mm. Everything's in place. ¶ This Princess Eirika supposedly defeated General Glen. ¶ I wonder... If it's true, then she's a foe to be reckoned with, and no doubt. ¶ Still, there's no reason to worry. I can best her. I know it. ¶ ⟨000C⟩ You'll take her, I've no fear. ¶ We fought as mercenaries together, and I know what you're capable of. ¶ I could search the continent over and not find a man to match your skills. ¶ ⟨0009⟩ I'm honored to hear you say that. ¶ But I've no interest in the titles and trappings of Grado's Imperial Army. ¶ ⟨000C⟩ Don't say that. You're glad you came with me, right? ¶ You know we were both sick to death of living like desert rats. ¶ I'm going to be a king one day. This war is just the beginning. ¶ ⟨0009⟩ Ah... It starts again. ¶ ⟨000C⟩ Word has it that the Knights of Rausten are riding from the north. They're mine. ¶ I can trust this mess to your capable hands, can't I, Aias? ¶ ⟨0009⟩ You remember what they called me when we were mercenaries, don't you? ¶ I was never once wounded on the field of battle. Not once... ¶ My skill is not garish and loud like yours, but I've never known defeat. ¶ ⟨000C⟩ Yes, that is true. ¶ I'm depending on you, Aias. ¶ ⟨000C00110009⟩ ...... ¶ ⟨0002⟩ All units prepare for battle.
#0a6d [7段] D ⟨000C0010@0104000A0010@010200080010@0122001C000C⟩ Princess Eirika. The enemy is arrayed before us. ¶ We've word that Pablo's mercenary army is closing in from the rear. ¶ You must be cautious. ¶ ⟨0008⟩ All we have to do is hold them off until the Knights of Rausten arrive. ¶ If we can do that, victory is as good as ours. ¶ Let's get started, shall we, Eirika? ¶ ⟨000A⟩ Indeed!
#0a6e [7段] D ⟨00090010@013A000F0010@016D000F0080@000F000D⟩ Elder Pablo, there's fighting ahead. ¶ ⟨0009⟩ Grr...I've misread the situation. ¶ I can't believe I've been forced out of Carcino. ¶ It's those accursed Frelian knights riding down on us from the north. ¶ If things don't change quickly, I'll be forced to appeal to Grado for aid. ¶ ⟨0002⟩ We must prove ourselves worthy allies of Grado. We must have them in our debt! ¶ First, I'll use my magic to bury those enemies in the distance.
#0a6f [2段] D ⟨00090010@01130009⟩ Where is she? Where is she!? ¶ ⟨0002⟩ I will avenge my brother!
#0a70 [4段] D ⟨00090010@013B0009⟩ Ah... So here you are. The princess Eirika. ¶ ⟨00090011000C0010@0102000C⟩ Who? ¶ ⟨000C001100090010@013B0009⟩ You're not at all what I had expected... ¶ I would test the arm that bested Glen.
#0a71 [2段] D ⟨00090010@013B0009⟩ It's not over yet. Victory still hangs in the balance. ¶ The key is defeating the enemy commander, but...
#0a72 [4段] D ⟨00090010@013B0009⟩ Very...impressive. ¶ You've pierced the battle formations I'd perfected... ¶ No one's ever done that. ¶ Renais's tactician has earned my highest regard.
#0a73 [3段] D ⟨00090010@013A0009⟩ Grrr... I've got more money than you've ever seen. ¶ What say you? ¶ Join me, and take a seat of power at my side.
