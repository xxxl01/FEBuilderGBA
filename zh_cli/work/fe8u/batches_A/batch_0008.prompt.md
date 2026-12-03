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

#09cf [6段] D ⟨00090010@0159000C0010@FFFF0009⟩ In my youth, I was a knight of some renown, I'll have you know. ¶ I've even crossed blades with one of Grado's most famous generals, I have. ¶ Ah, but I'm an old man now... ¶ I'm starting to worry... What if I die without passing on my techniques? ¶ So I decided to write down what I've learned in a book. I have it here. ¶ You seem like a strong warrior. I'd be honored if you would accept it.
#09d0 [7段] D ⟨00090010@01190009⟩ Hope everyone's well back home in Silva. Just a bit more, and I'll be in the empire. ¶ Let's see, I've got vulneraries, antitoxins... ¶ Oh! And I can't let myself forget torches for when it gets dark. ¶ Yep! I'm all set! Now I just need to get to the capital. ¶ I'll be the finest soldier the Grado army's ever seen! I swear it! ¶ ⟨00090011000C0010@FFFF000C⟩ Hm? ¶ ⟨0004⟩ What's this...
#09d7 [26段] D ⟨00090010@0138000C0010@01420009⟩ What a pleasant surprise. It's Master Valter. ¶ ⟨000C⟩ What's the situation, Tirado? You have captured Ephraim, haven't you? ¶ ⟨0009⟩ No. Prince Ephraim still fights in the lands north of Renvall. ¶ ⟨000C⟩ And why is that? ¶ What has happened to all those mercenaries you hired? ¶ ⟨0009⟩ They've proven to be less than adequate. ¶ Ephraim's clever. His band strikes quickly and then vanishes into the woods. ¶ We more than double his numbers, and yet he uses the terrain wisely to fight us. ¶ He has no army--just a small force of knights loyal to Renais. ¶ Prince Ephraim's reputation as a superb strategist would seem to be well earned. ¶ ⟨000C⟩ Hmm... ¶ How interesting. The lad's beginning to whet my appetite. ¶ Tirado... Bring him to me as quickly as you can, will you? ¶ ⟨0009⟩ As you command. ¶ Just grant me an army, and I'll bring him down swiftly. ¶ ⟨000C⟩ What sort of plan do you have? ¶ ⟨0009⟩ Master, I am your loyal adjutant, and you are my general. ¶ For you, my lord, I have many plans ready and waiting. ¶ ⟨000C⟩ Really? Well then, let me hear them. ¶ ⟨0009⟩ Very well. ¶ First, you and I will leave this fort and head north. ¶ Then, we will find Prince Ephraim in his leafy playpen. ¶ ⟨000C⟩ But he's not easily found, is he? ¶ ⟨0009⟩ Do not worry. ¶ At Prince Ephraim's side is... a friend, shall we say. ¶ When the time is right, our friend will move on our behalf...
#09d8 [28段] D ⟨00090010@0114000B0010@0116000D0010@0118001C0009⟩ Forde, how are we on supplies and equipment? ¶ ⟨000B⟩ It's not looking good. ¶ Our weapons are in bad shape, and we're running low on food. ¶ We can probably restock at a nearby village, but-- ¶ ⟨0009⟩ No, that's not an option. ¶ We're in enemy territory. I will not involve innocents if I can avoid it. ¶ ⟨000B⟩ Yeah, I knew you'd say that. ¶ I mean, it's because of stuff like that that we've stuck with you so far. ¶ But eventually, we do need to face reality. What are we going to do? ¶ ⟨000D⟩ Word of mouth has it that the invasion of Renais has progressed quite far. ¶ I've heard that the capital has fallen. ¶ ⟨0009⟩ Hm... So soon... ¶ Still, my father is in the capital, and he won't surrender easily. ¶ ⟨0002⟩ Forde, Kyle. ¶ Our mission here is to harry the troops, to distract their eye. ¶ Hopefully, we'll be able to give my father and Eirika time to escape. ¶ ⟨00150009⟩ Kyle, have you heard anything from Orson? I sent him ahead to scout. ¶ ⟨000D⟩ No word yet, and it's about time he returned... ¶ ⟨000B0011000D0011001D000C0010@0145000C⟩ Reporting in, Prince Ephraim. ¶ I can confirm Grado presence at several points around our camp. ¶ Also, a large battalion of soldiers has been dispatched from Renvall. ¶ We shouldn't tarry here any longer than necessary... ¶ ⟨0009⟩ I see. ¶ ⟨000C0011000C0010@0116000C⟩ Seems as though we've certainly caught Grado's eye this time. ¶ Should we retreat back to the capital, Prince Ephraim? ¶ ⟨0009⟩ No. We press onward. ¶ We're going to capture Renvall. ¶ ⟨000C⟩ Wh-what?!?
#09d9 [24段] D ⟨00090010@0114000B0010@0116000D0010@01180009⟩ So this is Renvall, is it? ¶ All right, let's go. ¶ ⟨000B⟩ Um... Are you...sure you're quite sane, Prince Ephraim? ¶ We've an entire army after us, and you want to charge their stronghold? ¶ ⟨000D⟩ Forde! Watch your tongue! This  is our prince you're addressing! ¶ ⟨0009⟩ Kyle, please, it's all right. We've heard nothing from home, ¶ so what harm could a little reckless besieging cause? ¶ ⟨000D⟩ Prince Ephraim... ¶ ⟨0009⟩ Don't worry. I haven't lost all sense of self-preservation. ¶ Renvall holds an important place in Grado's national defense. ¶ If we can get the upper hand and take control of it, ¶ then Grado will waste many valuable soldiers trying to take it back. ¶ I hope our attack proves useful to my father and Eirika. ¶ ⟨001C000B⟩ I understand what you're saying, but... ¶ can we do it with our current strength? ¶ ⟨0009⟩ Every soldier in this area is trying to find us. ¶ The enemy has us vastly outnumbered. Attacking the castle is a ridiculous idea. ¶ If the enemy thinks the same... then we may have our opening. ¶ ⟨000B⟩ You have a point. I'm sure Renvall won't expect us to attack with these numbers. ¶ Either way, we can't run forever. And we're running out of supplies. ¶ What've we got to lose? Shall we get ready to go? ¶ ⟨0009⟩ Yes. If we don't move quickly, we may never get another chance. ¶ ⟨0002⟩ Trust me. I don't pick fights I cannot win. ¶ ⟨000D⟩ Yes, sir!
#09da [4段] D ⟨00090010@01350009⟩ An attack? By Ephraim's troops? ¶ To arms! Prince Ephraim's circled around and brought the fight to us! ¶ If we capture the prince here, we can line our pockets with gold! ¶ Do you understand? We'll be rich!
#09db [7段] D ⟨00090010@01140009⟩ Orson. ¶ ⟨000C0010@0145000C⟩ Yes... ¶ ⟨0009⟩ Your wounds still haven't healed from that last battle, have they? ¶ Don't push yourself. ¶ If we're defeated, you must return to Frelia. Understood? ¶ ⟨000C⟩ Understood... ¶ ⟨0009⟩ Let's go! Kyle! Forde!
#09dc [2段] D ⟨000C0010@0116000C⟩ Oh, that hurt... ¶ I'm sorry, Prince Ephraim. I have to fall back.
#09dd [2段] D ⟨000C0010@0118000C⟩ I was careless... My apologies, Prince Ephraim. ¶ I must withdraw.
#09de [2段] D ⟨000C0010@0145000C⟩ This wound... It will slow me down. ¶ I must retreat.
#09df [2段] D ⟨00090010@01350009⟩ Do you truly think you can take us with those numbers? ¶ Imbecile! You'll learn the error of your ways!
#09e0 [1段] D ⟨00090010@01350009⟩ L-Lord Tirado... It can't be... Were we...merely pawns?
#09e1 [5段] D ⟨00090010@0114000C0010@0118000C⟩ We've secured the entire castle. ¶ You were brilliant, Prince Ephraim! What a plan! What a battle! ¶ ⟨0009⟩ I estimate at least half of the enemy troops are in the field. ¶ We took the castle, but we don't have the manpower to hold it in a siege. ¶ There's no point in lingering here. Let's continue on to Grado Keep.
#09e2 [8段] D ⟨000A0010@011400080010@0118000C0010@0116001C000C⟩ Prince Ephraim, things have taken a turn for the worse. ¶ I took a look around the castle perimeter... ¶ ⟨0002⟩ We're surrounded. ¶ ⟨0008⟩ What? ¶ ⟨000A⟩ Grado's sent reinforcements? So quickly...? ¶ ⟨0008⟩ What should we do? ¶ ⟨000A⟩ ...... ¶ ⟨0002⟩ We must escape!
#09e3 [37段] D ⟨000C0010@011400090010@01420009⟩ So, you've captured Renvall, have you? And with such a small force! Impressive! ¶ You've earned your reputation. I must say, I quite admire your work. ¶ ⟨0002⟩ I take it you're the leader of this pack--the misguided Prince Ephraim. ¶ ⟨000C⟩ I am. ¶ ⟨0009⟩ I'm General Valter, the Moonstone of Grado's Imperial Army. ¶ Catching up to you has caused me no small amount of trouble. ¶ We've reduced your wretched home of Renais to ruin, and yet... ¶ you and your little band of bravos continue to be a thorn in our side. ¶ ⟨0002⟩ But that all ends here. ¶ ⟨000C0080@000D000B⟩ We'll see... You claim you've taken the capital of Renais... ¶ Tell me, how did you know I would attack Renvall? ¶ ⟨0009⟩ Ha ha... Patience. You'll have your answer soon enough. ¶ Now, be good lads, and drop your weapons, will you? ¶ ⟨000D0010@0118000D⟩ Prince Ephraim, let us attack! ¶ ⟨000B⟩ ...... ¶ ⟨0009⟩ Listen to me, Ephraim. You're a smart man. You know it's futile to fight me. ¶ You cannot win. You cannot escape. ¶ Accept the reality of your situation, and surrender to me. ¶ ⟨000B⟩ Surrender? ¶ ⟨0009⟩ Heh heh heh... That's right. If you do, I'll let you live. ¶ I hold your life in the palm of my hand. Do not test my good humor. ¶ Now come over here, bend your knee, and beg for your life. ¶ Show me how Renais dogs grovel. ¶ ⟨000B⟩ I think not. ¶ ⟨0009⟩ What? ¶ ⟨000B⟩ You said your name was Valter, didn't you? ¶ Well, I'm sorry, Valter, but I don't have time to waste playing games with you. ¶ So, we're going to knock you louts about a bit and then make our way out of here. ¶ ⟨0009⟩ Fool... Have you gone mad? ¶ Do you truly believe you can fight your way past my wyvern knights? ¶ ⟨000B⟩ Watch and see. I don't pick fights I can't win. ¶ ⟨0002⟩ Kyle, Forde. Are you ready? ¶ ⟨000D⟩ My life has been yours since the moment I took my chivalric vows. ¶ ⟨000D0011000D0010@0116000D⟩ It's moments like these that keep me by your side, my prince. ¶ ⟨000D00110009⟩ What idiotic wretches you are... ¶ Prepare yourselves to be destroyed utterly! ¶ ⟨000B⟩ We break to the east. GO!
