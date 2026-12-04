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

#0d36 [41段] D ⟨00090010@0121000C0010@01190009⟩ Amelia, have you traveled much? ¶ ⟨000C⟩ Travel? ¶ ⟨0002⟩ Hm, let's see... ¶ I went from Silva to the capital on my own once. ¶ Now that I think about it, I'd never left Grado until now. ¶ ⟨0009⟩ Oh, really? ¶ My teacher--he's the great sage Saleh from Caer Pelyn-- ¶ took me out on a training journey for many months once. ¶ ⟨000C⟩ Where did you go? ¶ ⟨0009⟩ Lots of different places across Magvel. ¶ We went to Renais, Frelia, Rausten, and Jehanna. Oh, and we went to Grado, too. ¶ ⟨000C⟩ Wow, that sounds great. ¶ ⟨0009⟩ Yeah, it was a lot of fun! There were so many new things to see. ¶ Say, Amelia, I just had an idea... ¶ ⟨000C⟩ What is it? ¶ ⟨0009⟩ When this war is over and we're all at peace, why don't you and I take a trip together? ¶ ⟨000C⟩ Huh? Just the two of us? ¶ ⟨0009⟩ Sure, why not? Does the idea bother you? ¶ ⟨000C⟩ No, it's just... ¶ ⟨0009⟩ There's so much I want to show you, Amelia. ¶ How the dark green forests refract the morning sun into a million burning emeralds. ¶ The melancholy spectacle of the sun sinking  slowly beyond an endless horizon. ¶ The wind gently coercing vast fields of wheat to dance, heroic mountain peaks... ¶ Oh, and the gorgeous flower beds that fill your vision with brilliant colors! ¶ There are so very many spectacular places in the world. ¶ I want to see all of them again...but this time I want to see them with you. ¶ When you see them, you'll really understand how wonderful it is to be alive. ¶ The feeling will fill your heart and make you want to sing with joy! ¶ ⟨000C⟩ That's so...eloquent, Ewan. ¶ ...... ¶ But I understand what you're trying to say, and yes. Let's go! ¶ I want to see all of it and more! ¶ ⟨00090080@000B0009⟩ Great! Then it's settled. ¶ You know what? This gives us something to look forward to while this war goes on. ¶ Just thinking about it makes my heart beat faster. ¶ ⟨000C⟩ Ha ha. ¶ You know, Ewan, being around you fills me with so much energy. ¶ ⟨0009⟩ And I'm happy when you're around, too. ¶ ⟨000C⟩ I'm looking forward to our trip. ¶ It's one more reason for us to work quickly to put an end to this war. ¶ ⟨0009⟩ Yeah, let's do what we can, because we're definitely taking that trip!
#0d37 [24段] D ⟨00090010@0122000C0010@012300090080@000B0009⟩ Oh, I cannot believe it. ¶ There is something very wrong with this world. ¶ ⟨000C⟩ Hm?! What is it? What's happened, Princess L'Arachel? ¶ ⟨0009⟩ Hello, Dozla. Listen to this. ¶ The other day, I paid a visit to a nearby village. ¶ I found something inconceivable there. ¶ Not one of them had ever heard of the beautiful banisher of darkness before. ¶ ⟨000C⟩ What?! ¶ Even with your anonymous campaign to rid the world of monstrosities? ¶ I cannot fathom how those people could be so uninformed! ¶ ⟨0009⟩ Last night, I was so distraught that I quite nearly drowned my pillow in tears. ¶ This will never do, Dozla. ¶ I must be more famous. The entire world must know of my legend. ¶ The troubadours must be made to sing my praises far and wide. ¶ ⟨000C⟩ And I'm sure they will! ¶ ⟨0009⟩ The five heroes who banished evil... ¶ My own sacred ancestor... ¶ Oh, to be like them... I so long to be praised by the masses, too. ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! And you shall be, Princess! ¶ ⟨0009⟩ But I get the feeling that we're going to have to change our methodology. ¶ Appealing to the common people is of the utmost importance. ¶ First and foremost, we need a plan of action. A means to win their hearts. ¶ Please, Dozla, I want you to think of something, too. ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! Leave it to your trusted Dozla!
#0d39 [30段] D ⟨00090010@0122000C0010@01230009⟩ How is it progressing, Dozla? ¶ Is it working? ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! You will be pleased, Princess L'Arachel! ¶ Just recently I saw a group of villagers together gossiping. ¶ They'd seen a suspicious young woman in fantastic garb riding around at night. ¶ And they called that enigmatic woman the beautiful princess of peerless beauty! ¶ ⟨0009⟩ Yes! They were most certainly talking about me then. ¶ At last, I am becoming known amongst the people of the land. ¶ Those three long trips I took around the area were worth the trouble. ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! You're so right, Princess L'Arachel! ¶ There can be no doubt that the villagers were appropriately impressed. ¶ ⟨0009⟩ Yet I find it passing strange. ¶ How is it that no one has appeared to imitate me? ¶ The beautiful banisher of darkness was well enough known, after all. ¶ It's only natural that someone somewhere would have aspired to be like me. ¶ The fact that no imitators have appeared has me very worried, I must say. ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! How right you are! ¶ But you are peerless, Princess L'Arachel, as your nickname says! ¶ It would be impossible for anyone to claim your beauty as her own! ¶ ⟨0009⟩ Well, that is true. It certainly was not easy for me, after all. ¶ ⟨0002⟩ Yet now, I am destined to be remembered in the future as a hero. ¶ I wonder how my legend will be passed on after I leave this earth. ¶ I am so looking forward to it. ¶ The beautiful princess of peerless beauty, L'Arachel... ¶ Ah... How enchanting. ¶ Already, I weep for the world that will one day be robbed of my beauty. ¶ ⟨000C⟩ Gwah ha ha! ¶ ⟨0009⟩ I must do something spectacular this battle to ensure my name is remembered. ¶ Let's go, Dozla. ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! Ready as ever, Princess L'Arachel!
#0d3a [34段] D ⟨00090010@0122000C0010@01240009⟩ Just a moment, Rennac. ¶ ⟨000C0080@000E000C⟩ Yipes! ¶ ⟨00090080@000B0009⟩ And what do you mean, yipes? ¶ ⟨00090080@000B0009⟩ Is meeting me honestly such an unpleasant affair? ¶ ⟨000C⟩ It's just that my job becomes difficult when noisy people like you are about. ¶ ⟨0009⟩ Noisy? How rude! Couldn't you have said showy? Or flamboyant, perhaps!? ¶ ⟨000C⟩ But that would be lying. You really are noisy. ¶ Do you even realize that you were yelling just now? ¶ ⟨0009⟩ Yell? Me!? Why, I never! You've gone too far! ¶ Rennac, you would do well to remember that your number-one priority is guarding me. ¶ ⟨000C⟩ That's not the case anymore. ¶ These people respect my abilities and value my skills. ¶ ⟨0009⟩ Very well, I grant that you've made yourself useful out here. ¶ However, sir, you know nothing about how to treat a lady! ¶ You would do well to refine yourself. ¶ ⟨000C⟩ Now, who's being rude? I happen to be quite the gentleman. ¶ For instance, I have some small renown as a fabulous dancer. ¶ ⟨0009⟩ You? A dancer? I wonder if you're not merely flattering yourself... ¶ ⟨000C0080@000E000C⟩ You don't think I can dance? Then test me! You'll see how well I can dance! ¶ Come on, get down off your horse. ¶ ⟨00090080@000B0009⟩ Me? Dance with you? ¶ Do you believe I would dance with a commoner? ¶ Please, our stations would never permit it. ¶ ⟨000C0080@000E000C⟩ It's not a matter of station. If you permit us to dance, you would see. ¶ Unless... Wait a minute, maybe YOU'RE the one who can't dance! ¶ ⟨00090080@000B0009⟩ Rennac! You overstep yourself! ¶ ⟨00090080@000B0009⟩ All right! If you dare speak such blasphemies, then I have no choice! ¶ When next we meet, I will test your vainglorious boast myself! ¶ ⟨0002⟩ But remember, my dancing with one such as you is a rare occasion. ¶ Because it will be so special, I expect you to be most grateful. ¶ Got it!? ¶ ⟨000C⟩ Yeah, yeah. I get it. ¶ ⟨0009⟩ Very well. I suggest you devote yourself to practicing while you've the time. ¶ ⟨000C⟩ Now, you're the one who's gone too far! I'm going to make you eat your words.
#0d3b [34段] D ⟨000C0010@012400090010@0122001C0009⟩ So...Rennac. We finally meet again. ¶ Do you remember our agreement? ¶ ⟨000C⟩ Princess L'Arachel! Well, of course I remember, but... ¶ Surely, this isn't the place for a, er, dance off, is it? ¶ ⟨0009⟩ Stop your complaining! ¶ You will make yourself available at MY leisure, sir. ¶ Now then, shall we dance? ¶ ⟨000C⟩ Are you serious?! ¶ In THIS place? It's preposterous! It's ridiculous... ¶ ⟨00090080@000D000C0080@000F000B⟩ Very well, let us begin. ¶ ⟨000D⟩ Yes, yes, I know what happens next. Oh, bother... ¶ ⟨000B⟩ 1...2...3... ¶ ⟨0015000B0080@000D000B0080@000E000C0080@000E000C0080@000D000D0080@000F000D0080@000E000B⟩ Slow...slow... Quick, quick, slow... ¶ ⟨000C0080@000E000C0080@000F000B0080@000D000B0080@000E000C0080@000E000C0080@000D000D0080@000F000D0080@000E000B0080@000B0009⟩ Ah! ¶ ⟨0015000C0080@000C0009⟩ Y-you... ¶ ⟨001500090080@000B00090080@000A000A0080@000C000A0080@000B0008⟩ Not bad... ¶ ⟨001500090080@000B00090080@000C00080080@000A00080080@000B0009⟩ No, good... ¶ ⟨001500090080@000B00090080@000A000A0080@000C000A0080@000B00090080@000B00090080@000C00080080@000A00080080@000B0009⟩ Very good actually... ¶ ⟨001500090080@000B00090080@000A000A0080@000C000A0080@000B0008⟩ You CAN dance! ¶ ⟨001500080080@000A00080080@0010000E001100090080@000B00090080@0010000E00110007000600090010@0122000C0010@01240009⟩ You're much better than I imagined you'd be. ¶ ⟨000C⟩ Thank you. ¶ My father was a merchant. We found ourselves invited to many balls. ¶ It was my job to dance with the wives and daughters of his associates. ¶ I found that I had a taste for it, and with practice, I improved my skill. ¶ ⟨0009⟩ Is that so? I see... It's not fair you kept that secret. ¶ Your dance skills were quite adequate. ¶ Your treatment of ladies, however, is still sorely lacking. Next... ¶ ⟨000C⟩ Uh-oh. ¶ ⟨0005⟩ I really have no time to chat. ¶ I must be going. Farewell. ¶ ⟨000C001100090080@000B0009⟩ W-wait a minute, Rennac! ¶ ⟨0006⟩ Ooh! ¶ ...... ¶ I don't know why, but... I'm quite vexed...
#0d3c [36段] D ⟨00090010@0122000C0010@0124000C⟩ ...Sigh... ¶ ⟨0009⟩ Don't you know that it's rude to sigh when you see someone, Rennac? ¶ You may be a fair dancer, but your smooth moves belie your gruff manners. ¶ You should learn from me. If you were truly happy, you would not sigh so. ¶ Tell me, Rennac, what is it that makes you happy? ¶ ⟨000C⟩ Makes me happy? ¶ Let me see... Uh... ¶ I've never really thought about it. If pressed, I'd have to say gold. ¶ ⟨0009⟩ Gold, did you say? ¶ So if you had gold, you would be happy. Is that it? ¶ ⟨000C⟩ Well, if you have enough gold, you can buy whatever you desire. ¶ Mercenaries work so that they can get paid. It's why they fight. ¶ Knights fight because they have sworn oaths, but there is more... ¶ They've been promised a certain social status by fulfilling their oaths. ¶ ⟨0009⟩ So, by getting what you desire, you can be happy? Is that it? ¶ ⟨000C⟩ What do you mean? ¶ ⟨0009⟩ Rather than lament over what you do not possess, you should treasure what you do. ¶ That's a very important lesson to learn, don't you think? ¶ Isn't that the road to true happiness? ¶ ⟨000C⟩ Princess L'Arachel... ¶ I know you mean well when you say things like that. ¶ But coming from someone who has everything, it means very little. ¶ ⟨0009⟩ This has nothing to do with my station in life. ¶ And as for you, what need have you of money or fame? You have me! ¶ Merely serving me must be the greatest pleasure man can know. ¶ ⟨000C0080@000E000C⟩ So, that's what this is about, is it? ¶ ⟨0009⟩ Your employer is sweet and lovely. ¶ That is something most people dream of having. ¶ Surely you cannot aspire to happiness greater than this. ¶ ⟨000C⟩ ...... ¶ I've always wondered, Princess, how your ego grew so large. ¶ ⟨00090080@000B0009⟩ You complain far too much! ¶ Come, Rennac. It's time to go. Follow me, and try not to lag. ¶ ⟨00090011000C⟩ Ah, Princess L'Arachel! ¶ ⟨0005⟩ ...Perfect... ¶ True happiness? Is this really what happiness feels like?
#0d3d [24段] D ⟨00090010@0123000C0010@01260009⟩ Oh! ¶ You there, lassie. Are you lost? ¶ ⟨000C⟩ I... I'm not lost. ¶ I'm traveling with Ephraim. I'm his...friend. ¶ ⟨0009⟩ Oho! In that case, you and I are allies, are we not? ¶ My name's Dozla. It's an honor to meet you! ¶ ⟨000C⟩ Uh-huh... ¶ ⟨00090080@000B0009⟩ Gwah ha ha! You're a quiet lassie, aren't you? ¶ And you're so tiny, too. ¶ Seeing you takes me back to the days when Princess L'Arachel was a child. ¶ Tell me, lassie, how old are you? ¶ ⟨000C⟩ ... ¶ It's impolite to ask a woman her age. That's what Ephraim says. ¶ I think you're being rude. ¶ ⟨00090080@000B0009⟩ Gwah ha ha! Aren't you the sassy one! ¶ You're still young. I don't think you need to worry about age just yet. ¶ ⟨000C⟩ And how old are you? ¶ ⟨0009⟩ Me? I'm all of forty-seven years old. ¶ ⟨000C⟩ And I am... ¶ 1,200 years old. Roughly. ¶ ⟨0009⟩ Huh? ¶ ⟨00090080@000B0009⟩ Gwah ha ha! Stop teasing me, lassie! ¶ You don't have to be shy. Just tell me how old you are. ¶ ⟨000C⟩ I did. And I said I'm 1,200... Roughly.
#0d3e [18段] D ⟨00090010@01230009⟩ Hrmph! ¶ Princess L'Arachel! Princess L'Arachel! Where are you? ¶ ⟨000C0010@0126000C⟩ ...... ¶ ⟨0009⟩ Oh, lassie. What luck meeting you here. ¶ Do you know where I might find Princess L'Arachel? ¶ ⟨000C⟩ ...I do not. ¶ But that's not important. Where is Ephraim? ¶ ⟨0009⟩ If it's Prince Ephraim you're after, just follow the sounds of combat! ¶ There's no better way to motivate your troops than to stand by their side! ¶ ⟨000C⟩ That L'Arachel person is probably with Ephraim. ¶ I saw her next to him speaking to him on quite familiar terms. ¶ For some reason, it made my chest feel...funny. ¶ ⟨00090080@000B0009⟩ Gwah ha ha! It must be love! ¶ ⟨000C⟩ Love? ¶ This feeling is...love? ¶ ⟨0009⟩ Mm. I've tasted the sweet and the sour that life serves up, and I know love. ¶ You, my dear, are in love with Princess L'Arachel! ¶ ⟨000C⟩ I'm not so sure about that...
#0d3f [31段] D ⟨00090010@0123000C0010@012600090080@000B0009⟩ Gwah ha ha! ¶ Are you all right, lassie? ¶ There's no need to worry. ¶ No matter how many enemies pop up, I'll protect you. ¶ ⟨000C⟩ I appreciate it... ¶ I do feel safe when you're nearby... Somehow, you remind me of my father. ¶ ⟨00090080@000B0009⟩ Gwah ha ha! I get that a lot! ¶ So tell me, little one, where is your father, anyway? ¶ ⟨000C⟩ @0080@001E ¶ ⟨000C⟩ ...My father... ¶ ...... ¶ ⟨00090080@000B0009⟩ Er... What's wrong?! ¶ Did I ask something that I shouldn't have? ¶ I-I'm sorry, lassie. Please don't cry... ¶ ⟨000C⟩ @0080@001D ¶ ⟨000C⟩ I'm not crying... ¶ I'm not crying... ¶ ⟨0009⟩ Ah! What do I do? ¶ Wait. Just think. I must have run across something like this before. ¶ When Princess L'Arachel was a babe, and she would begin to cry... ¶ She would tug on my beard! That would always make her happy. ¶ C'mon, lassie, grab a handful of my beard and give it a good, strong yank! ¶ ⟨000C⟩ @0080@001C ¶ ⟨000C⟩ ...... ¶ You are strange, Dozla. ¶ ⟨00090080@000B0009⟩ What? ¶ ⟨000C⟩ But you were worried about me. That makes me happy. ¶ You're a nice person after all. ¶ ⟨00090080@000B0009⟩ Gwah ha ha! You've stopped crying. ¶ Hm, that's a good thing. ¶ ⟨000C⟩ Yes. Thank you.
#0d40 [29段] D ⟨00090010@0124000C0010@01230009⟩ Ah... ¶ Why has fate chosen to treat me so cruelly? ¶ ⟨000C⟩ Ah, Rennac. ¶ You look so pleased to have been reunited with Princess L'Arachel. ¶ I'm glad we're all in one piece! ¶ ⟨0009⟩ You haven't changed, Dozla. Your ability to misread people still ruins all conversation. ¶ I am lamenting, old man! I am raging against my horrible misfortune! ¶ You're a vassal sworn to serve Princess L'Arachel. You're supposed to be here. ¶ I, however, am not. I'm temporary. Got it? I'm an employee! I am NOT a vassal! ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! You're just as interesting as ever. You're still hard to follow, but... ¶ ⟨0009⟩ This is not a conversation for you to enjoy, and it's not at all hard to follow! ¶ It's not that I don't enjoy being in this army, but traveling with her again... ¶ I mean, I haven't even been properly paid for the last job. ¶ ⟨000C⟩ Oh, so it's about money, is it? In that case, you've no worries, Rennac. ¶ All you have to do is see Princess L'Arachel safely back to Rausten. ¶ Once that's done, His Majesty will pay you any amount you desire. ¶ ⟨0009⟩ That's what I heard the last time, but do you have any idea how much I desire? ¶ When he hears it, His Majesty may very well explode! ¶ ⟨000C⟩ Hmm, so about 1,000 gold pieces? ¶ ⟨0009⟩ Huh? You can't even buy a proper blade for that price! ¶ ⟨000C⟩ What, 5,000 then? ¶ ⟨0009⟩ You've got the wrong number of zeroes, old man. ¶ ⟨000C⟩ Oh, my apologies. So you want 500 gold, eh? ¶ ⟨0009⟩ No! That's smaller! It cannot get smaller! I want more! It's 50,000! 50,000 gold! ¶ And I'll bend 50,000 ears to get it if I have to! Someone must listen! ¶ ⟨000C⟩ Oh, right. I understand! You need 50,000 ears, is that it? ¶ Very well, when we return to Rausten we'll get 50,000 people together! ¶ Wait...that's 100,000 ears. Well anyway, you'll have all the ears you need! ¶ ⟨0009⟩ It's just a figure of speech, old man. Bah! I was a fool to complain.
#0d41 [34段] D ⟨00090010@0124000C0010@01230009⟩ Life is...a fickle beast, is it not, old man? ¶ ⟨000C⟩ Why are you so solemn, Rennac? You can't win battles if you've no hope! ¶ ⟨0009⟩ This journey has taught me the hollowness and the transience of life's pleasures. ¶ Ah, to what end do we toil on this unforgiving earth? Why do we live? ¶ ⟨000C⟩ Why do we live? Well, if you're not alive, then you're dead, and... ¶ Er...if you're dead, then you can't eat, and... ¶ What was I saying? ¶ ⟨0005⟩ I think I must be getting hungry. ¶ I wonder what's for dinner. My belly's a-rumbling! ¶ ⟨0009⟩ It must be nice to have no worries other than what to eat, old man. ¶ And not just you, either. ¶ I'm sure that a certain young lady has nothing to worry about, either. ¶ ⟨000C⟩ What's that? Do you mean Princess L'Arachel? ¶ That girl believes the world will turn out just as she envisions it. ¶ I doubt if the word worry even has any meaning to her in the first place. ¶ ⟨0009⟩ What a completely envious position to be in. ¶ I may not look it now, but I'm the son of a wealthy Carcino merchant. ¶ I believed that you could move the world if you but had the gold. ¶ Money was everything, and with money, nothing was beyond my reach! ¶ I adored money! I loved money! You see? ¶ ⟨000C⟩ What good fortune for you that your father was a thriving merchant. ¶ ⟨0009⟩ That's just it... There are people who can do anything without any money at all... ¶ She's overbearing and egotistical, yet she has us all jumping through hoops. ¶ That's a skill normal people don't possess. ¶ ⟨000C⟩ That's Princess L'Arachel! She makes the impossible possible! ¶ You're with her because she made a deep impression on you, too, right? ¶ ⟨0009⟩ A deep impression? It's more like I'm in shock, and my brain's been frozen. ¶ ⟨000C0080@000E000C⟩ What? Your brain's frozen? That'll never do! Did you forget to wear a hat? ¶ ⟨0015000C0080@000D000B⟩ Let me at it. I'll thaw it out. ¶ ⟨00090080@000B00090080@000A0008⟩ Knock it off! I was speaking figuratively! You know? As in not literally? ¶ You're too strong to joke around like that! Stop it! ¶ ⟨000B0080@000D000B⟩ Gwah ha ha! Just teasing you! ¶ ⟨0008⟩ Sigh... What a pair the two of you make... ¶ You know, you're the only one who can keep up with Princess L'Arachel, old man.
#0d43 [20段] D ⟨00090010@0113000C0010@0125000C⟩ Cormag... ¶ ⟨0009⟩ Sir Duessel. ¶ ⟨000C⟩ Are you well? ¶ ⟨0009⟩ I am as you see me. Fine in every respect. ¶ ⟨000C⟩ I'm not talking about your flesh. It's your heart I'm worried for. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ I'm here because I made the decision for myself to leave Grado. ¶ Luckily for me, one of the leaders here is an old acquaintance of mine. ¶ I'm not saying my heart is at ease, but I have found something to believe in. ¶ Something to fight for. And yet, you... ¶ ⟨0009⟩ I, too, made a choice to be here. There's no need for your concern. ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ I believe in myself. Therefore it matters not where I am. ¶ So no matter where I go or what I do, I'm sure my brother would understand. ¶ ⟨000C⟩ Cormag. ¶ ⟨0009⟩ And besides, General Duessel, you're here in this army with me. ¶ There's no shame in fighting alongside the man once known as Obsidian. ¶ ⟨000C⟩ Mm. ¶ Cormag, let us emerge victorious from this war, for the things we both believe in. ¶ ⟨0009⟩ Yes.
#0d44 [28段] D ⟨00090010@0125000C0010@0113000C⟩ Sir Duessel. ¶ ⟨0009⟩ Well met, Cormag. I'm impressed by your skills. ¶ ⟨000C⟩ They're still far below yours, General Duessel. ¶ By the way, I have a favor I've been meaning to ask of you. ¶ ⟨0009⟩ What is it? Please tell me. ¶ ⟨000C⟩ Your stories tell of a small lance you carry like a treasure. May I see it? ¶ ⟨0009⟩ Stories, you say? Am I the subject of stories now? Interesting. ¶ Here is the lance you're talking about. Examine it at your leisure. ¶ ⟨000C⟩ It... It really is... It's a Gavaleus... ¶ ⟨0009⟩ Oh! You've heard of Gavaleus, have you? ¶ You must know quite a bit about the crafting of weapons. ¶ This is one of Gavaleus's final works. ¶ I have quite a collection of weapons, but this is among the most beautiful of them. ¶ While it can be used in battle, I would never dull its shine with blood or dirt. ¶ If I ever use this lance, I vow that it will be only in my own final hour. ¶ ⟨000C⟩ It shines as though it could light up the soul of its wielder. ¶ You're right. I would hesitate to stain its beauty with blood, too. ¶ ⟨0009⟩ Ah, so you grasp what I mean? Cormag, you have a discerning eye. ¶ ⟨000C⟩ Thank you. ¶ And yet, I know that I will never be your equal, General Duessel. ¶ ⟨0009⟩ Come, now. ¶ You know, your brother asked to see this lance once as well. ¶ ⟨000C⟩ My brother? ¶ ⟨0009⟩ Yes. ¶ You two are so alike. His comments mirror your own almost exactly. ¶ ⟨000C⟩ Is that so? ¶ ⟨0009⟩ For warriors, our weapons are our lives. I'm glad to know you understand that. ¶ Someday, you'll be a splendid wyvern knight to equal your brother.
#0d45 [56段] D ⟨00090010@0125000C0010@01130009⟩ Cormag... I've something I want to show you. ¶ Here it is. This lance. What do you think of it? ¶ ⟨000C⟩ My! ¶ ⟨0005⟩ It has such power! It sends chills down my spine... ¶ I am not nearly strong enough to wield a weapon such as this. ¶ ⟨0009⟩ Hm, you think so? Merely holding this lance makes me tremble with dread. ¶ Not overly so, but enough to stop me from wielding it in combat. ¶ This lance... It can drive its wielder to madness. ¶ ⟨000C⟩ Madness, you say? ¶ ⟨0009⟩ Yes, Cormag. It's a magic weapon of dark design that's been in my family for ages. ¶ Legend states that the leader of our house must always carry it, but never use it. ¶ We are prohibited from wielding it until such a time as madness itself rules the day. ¶ It's part of my legacy, and yet...I... I made a grave error... ¶ I allowed Valter to use this lance. ¶ ⟨000C⟩ You let Valter-- ¶ ⟨0009⟩ Yes... ...We were in the middle of a battle. ¶ Valter had broken his lance, and when I wasn't looking he somehow took this one. ¶ From that moment, he was changed... He killed everyone--even retreating men. ¶ I took the lance from him when I realized what had happened, but it was too late. ¶ Madness had awakened within Valter and was coursing through his body. ¶ From then on, he hungered only for battle and for blood... ¶ It's not as though Valter was a gentle lamb before, but now his appetite for violence ¶ increased many times over. It's all because of this cursed lance. ¶ ⟨000C⟩ ...... ¶ That odd light playing around the point... I thought it looked familiar. ¶ It was Valter... It's the same light Valter had in his eyes on the battlefield. ¶ Valter's insane because of this lance. ...... ¶ Sir Duessel, if it please you, would you let me have this lance? ¶ ⟨00090080@000B0009⟩ What? You? B-but... ¶ ⟨000C⟩ Are you worried that I will end up like Valter? ¶ ⟨0009⟩ N-no... ...... ¶ ⟨000C⟩ This lance--someone needs to master it. It's just a feeling I have. ¶ A weapon is only as good or evil as the man who wields it. ¶ In the hands of someone just, it can be a righteous weapon. ¶ In the hands of the wicked, it's a danger to all. ¶ Believe me, I have not been seduced by this lance. ¶ I merely want to see it used for the purpose for which it was forged. ¶ ⟨0009⟩ ...... ¶ I understand you, Cormag. I'm going to let you have it. ¶ I have no son. I had not yet decided to whom I should pass on this legacy. ¶ Now I see that leaving it to someone whom I trust and believe in is best. ¶ As with me, your admiration of weapons is balanced by a healthy respect. ¶ You also have a good eye, and you possess tremendous strength. ¶ The day you are able to wield this lance may not be far off at all. ¶ If the madness in this lance can be tamed, it may very well be a weapon without equal. ¶ ...I never had the courage to wield it, but I would love to see it used righteously. ¶ ...I am entrusting it to you. I hope you will use it one day. ¶ ⟨000C⟩ I accept your gift, Sir Duessel. ¶ ⟨0002⟩ I would receive it once this battle is finished and our hearts are calmer. ¶ If I were to take it in the heat of battle, I might become Valter the second. ¶ It is a possibility that I cannot dismiss. ¶ ⟨0009⟩ Yes, I see. Cormag... I'm counting on you. ¶ I look forward to the day I can see this lance wielded correctly. ¶ ⟨000C⟩ Understood. ¶ Until that time comes, please try not to get yourself killed, General Duessel! ¶ ⟨0009⟩ Ha!
#0d46 [38段] D ⟨00090010@0125000C0010@0119000C⟩ Ah, General Duessel! ¶ ⟨0009⟩ Oh, it's you, Amelia. ¶ ⟨000C⟩ Yes! ¶ Oh, but you're not injured at all, are you, General Duessel? ¶ We've all been struggling so hard, and yet you don't seem tired at all. ¶ You are an impressive man. ¶ It's all I can do simply to stay alive out here, it feels like. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ What is it? ¶ ⟨0005⟩ General Duessel? ¶ Is something wrong? ¶ ⟨0009⟩ Oh, um, sorry. Your... ¶ From the first time I laid eyes upon you, your face... ¶ I was sure I'd seen it before... ¶ ⟨000C⟩ Huh? Is that so? ¶ You mean before now? Or before I even joined Grado's army? ¶ ⟨0009⟩ Yes, that's right, but I can't recall... Getting to be my age has its price. ¶ ⟨000C⟩ Don't be silly! ¶ I happen to think you're still quite young, General Duessel! ¶ ⟨0009⟩ Well, now you've got my attention! What was it you wanted this old soldier for? ¶ ⟨000C⟩ It's just that, even among the younger knights, there's no match for you. ¶ And, uh... ¶ ⟨0009⟩ Ha ha! I'm not so old that you need to worry about propping up my ego, lass. ¶ ⟨000C⟩ Ah...uh... ¶ ⟨0005000C⟩ @0080@001D ¶ ⟨000C⟩ I'm sorry. ¶ ⟨0009⟩ No, no. There's no need to apologize. I quite enjoy talking to you, in fact. ¶ ⟨000C⟩ @0080@001C ¶ ⟨0009⟩ I'm sure I'm not the only one in this army who feels that way, either. ¶ The fighting's fierce, Amelia. You watch yourself! ¶ When you're near me, I'll make sure I keep a good eye out for you, too. ¶ I'll be there in a flash if you need me. Go ahead and fight without worry. ¶ ⟨000C⟩ Ah, y-yes, sir! Thank you very much. ¶ Fighting alongside you, General Duessel, is a great honor. ¶ Well, I'll be moving on now. ¶ ⟨0009⟩ Be seeing you! ¶ ⟨000C00110009⟩ ... ¶ But...I just can't remember where...
