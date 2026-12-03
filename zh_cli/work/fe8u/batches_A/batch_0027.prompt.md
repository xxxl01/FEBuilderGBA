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

#0b0a [6段] D ⟨000A0010@0150000C0010@012F000C⟩ Prince Lyon! What's happened? ¶ Prince... ¶ ⟨000A⟩ Oh, hello, it's you... What was your name again? ¶ Ah, yes. Knoll. You're one of my researchers. ¶ ⟨0002⟩ I've glad tidings for you. My father is back. ¶ ⟨000C⟩ The emperor?
#0b0c [5段] D ⟨000A0010@014F000A⟩ @0080@001E ¶ ⟨00080010@0150000C0010@012F001C000C⟩ P-Prince Lyon! The Sacred Stone... What have you done? ¶ ⟨0008⟩ They are all in the way. The Sacred Stones, I mean. ¶ Four more remain, and they must all be destroyed. ¶ ⟨00150008⟩ The only stone we need now is this Dark Stone of mine.
#0b0d [14段] D ⟨00090010@0129000C0010@0114000C⟩ ...... ¶ ⟨0009⟩ After that... ¶ His Majesty ordered the invasion of Renais, as Prince Lyon asked him to. ¶ ⟨0002⟩ Father MacGregor grew concerned with Prince Lyon's health. ¶ He tried several times to dissuade him from his path. ¶ Prince Lyon executed him personally. ¶ ⟨0002⟩ I, too, was branded a traitor and arrested. My execution was scheduled for tomorrow. ¶ ⟨000C⟩ Lyon... ¶ Where is he now? ¶ ⟨0009⟩ Would that I knew. ¶ Prince Lyon frightens me now. ¶ He is...transformed... ¶ ⟨000C⟩ He's... ¶ ⟨0002⟩ Lyon is my friend.
#0b0e [14段] D ⟨00090010@01290009⟩ This way, Prince Ephraim. ¶ I believe it's here... ¶ ⟨000C0010@0114000C⟩ What is it? What is this place? ¶ ⟨0009⟩ This is the former resting place of the Stone of Grado, the Fire Emblem. ¶ We've kept the Sacred Twins of Grado here as well. ¶ If we're still lucky, they may still be here. ¶ ⟨000C⟩ The Sacred Twins... ¶ Those are the ancient weapons once wielded by the founders of our nations. ¶ Let's see if I remember my studies... ¶ Emperor Grado's were the magic tome Gleipnir and Garm, the black axe. ¶ ⟨0009⟩ That is correct. You know your history well. ¶ ⟨000C⟩ Yeah, it's something I learned long ago from Lyon. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Well, let's see if they're still here, shall we?
#0b0f [12段] D ⟨000A0010@0104000A⟩ Prince Ephraim. ¶ Here... I've found the Sacred Twin relics. ¶ ⟨000C0010@0114000C⟩ And here they are... ¶ Yet I don't understand. ¶ The Sacred Stone was destroyed, but these were left untouched? ¶ Why? ¶ ⟨00080010@01290008⟩ I know not... ¶ Perhaps... No, never mind. It's an idle thought. ¶ ⟨0002⟩ Prince Ephraim, please take these relics with you. ¶ ⟨000C⟩ Is that all right? ¶ ⟨0008⟩ Yes. I want you to have them. And maybe... ¶ Maybe someone else wanted you to have them as well.
#0b10 [17段] D ⟨000C0010@011400090010@01690009⟩ Prince Ephraim! ¶ ⟨000C⟩ You've come at a good time, soldier. I want you to take a message to Frelia. ¶ Actually... ¶ ⟨00090080@000B0009⟩ We've received dire news from Jehanna! ¶ It's about Princess Eirika and Prince Innes... ¶ They're under attack by Grado forces led by Tiger Eye and Moonstone. ¶ ⟨000C0080@000D000B⟩ Eirika... ¶ ⟨000D0010@0104001C000D⟩ Caellach Tiger Eye and Valter Moonstone... ¶ They're supposed to be the most powerful of Grado's imperial generals. ¶ For them to have abandoned the capital and lead the battle into Jehanna... ¶ ⟨0009⟩ The Knights of Rausten have ridden to the eastern front to aid Frelia, but ¶ the enemy attacks have been brutal. I fear for their survival. ¶ ⟨000B⟩ We march for Jehanna immediately! We will rescue Eirika. ¶ ⟨0009⟩ B-but even if we leave now, we will not make it in time... ¶ ⟨000B⟩ We'll make it. Rest easy on that. ¶ ⟨0002⟩ Eirika is my sister. That one will never lay down her blade. ¶ And I am Eirika's brother. There is no way I'll let my sister die!
#0b11 [20段] D ⟨00090010@0124000C0010@0114000C⟩ You there, hold. ¶ ⟨0009⟩ Huh? ¶ ⟨0005⟩ ...You're a man. Sorry, pal, but I'm not interested in men. ¶ ⟨000C⟩ What are you doing here in the castle? ¶ You seem to be weighed down a bit. Helping yourself to the treasure? ¶ ⟨0009⟩ Ha! I've no idea what you're talking about. ¶ ⟨0002⟩ Now, wait a minute... ¶ You couldn't be... Aren't you Prince Ephraim?!? ¶ ⟨000C⟩ Hm? I'm Ephraim, but... ¶ ⟨0009⟩ I-I thought so. You're the one they call the Beast of Renais... ¶ I've heard tales of how you've looted and pillaged your way across the land... ¶ ⟨000C⟩ What? ¶ ⟨0009⟩ H-hold on! Calm down! You won't get any treasure by killing me. ¶ If you want these goods, it'll cost you. 10,000 gold. ¶ ⟨000C⟩ 10,000 gold? ¶ ⟨0009⟩ Yeah... Is that too high? ¶ Fine, then you get my sword as well. I'll join your army. ¶ So that's me and the treasure for only 9,980 gold! What do you say? ¶ ⟨000C⟩ You know, I have no idea how I got pulled into this conversation. ¶ 9,980 gold, eh?
#0b12 [2段] D ⟨00090010@0124000C0010@01140009⟩ What? You again? ¶ How about it? Gathered up 9,980 gold yet?
#0b14 [1段] D ⟨000C⟩ I haven't decided yet...
#0b15 [9段] D ⟨000C⟩ Here's 9,980 gold. Is this sufficient? ¶ ⟨0009⟩ Huh? ¶ M-may I really take it? ¶ ⟨000C⟩ Sorry? ¶ ⟨0005⟩ You set the price yourself, didn't you? ¶ Now that I've hired you, I intend to get my money's worth. ¶ ⟨0009⟩ You...aren't going to stab me once I've taken your money, are you? ¶ Once the fighting's all done, you won't burn me at the stake or anything? ¶ ⟨000C⟩ ...What rumors are these people spreading about me?
#0b17 [22段] D ⟨00090010@0102000C0010@0104000C⟩ Princess Eirika, are you well? ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Princess Eirika! ¶ ⟨0009⟩ ...Oh...Seth? ¶ ⟨000C⟩ Yes, it's me. ¶ Please, you must rest. If we continue like this, you'll... ¶ ⟨0009⟩ No...it's all right. We're all suffering... ¶ We're still completely surrounded by Grado's armies... ¶ We may all die at any moment... I can't lose focus now. ¶ Has anything changed? ¶ ⟨000C⟩ Unfortunately, no. On every front, our forces meet with defeat upon defeat. ¶ Rausten's knights are scattered and worn, and the enemy is closing in around them. ¶ And this accursed sand... ¶ Most of the units can't get proper footing and are being slowed down. ¶ Mounted units are having the worst time, as their movement is severely limited. ¶ Princess Eirika... ¶ ⟨0006⟩ I ask that you leave for safety. ¶ We'll use flying units and magic users to hold the foe here. ¶ ⟨0009⟩ No. I will not retreat. ¶ If I give up now... My brother would not forgive me. ¶ I'm the princess of Renais. I will fight, either to victory or to death. ¶ ⟨00150009⟩ Brother, I...
#0b19 [17段] D ⟨00090010@01140009⟩ There's Jehanna Hall... It's nothing but a ruin now. ¶ Blast! I don't know what's happened, but... ¶ I'd better get to Eirika and the others as soon as possible. ¶ ⟨000C0010@0104000C⟩ I've discovered which of Grado's generals lead the forces surrounding the hall. ¶ Valter the Moonstone and Caellach the Tiger Eye. ¶ Two of the strongest of the empire's generals, with near-peerless forces. ¶ Above all else, we must rescue Princess Eirika, and yet... ¶ If you fall, Prince Ephraim, we're all finished. And this accursed sand... ¶ Most of the units can't get proper footing and are being slowed down. ¶ Mounted units are having the worst time, as their movement is severely limited. ¶ Some of us can move better than others, though... ¶ A combination of magic wielders and sky riders should give us some advantage. ¶ Whatever we do, we must move cautiously. ¶ ⟨0009⟩ I understand. This is just like the battle for Renvall. ¶ We either rescue Eirika or defeat all the enemy troops. ¶ If we accomplish either goal, victory is ours. ¶ ⟨0002⟩ Let's move!
#0b1a [32段] D ⟨00090010@0146000C0010@01430009⟩ How goes it, Caellach? ¶ ⟨000C⟩ Ah, Prince Lyon. ¶ Thank you, Your Highness, for gracing me with...your royal...er... ¶ ⟨0009⟩ You can stop. There's no need for you to put on airs. ¶ You were made general for your military prowess, not your flowery speech. ¶ ⟨000C⟩ And an honor it is. ¶ You know, Prince Lyon, you've got a lot of nerve. ¶ You've really worked over your dear friend the princess of Renais. Are you satisfied? ¶ ⟨0009⟩ Is there some reason you ask? ¶ ⟨000C⟩ No, not really. ¶ I just wanted to see how you'd react. That's all. ¶ ⟨0009⟩ She... Eirika has always been a very important person in my life. ¶ Both she and her brother have been friends of mine for a long time. ¶ Tell me, Caellach, do you have any friends to speak of? ¶ ⟨000C⟩ Huh? Yeah, I got one. ¶ An old mercenary I fought with, went by the name of Joshua. ¶ He was a fool and a scoundrel, but now that he's gone, I miss the lad. ¶ I don't know where he's at or what he's doing, but... ¶ ⟨0009⟩ Do you miss that life? Do you ever want to be a mercenary again, to see him? ¶ ⟨000C⟩ Nope. The time we worked together was fun and all, but... No. ¶ I don't want to end up another no-name mercenary lying dead in a ditch. ¶ I'd rather serve the Grado Empire and make a name for myself. ¶ I'm going to see how far my axe will take me. And then, one day... ¶ ⟨0009⟩ One day, you'll kill me and be emperor in my stead. Is that it? ¶ ⟨000C⟩ Uh... That's... ¶ ⟨0009⟩ It's all right. Think whatever you like if it helps you do your duty. ¶ As long as you do what I assign you to do, I'm happy. ¶ But for now, I'm going. You know what you need to do. ¶ ⟨000C⟩ Yep, leave it to me. ¶ I am General Caellach, the Tiger Eye of the Grado Imperial Army, after all! ¶ Once my prey is within my reach, I never let it escape. ¶ Too bad for the princess, but they've no chance at winning. None at all.
#0b1c [12段] D ⟨00090010@01020009⟩ Prince Innes... And Saleh. ¶ I'm sorry. I'm absolutely powerless here... ¶ ⟨000B0010@010F000B⟩ Eirika, you have nothing to apologize for. We're not defeated yet. ¶ Jehanna Hall has fallen, that much is true. ¶ But if we can hold out until Ephraim arrives, we still have a chance of victory. ¶ ⟨000D0010@0120000D⟩ And reports place Lady Myrrh at Prince Ephraim's side. ¶ It is my duty to protect her. ¶ I will not die without having fulfilled my obligation to her. ¶ ⟨0009⟩ You're right... I made a promise, too. ¶ I told Ephraim I would live to see him again. ¶ We have to pull together. All of us. We just have to hold out a little longer. ¶ If we pool our strength now, I vow that we will all live to see our friends again.
#0b1d [12段] D ⟨00090010@01420009⟩ Mmm... I've been waiting for you, Eirika! ¶ ⟨00090011000C0010@0102000C⟩ Who are you? ¶ ⟨000C001100090010@01420009⟩ Have you forgotten? We met once at Castle Renais. ¶ No? Look closely, Eirika. ¶ Do you not remember the face of he who will master you? ¶ ⟨00090011000C0010@0102000C⟩ Wha--!? ¶ ⟨000C001100090010@01420009⟩ Yes, resist. ¶ It's much more fun for me that way. ¶ Come, Eirika. I should like to tame you. ¶ ⟨00090011000C0010@0102000C⟩ I am here on a mission. ¶ One that I swore to my brother I would fulfill. ¶ I will not be stopped by the likes of you!
