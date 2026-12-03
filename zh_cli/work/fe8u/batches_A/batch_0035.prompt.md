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

#0b9b [5段] D ⟨00090010@01480009⟩ Heh heh heh... No! No! ¶ It's been so long. I got carried away. ¶ I'd best stop and withdraw for now. ¶ Follow me. Come to Darkling Woods... ¶ The Demon King awaits your pleasure...
#0b9c [12段] D ⟨00090010@0102000C0010@0122000C⟩ Behold. Victory is ours! ¶ ⟨0009⟩ Yes, we did it somehow. ¶ I wonder if everyone else is OK. ¶ ⟨000C⟩ Eirika? ¶ Did you find your answer? ¶ ⟨0009⟩ Yes. ¶ Thank you, L'Arachel. Your words guided me. ¶ ⟨000C⟩ My-my words? It was nothing... ¶ Come, we should find the Sacred Stone. If anything were to happen to it... ¶ ⟨0009⟩ L'Arachel? ¶ Your face is so flushed. Is anything amiss? ¶ ⟨000C⟩ N-no, it's nothing. Nothing at all!
#0b9d [8段] D ⟨00090010@0114000C0010@012C0009⟩ That takes care of that. ¶ ⟨000C⟩ Ephraim! ¶ I'm glad to see that your spirits are up. ¶ ⟨0009⟩ Ah, Tana. ¶ And I have you to thank for it. ¶ ⟨000C⟩ It was nothing. ¶ As long as you're back to your old self, ¶ that is thanks enough.
#0b9e [11段] D ⟨00090010@0114000C0010@0122000C⟩ And there it is! Victory is ours! ¶ ⟨0009⟩ Yes, we've won. ¶ ⟨000C⟩ Ephraim... ¶ Did you find the answers you were looking for? ¶ ⟨0009⟩ I did. ¶ Thank you, L'Arachel. It's only because of you. ¶ ⟨000C⟩ Wh-who, me? Why, I didn't-- ¶ Come, we should find the Sacred Stone. If anything were to happen to it-- ¶ ⟨0009⟩ L'Arachel? ¶ Your face is flushed... Are you feeling unwell? ¶ ⟨000C⟩ N-no, it's nothing. Nothing at all!
#0b9f [7段] D ⟨00090010@0114000C0010@0122000C⟩ And there it is! Victory is ours! ¶ ⟨0009⟩ Yes, we've won. ¶ ⟨000C⟩ Ephraim? ¶ Are you all right? ¶ ⟨0009⟩ Yes, I am. ¶ Thank you, L'Arachel. ¶ ⟨000C⟩ Come, we should find the Sacred Stone. If anything were to happen to it--
#0ba0 [11段] D ⟨000A0010@011400080010@0102000B0010@0122000D0010@0126001C000B⟩ I'm holding it in my very hand! The Stone of Rausten! ¶ Its glorious radiance suits my complexion, wouldn't you say? ¶ ⟨000A⟩ This is it. The last one. The last remaining Sacred Stone. ¶ ⟨000B⟩ It is. And the time to defeat the Demon King draws near. ¶ ⟨0008⟩ We should be leaving. ¶ We have to act before those creatures gain more momentum. ¶ ⟨000D⟩ Yes. We should make haste. ¶ The poison spreads. It is growing ever stronger. ¶ ⟨000A⟩ Where? ¶ ⟨000D⟩ Darkling Woods... ¶ Where the Demon King fell...
#0ba1 [13段] D ⟨00090010@0122000C0010@0153000C⟩ L'Arachel, must you leave so soon? ¶ You've only just returned, and you have to leave? ¶ ⟨0009⟩ Uncle, defeating evil is the highest calling I can perform. ¶ ⟨000C⟩ Of course, my dear. It is a divine calling, but... ¶ ⟨0009⟩ You needn't worry, Uncle. ¶ After all, I'm not on my own. I have my friends. ¶ ⟨000C⟩ I see. ¶ You've been blessed, L'Arachel. Blessed with many good friends. ¶ ⟨0009⟩ I am indeed, Uncle. ¶ And they, in turn, are blessed with me! ¶ ⟨00150009⟩ Farewell, Uncle. I shall return. ¶ Once evil has been vanquished, we'll all return safe and sound. ¶ ⟨000C⟩ Hold on. Not so fast now.
#0ba2 [4段] D ⟨000C⟩ I have something I wish to present to Princess Eirika. ¶ ⟨00090011000A0010@0102000A⟩ To me, Your Holiness? ¶ ⟨000C⟩ Yes, Princess. I'd like you to accept this gift. ¶ ⟨000A⟩ What is it?
#0ba3 [4段] D ⟨000C⟩ I have something else for Prince Ephraim as well. ¶ ⟨00090011000A0010@0114000A⟩ For me? ¶ ⟨000C⟩ That's right, Prince. I'd like you to accept this gift. ¶ ⟨000A⟩ But this is...
#0ba5 [15段] D ⟨000A0010@010200080010@0122000C0010@0153001C0008⟩ So they are the blessed Latona's most sacred relics... ¶ Is this allowed? ¶ ⟨000C⟩ I know the law, L'Arachel. The relics must never leave the temple, ¶ with the sole exception of the occasional ascension ceremony, ¶ but I think that, when the world needs saving, we can make the odd exception. ¶ ⟨0008⟩ That's my uncle! ¶ ⟨000C⟩ You will return them, of course... once you've finished your task. ¶ ⟨0015000C⟩ Princess Eirika, I would have your oath on this. ¶ ⟨000A⟩ Of course. You have my word. ¶ We shall return safely, and we shall restore your relics. ¶ ⟨0008⟩ Darkling Woods is home to naught but demons now. ¶ Indeed, I hear tell that none who enter its borders ever leave again. ¶ We ought to stock up on supplies in town before we set out. ¶ ⟨000A⟩ Yes, we must be as prepared as possible before we set out. ¶ I don't want to take any reckless chances with our lives.
#0ba6 [14段] D ⟨000A0010@011400080010@0122000C0010@0153001C0008⟩ So they are the blessed Latona's most sacred relics... ¶ Is this allowed? ¶ ⟨000C⟩ I know the law, L'Arachel. The relics must never leave the temple, ¶ with the sole exception of the occasional ascension ceremony, ¶ but I think that, when the world needs saving, we can make the odd exception. ¶ ⟨0008⟩ That's my uncle! ¶ ⟨000C⟩ You will return them, of course... once you've finished your task. ¶ ⟨0015000C⟩ Prince Ephraim, I would have your oath on this. ¶ ⟨000A⟩ Of course. ¶ ⟨0008⟩ Darkling Woods is home to naught but demons now. ¶ Indeed, I hear tell that none who enter its borders ever leave again. ¶ We ought to stock up on supplies in town before we set out. ¶ ⟨000A⟩ Yes, I think stocking up would be in our best interest. ¶ I intended to see that we all return unharmed.
#0ba7 [12段] D ⟨000B0010@0102000D0010@012200090010@016F001C0009⟩ Princess L'Arachel! ¶ ⟨000D⟩ My beloved countrymen! ¶ The combat was fierce, but you protected the palace honorably. ¶ The valorous Knights of Rausten shall live on in story and song! ¶ ⟨0009⟩ Thank you, my lady. As always, it is our honor to serve. ¶ Princess Eirika, before you leave, please take this sword. ¶ We pray for your swift and safe return! ¶ ⟨000B⟩ I appreciate your gift. ¶ I swear I will not allow your valor to be wasted! ¶ ⟨000D⟩ As long as the righteousness of justice fills our hearts, ¶ how can we lose? Men, I ask that you watch after my dear uncle. ¶ ⟨0009⟩ You have our word, my lady. In the twin names of justice and order!
#0ba8 [12段] D ⟨000B0010@0114000D0010@012200090010@016F001C0009⟩ Princess L'Arachel! ¶ ⟨000D⟩ My beloved countrymen! ¶ The combat was fierce, but you protected the palace honorably. ¶ The valorous Knights of Rausten shall live on in story and song! ¶ ⟨0009⟩ Thank you, my lady. As always, it is our honor to serve. ¶ Prince Ephraim, before you go, please take this sword. ¶ We pray for your swift and safe return! ¶ ⟨000B⟩ As I pray for your safety, too. ¶ I won't let your valorous deeds be wasted this day! ¶ ⟨000D⟩ As long as the righteousness of justice fills our hearts, ¶ how can we lose? Men, I ask that you watch after my dear uncle. ¶ ⟨0009⟩ You have our word, my lady. In the twin names of justice and order!
#0ba9 [50段] D ⟨000C0010@014A⟩ @0080@0025 ¶ ⟨000C⟩ Mm...hah hah... ¶ A moment more, and my rebirth will be unstoppable--irreversible. ¶ None remain who can stop me now. ¶ @0080@0025 ¶ ⟨00090010@01490009⟩ So, you've returned, have you? ¶ @0080@0025 ¶ ⟨000C⟩ Hm? ¶ @0080@0025 ¶ ⟨0009⟩ You can clothe yourself in human flesh, but you cannot hide your foul mien. ¶ Eight hundred years wasn't long enough, Demon King. ¶ @0080@0025 ¶ ⟨000C⟩ One of the dragonkin, hm? ¶ Ah. I've seen your face before, lizard. ¶ Yes, during that accursed battle so long ago. ¶ When those wretched men bound me in their fetters. ¶ They fought with an ally from the dragonkin at their side... ¶ I believe his name was Morva. ¶ @0080@0025 ¶ ⟨0009⟩ The protection of the blessed stones is lost. The dark is rising. ¶ Malevolence given will and form now walks these lands unopposed. ¶ Ancient king of shadows... they appear to be waiting for you. ¶ @0080@0025 ¶ ⟨000C⟩ Very perceptive. And now I am here. ¶ I must tell them their wait is over. I must tell them I have been reborn. ¶ Begone, dragon. ¶ I am changed. I can no longer be stopped by the likes of you. ¶ @0080@0025 ¶ ⟨0009⟩ I live and breathe to protect mankind. I cannot abandon them to you. ¶ Now, as it once did so long ago, these woods will witness your defeat. ¶ @0080@0025 ¶ ⟨000C⟩ So, your dragon blood still runs so hot that you would dare to stop me? ¶ ⟨0002⟩ Dragons. That reminds me... ¶ Not long back, I fought a rabble of men who traveled with a dragon child. ¶ Tell me, Morva, was that your daughter? ¶ @0080@0025 ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ Myrrh left this place long ago to test the limits of your influence. ¶ Could she have...? ¶ @0080@0025 ¶ ⟨000C⟩ Could she have what? Pray, continue. ¶ @0080@0025 ¶ ⟨0009⟩ You will answer me. Your reply will determine... ¶ @0080@0025 ¶ ⟨000C⟩ Ha ha ha ha ha... ¶ Such information has no use to you now. ¶ You have dared to challenge me. You have no time for joy or sorrow. ¶ No, best to focus now on this, the moment of your death. ¶ I would hate for you to miss it. ¶ @0080@0025
#0baa [59段] D ⟨000C0010@0146000C⟩ ... ¶ The time grows near. ¶ ⟨00090010@01490009⟩ ...Hold. ¶ ⟨000C⟩ Huh? ¶ ⟨0009⟩ What are you doing here, human? ¶ You should return to your own kind. This is no place for you to tread. ¶ This is darkness's domain... This is desecrated land. ¶ ⟨000C⟩ That's why I've come. ¶ I have the power of the Demon King. I will save us all. ¶ ⟨0009⟩ You... ¶ Evil grips your heart... No--you've given your heart to evil. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ What a tragedy... ¶ Human flesh cannot contain the demon. It cannot control him. ¶ You think yourself safe, but already, your control slips. ¶ I see the madness eating at you. I see the beginning of the end. ¶ ⟨000C⟩ You're wrong. This... ¶ Ah...urg... ¶ I do this of my own will... ¶ I will save Grado's people. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ I had a vision... I saw my life traveling two roads. ¶ Down one, the Demon King conquers both my body and soul. ¶ Down the other, I master the Demon King, and with that power...urg... ¶ With that power, I avert disaster. I gave the people a better future... ¶ I resist the Demon King's attempts to wrest away my will... ¶ I saw this, and I made my decision. I walk the second road. ¶ ⟨0009⟩ You fool... ¶ The Demon King has blinded you to his true wish. How can you not see it? ¶ ⟨0002⟩ He's had you since the moment you first held the Dark Stone. ¶ He has been hiding within you, luring you deeper into the shadows of his heart. ¶ He commands you and remakes you to suit his dark design. ¶ ⟨000C⟩ ...You're wrong... ¶ ⟨0009⟩ You think yourself unchanged? You think yourself the master? ¶ I see only more evidence that the Demon King commands you now. ¶ Can you not sense-- ¶ ⟨000C⟩ It's not true! I... ¶ I will save everyone. ¶ ⟨0009⟩ Think back! Remember! ¶ Are you truly the man you used to be? ¶ Would you justify war and murder to bring about peace and justice? ¶ Remember who you were, and tell me if you are still yourself! ¶ ⟨000C⟩ ...... ¶ All of this matters not. I know the Demon King has claimed me. ¶ It is not important... ¶ Not if I can save the world. My own soul is irrelevant. ¶ ⟨0009⟩ ...It is as I feared. You will not give up this madness. ¶ ⟨0002⟩ I am Morva, the dragonkin who guards the entrance to these woods. ¶ I do not have the ability to save you. ¶ All I can do is destroy the demon that coils around your heart. ¶ To prevent the further damnation of your soul... ¶ I can only grant you eternal sleep. ¶ ⟨000C⟩ I cannot sleep. I have not yet-- ¶ There is no taboo I will not break, no sacrifice I will not make... ¶ I... ¶ ⟨0009⟩ ...You are beyond reason. ¶ Therefore I, too, must do what I was born to do. ¶ As it was in that ancient battle... You will die here, Demon King. ¶ ⟨000C⟩ ......
