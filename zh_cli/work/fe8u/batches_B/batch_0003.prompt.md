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

#0c42 [2段] D ⟨000C0010@0129000C⟩ In this darkness, I will find peace. ¶ ⟨000C⟩ @0080@001D
#0c43 [3段] D ⟨000C0010@012B000C⟩ So this is the end. ¶ ⟨0005⟩ ...Vanessa... ¶ ⟨000C⟩ @0080@001D
#0c54 [53段] D ⟨00090010@0102000C0010@011400090080@000B0009⟩ Yaa... ¶ ⟨00090080@000C000A⟩ Yaa! ¶ ⟨0006000C⟩ Eirika, try taking a deeper step forward when you lunge. ¶ Otherwise, you might find it hard to dodge the counterthrust of a foe. ¶ That's why you always want to end a duel with a single blow. ¶ Don't give your opponent the chance to return the attack. ¶ ⟨000A0080@000B0009⟩ Ah, Brother! Thank you for the instruction! ¶ I suppose I still have a lot to learn. ¶ ⟨000C⟩ No, not at all! ¶ Rather, I am surprised at your rapid progress after such a short time! ¶ I think you would give me an excellent match were we to spar. ¶ ⟨0009⟩ You really think so? And yet, I feel... ¶ Sigh... If only we lived in a world where such skills were not even necessary. ¶ ⟨000C⟩ I see... You're a peaceful soul. ¶ All of this fighting... It must be hard on you. ¶ ⟨0009⟩ It is... ¶ I just pray that this fighting will end as swiftly as possible. ¶ No one desires this war. ¶ So why must it continue? ¶ ⟨000C⟩ ...Indeed. ¶ And yet there is fighting in every generation. ¶ In ancient times, our ancestors fought all manner of evil beast. ¶ But once the beasts were subdued, man then fought against fellow man... ¶ So we learned from Lyon. ¶ ⟨0009⟩ I know... ¶ But if men understand the futility of fighting, why do they do it? ¶ We could gain so much more by cooperation than by conquest. ¶ ⟨000C⟩ You may be right... ¶ ...But I think... I understand why. ¶ ⟨0009⟩ Why, Brother...? ¶ ⟨000C⟩ I pray for peace to return to our fair Renais. ¶ I know that war brings only sorrow. ¶ And yet, somewhere in my heart... ¶ There is a lust for battle that cannot be stilled. ¶ It screams within me when I clutch this spear... ¶ ⟨0009⟩ Brother... ¶ ⟨000C⟩ Perhaps it is because I am a man. ¶ Perhaps it is because I was raised to fight. ¶ ⟨0002⟩ I enjoy the practice of my art. I find pleasure in the battle victorious. ¶ And the stronger I become... ¶ The more strongly the call to arms sounds within my ears. ¶ I want to see how great is the skill that I have acquired. ¶ It may be crass and low, but I cannot deny it. ¶ ⟨0009⟩ Brother... ¶ ⟨000C⟩ You would disdain me for this? ¶ ⟨0009⟩ No, I could never... ¶ But, Brother, listen. No matter why you fight... ¶ Please ensure that this fighting brings good to our people and to our kingdom. ¶ ⟨000C⟩ Of course. I am not so far gone as that. ¶ And I could not bear to see you cry for our people. ¶ Besides, I would fear the judgment of your mighty sword! ¶ ⟨0009⟩ Brother, I--! ¶ ⟨000C⟩ Ha ha! I'm joking, of course!
#0c55 [25段] D ⟨00090010@0102000C0010@01140009⟩ Just...a bit longer. ¶ ⟨000C⟩ Yes, you may be right. There may be an end to this fighting soon. ¶ We may yet defeat the evil in this land and return it to the hands of men. ¶ Then, Renais may enjoy its former glory. ¶ ⟨0009⟩ Yes... ¶ You will be crowned king of Renais, and I will help you rebuild our land. ¶ We will make it a happy and prosperous country, free of conflict. ¶ Just as we three used to dream about... ¶ ⟨000C⟩ We...three. ¶ Lyon was here with us, wasn't he? ¶ We three had so many grand ideas for the futures of our lands. ¶ ⟨0009⟩ Yes... We talked about a lot. ¶ But Lyon... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Brother... ¶ Brother...please promise that you won't ever leave me alone. ¶ Please...promise... ¶ ⟨000C⟩ Of course. I would never leave you. ¶ Why would you ever think I could do something like that? ¶ ⟨0009⟩ Brother... ¶ ⟨000C⟩ I know better than anyone how you feel, dear sister. ¶ Ever since we were born... No, even before... ¶ We two have always been together. ¶ And together... we will always stay. ¶ ⟨0009⟩ Yes, dear brother...
#0c56 [22段] D ⟨00090010@0102000C0010@01040009⟩ Seth. ¶ ⟨000C⟩ What brings you, Princess? ¶ ⟨0009⟩ How fare you, Seth? ¶ Ever since the castle fell you have been protecting me, ¶ despite your own injuries... ¶ ⟨000C⟩ Would that I could have served you better, my lady... ¶ You were not meant to see such things. ¶ But my wound has closed up, and it does not affect my lance arm... ¶ ⟨0009⟩ Wait. Show it to me. ¶ Look. The wound has closed, but it has not yet fully healed. ¶ ⟨000C⟩ ...... ¶ What made you think of this, my lady? ¶ ⟨0009⟩ Your fighting is as superb as ever, Seth. ¶ But when you raise your lance, I see a flicker of pain on your face, ¶ as if you were merely enduring it... ¶ But it only lasts a moment. Perhaps it is all just my imagination... ¶ ⟨000C⟩ Your Highness, please put your mind at ease. ¶ My wound has healed. There is no reason to worry. ¶ ⟨0009⟩ I would that were so, Seth. ¶ Please do not overextend yourself. I beg this of you. ¶ Without you, I may not be able to continue this quest... ¶ ⟨000C⟩ You praise me too much, my lady...
#0c59 [27段] D ⟨00090010@0102000C0010@0122000C⟩ Good day to you, Princess. ¶ What a funny thing that we should meet here! It is providence, I tell you! ¶ ⟨0009⟩ L'Arachel, it is NOT providence. It is not even a coincidence. ¶ We agreed to meet here when we planned out our battle strategy. ¶ Wait... Don't tell me that you don't remember that! ¶ ⟨000C⟩ We planned this? ¶ I suppose I simply don't usually worry about such trifling details. ¶ And here we are, so I suppose that our plan must be working. ¶ ⟨0009⟩ I suppose you're right. ¶ ⟨000C⟩ Still, divine providence or not, isn't it strange and wonderful? ¶ A beautiful princess traveling with such a ragged bunch as this... ¶ You could have told me much sooner, you know! ¶ ⟨0009⟩ My apologies. ¶ Necessity demanded that I conceal my identity at the time. ¶ ⟨000C⟩ Oh, it is no longer any worry. ¶ To be honest, I believe I had figured out your ruse from the very moment we met. ¶ I said to myself, This lovely woman could only be of my own superior breeding. ¶ After all, you could never truly fool a woman with my keen mind. ¶ ⟨0009⟩ My. How...impressive. ¶ ⟨000C⟩ There is something about nobility that simply cannot be hidden from its kin! ¶ Why, Eirika, certainly you must have felt the same thing upon seeing me? ¶ You surely saw a refinement and grace of carriage surpassing that of common folk? ¶ ⟨0009⟩ Err... Aheh... ¶ Yes, why...the very first time I met you, I could see that you... ¶ You were very far from common. ¶ ⟨000C⟩ Exactly. Far from common. I could not have put it better myself. ¶ It's simply impossible to travel incognito these days.
#0c5a [49段] D ⟨00090010@0122000C0010@010200090080@000B0009⟩ Take that! ¶ ⟨00090080@000B00090080@000B0009⟩ And that and that and that! ¶ ⟨000C⟩ L'Arachel? ¶ ⟨0005⟩ What are you doing? ¶ ⟨0009⟩ I'm practicing! I want to be prepared for when those fiends next show up. ¶ You never can tell where or when they'll appear, after all. ¶ And if they were to appear and I were unable to prepare a magical attack... ¶ Well, I'd like to be ready to whack them with this staff of mine. ¶ ⟨000C⟩ Ahhh... Don't you think that's a bit, well, dangerous? ¶ Perhaps you should stop. ¶ If monsters appear when I am around, I promise I'll come to your aid. ¶ ⟨0009⟩ That's simply no good, Eirika. You know how those monsters can be. ¶ I insist that I be able to hold my own, relying on nothing but my skills. ¶ ⟨000C⟩ I've been curious about something, L'Arachel... ¶ Why are you so obsessed with fighting monsters? ¶ ⟨0009⟩ ...My parents were kind people. I would be like them if I am able. ¶ My home of Rausten is so near to Darkling Woods. We experienced many sudden raids. ¶ My parents took it upon themselves to defend our people against the monsters. ¶ ⟨000C⟩ I had no idea... ¶ ⟨0009⟩ Yes, but my parents are gone now. ¶ I've been told that they passed away when I was but an infant. ¶ They...gave their lives defending many helpless people. ¶ ⟨000C⟩ I'm so sorry. ¶ ⟨0009⟩ Oh, you needn't be sad. I would not want for that. ¶ No, it's wonderful that they gave their lives battling that filth. ¶ I was so young that I do not remember their faces, if I must be honest. ¶ However, that does not diminish the pride I feel for what they've done. ¶ ⟨000C⟩ Don't you feel lonely at the loss of your parents? ¶ ⟨0009⟩ No! Not at all! ¶ What do you take me for? Some kind of weakling? ¶ ⟨000C⟩ No, I see that you are strong indeed, L'Arachel. ¶ ⟨0009⟩ I should say so. ¶ But...would you not say that you are strong, too, Eirika? ¶ Your father stayed in his castle, fighting the forces of Grado. ¶ He had a noble death, don't you think? ¶ Your father was a great man. ¶ You must be quite proud of him. ¶ ⟨000C⟩ Well...yes. ¶ He refused to take even one step in retreat from the advancing Grado soldiers. ¶ But still... ¶ I mean, I...I would have thought no less of him if he had fled. ¶ Even if he were no longer a brave king... Still... ¶ I would be happier if he were still alive. ¶ ⟨0009⟩ Eirika... ¶ ⟨0002⟩ I do understand you. ¶ Everyone would tell me of my parents' bravery, of their honor... ¶ But I will never see them. I will never know them for myself. ¶ Oh, what I would give if I could have met them...just once. ¶ ⟨000C⟩ L'Arachel...
#0c5b [30段] D ⟨000C0010@0122000C⟩ Eirika... Please hold for a moment. ¶ ⟨00090010@01020009⟩ What is it, L'Arachel? ¶ ⟨000C⟩ About what we were discussing earlier... ¶ I would not want you to get the wrong idea. ¶ I was not saying I was lonely because my parents were dead. ¶ I am not that weak, you know? ¶ I have never even...cried...when thinking of my parents. ¶ ⟨0009⟩ I know, L'Arachel. You are a very strong person. ¶ We are lucky to have you with us. ¶ ⟨000C⟩ I hope you do not think this all too sudden, but... ¶ Here. Look at this. ¶ ⟨0009⟩ What's this...? ¶ ⟨000C⟩ This ruby has been in Rausten for generations. It is a valuable gem. ¶ I would be honored if... I would like for you to have it. ¶ ⟨0009⟩ What? No, I couldn't! It's far too precious to accept... ¶ ⟨000C⟩ No, I mean it. Please, accept this as a gift. ¶ Here. ¶ I won't allow you to refuse. ¶ ⟨0009⟩ L'Arachel... ¶ Thank you. I will treasure it. ¶ I so wish I had something to give you in return... ¶ ⟨000C⟩ You needn't feel that way. Here, I've an idea... ¶ Once we've put an end to all the monstrosities in our lands... ¶ Invite me to Renais. Does this plan please you? ¶ ⟨0009⟩ Yes...certainly. Of course. ¶ ⟨000C⟩ Then we are agreed! ¶ Now, you had better not go dying in battle on me. ¶ Not until then, at any rate. Do I have your word? ¶ ⟨0009⟩ Yes...let us both live long enough to look back on this time. ¶ I am sure that, when we do look back, it will be as the best of friends.
#0c5c [21段] D ⟨00090010@0102000C0010@012C000C⟩ Ah, Eirika. ¶ Shall we ride together a while? ¶ ⟨0009⟩ Tana, you seem well. ¶ And yes, I'd appreciate the company. ¶ ⟨000C⟩ I feel I should apologize. ¶ I'm afraid I haven't been very much help to you, Eirika. ¶ To be honest, I'm still in training, and not quite battle-ready. ¶ Perhaps you'd fare better if I were not traveling with you... ¶ ⟨0009⟩ Tana, that's not true at all. You've been a great help to us. ¶ I have seen you in action. I know what I'm talking about. ¶ ⟨000C⟩ Thank you, Eirika. ¶ Heh... I feel so foolish now. ¶ ⟨0009⟩ Why is that? ¶ ⟨000C⟩ I look on you as a sister, Eirika. ¶ And yet, even though we're the same age, you seem so much more mature. ¶ ⟨0009⟩ Hardly... ¶ ⟨000C⟩ It is you who even gave me the courage to leave the castle. ¶ I wanted to be out on my own, like you, to pattern my life after yours. ¶ I'm simply glad that we are friends. ¶ ⟨0009⟩ Me too, Tana. ¶ I'm glad you came. You help to remind me of better times.
#0c5d [32段] D ⟨00090010@012C0009⟩ Oh, Brother... ¶ I'm going to get you for this, Brother... ¶ ⟨000C0010@0102000C⟩ What's wrong, Tana? ¶ Has something happened to Innes? ¶ ⟨0009⟩ My brother is so cruel! Listen to what he said to me! ¶ He told me that I was just in everyone's way... ¶ He said I should just go back home to Frelia... ¶ ⟨000C⟩ Oh, dear... ¶ ⟨0009⟩ I'm so depressed. ¶ He's always like that, too. ¶ He just makes fun of me and insults me and teases me. ¶ I hate him so much! ¶ ⟨000C⟩ Tana, your brother has a strange way of showing his concern... ¶ But he IS concerned about you. You can see that, can't you? ¶ ⟨0009⟩ Yes, but... ¶ ⟨000C⟩ Even my brother gets angry at me when I put myself at risk, even for a good cause. ¶ Your brother is harsh and rough of speech, but he doesn't want you to get hurt. ¶ ⟨0009⟩ Well... I suppose you're right. ¶ ⟨000C⟩ Why don't we go speak with him later? ¶ I'll be right beside you. ¶ ⟨0009⟩ Ah...all right. ¶ But, Eirika... I still envy you. ¶ ⟨000C⟩ Me? ¶ ⟨0009⟩ You and Ephraim as so close... ¶ You understand one another. It must be...so nice ¶ I wish my brother and I shared that kind of connection. ¶ ⟨000C⟩ Well, we are twins, you know. ¶ I think that makes us slightly different from normal siblings. ¶ ⟨0009⟩ But you two never fight or anything, do you? ¶ How do you two maintain such a close relationship? ¶ ⟨000C⟩ I... Well... ¶ Isn't that normal for twins?
#0c5e [23段] D ⟨00090010@0102000C0010@012C000C⟩ Eirika, are you all right? ¶ ⟨0009⟩ I am, thank you, Tana. ¶ I always feel better when you're around. ¶ ⟨000C⟩ I've been wondering... ¶ Eirika, do you think I've grown stronger? ¶ I mean, stronger than when I was cooped up in the castle at least? ¶ ⟨0009⟩ Yes, of course you have. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ Tana, you should have more confidence in your abilities. ¶ If I had to rely on my own blade alone, I would not survive. ¶ But with you around, I know I can keep fighting. ¶ ⟨000C⟩ You think? I guess I'm still not sure. ¶ Still, it is nice to hear you say that. ¶ Eirika, we'll get through this, the two of us. ¶ And when we do, let's sit together and just relax. ¶ ⟨0009⟩ Sure, Tana. ¶ But first, we'll have to apologize to King Hayden. ¶ ⟨000C⟩ Oh... ¶ Father... I wonder if he's still mad. ¶ ⟨0009⟩ Yes, you probably should. ¶ ⟨000C⟩ Say, Eirika. Could you... ¶ ⟨0009⟩ Of course... I understand. ¶ You and I will speak to him together. Don't you worry.
#0c5f [21段] D ⟨00090010@0102000C0010@010F000C⟩ Eirika. I know this might seem sudden, but... ¶ I've decided I must protect you for a while. ¶ ⟨0009⟩ What? ¶ What do you mean by that? ¶ ⟨000C⟩ I was in a difficult situation at Carcino. ¶ I...must admit that I owe you much for your help that day. ¶ ⟨0009⟩ I... I see. ¶ ⟨000C⟩ So now, I've decided to protect you in battle. ¶ I don't know how to say this, but... ¶ It is unacceptable that I remain indebted to you. ¶ ⟨0009⟩ Oh, you and your fool pride-- ¶ ⟨000C⟩ Regardless, you can count on me. ¶ No arrow can reach all enemies, but I guarantee your safety. ¶ Will you accept my oath? ¶ ⟨0009⟩ Er... Sure. ¶ I accept. ¶ Thank you, Prince Innes. ¶ ⟨000C⟩ Follow me, then. ¶ ⟨0009⟩ Uh, wait a moment, Innes. ¶ You're an archer... Wouldn't it make more sense if you stayed behind me? ¶ ⟨000C⟩ ......
#0c60 [29段] D ⟨00090010@0102000C0010@010F000C⟩ ...What are you doing? ¶ ⟨0009⟩ What is it now, Innes? ¶ ⟨000C⟩ ...I told you I was going to protect you. ¶ ⟨0009⟩ Right. ¶ ⟨000C⟩ And yet, whenever an enemy shows himself, you rush in and attack! ¶ ...Everyone's going to think you're the one protecting me. ¶ ⟨0009⟩ Well, I can't help you with your image problems, Innes. ¶ You're an archer, while I have to fight up close. ¶ ⟨000C⟩ That is unacceptable. ¶ I said that I would protect you, and I was being quite sincere. ¶ ⟨0009⟩ And I appreciate that. ¶ It's nice to know that, when I cross swords with the enemy, ¶ you're never far from me, with your bow close at hand. ¶ ⟨000C⟩ Eirika... You are so kind... ¶ You're so different from that... brother of yours. ¶ ⟨0009⟩ No, not as much as you think. ¶ Maybe you only see him as a warrior, as competition, ¶ but he is a fine and gentle man, capable of great compassion. ¶ ⟨000C⟩ ...If you say so. ¶ I suppose I cannot doubt it if it comes from your lips. ¶ ⟨0009⟩ Prince Innes, please, try to befriend my brother. ¶ I know he would want this as well. ¶ I don't know why you dislike him.  When I am alone with him, he is so kind. ¶ ⟨000C⟩ Forgive me, but I can bear no more of this talk. ¶ When I see you look that way, I feel only jealousy for this Ephraim. ¶ ⟨0009⟩ What--? ¶ ⟨000C⟩ He is...a hard man to forgive. ¶ Perhaps there is only one way to settle this. ¶ ⟨0009⟩ Prince Innes...?
#0c61 [29段] D ⟨00090010@0102000C0010@010F000C⟩ Eirika. ¶ Forgive the intrusion, but I must speak to you at once. ¶ ⟨0009⟩ Prince Innes? What is it? ¶ ⟨000C⟩ First, just listen to me. ¶ Is there...anyone who lays claim to your heart? ¶ ⟨0009⟩ What? ¶ N-no... There's nobody like that. ¶ ⟨000C⟩ I see. Then let me speak frankly. ¶ Eirika, it seems I have fallen in love with you. ¶ ⟨0009⟩ Wh-what!? ¶ This is no place for jokes, Innes! Why would you say something like that? ¶ ⟨000C⟩ This is no joke. I am absolutely serious. ¶ These feelings surprise me as well. I don't know what to do. ¶ Fighting at your side all this time, the emotion just exploded within me. ¶ I love you. I could not bear to see you in the arms of another. ¶ ⟨0009⟩ P-Prince Innes! ¶ I... I... ¶ ⟨000C⟩ No, Eirika. Do not answer now. ¶ I have not yet bested Ephraim. I have not earned the right to woo you. ¶ ⟨0009⟩ Wha--? Why are you bringing my brother into this? ¶ ⟨000C⟩ With a man like him around, I can see why you show no interest in suitors. ¶ If I prove myself his superior, you will surely accept my hand. ¶ If I fail, I release any claim to your affection. ¶ But I swear it on the depth of my love that I will destroy that man. ¶ Eirika, I will expect your answer then. ¶ That's all I have to say. ¶ ⟨000C001100070009⟩ Innes! ¶ What an...infuriating man! ¶ Why does he have to be so...
#0c62 [42段] D ⟨000C0010@0117000C⟩ Aaaah... ¶ ⟨00090010@01020009⟩ Forde, you're looking in rare form today. ¶ ⟨000C0010@0116000C⟩ Ah, Princess! Yes, I'm trying not to overextend myself today. ¶ I see you're looking well, too. ¶ Except for... ¶ ⟨0009⟩ Yes, Forde? ¶ ⟨0005⟩ What is it? ¶ ⟨000C⟩ Well... I was just thinking about something... ¶ Princess, do you find that your armor leaves a bit too much...exposed? ¶ ⟨0009⟩ I beg your pardon? ¶ ⟨000C⟩ You know, too exposed. Especially around the...er...midriff, if you will. ¶ Aren't you worried that, in the heat of battle, it might, eh... ¶ ⟨0009⟩ Fly up like this? ¶ ⟨000C0080@000E000C⟩ Augh! ¶ ⟨0005⟩ Oh... Uh... ¶ You were...just joking. Wow. Don't scare me like that! ¶ ⟨0009⟩ Oh, I'm sorry. That must have seemed rather unladylike. ¶ Honestly, though, I do rather like this armor. ¶ It's very easy to move around in. ¶ I think that freedom of movement is far more important to me in combat. ¶ ⟨000C⟩ Well, sure. I guess everyone has his own preference. ¶ I've gotten many long years of use from my armor. ¶ ⟨0009⟩ I can imagine. ¶ Now that I look at it, I can see all the scars from all your fights. ¶ ⟨000C⟩ A knight's greatest pride are the scars his armor bears for him. ¶ This battered shell of mine is the only true badge of valor... ¶ ...The only real sign that I've weathered blade and arrow for king and country. ¶ ⟨0009⟩ Forde... ¶ ⟨000C⟩ Oh, and... Well, in my case... ¶ Some of these dents are from me falling off my horse. Heh... ¶ Oh, and some come from falling asleep in my armor and rolling onto my weapons. ¶ Kind of a lot of them, actually. Heh... ¶ ⟨0009⟩ You stood by my brother when he and I were separated, didn't you? ¶ I never got a chance to thank you. ¶ ⟨000C⟩ Oh, it was nothing. Really. ¶ To be fair, Ephraim probably saved my hide more often than I his. ¶ ⟨0009⟩ I doubt that. My brother rushes into battle without thought for consequence. ¶ I think, if nothing else, you restrained his natural recklessness. ¶ I owe you a debt. Both you and Kyle. ¶ ⟨000C⟩ Princess Eirika... ¶ ⟨0009⟩ Forde, Renais thanks you. May you always stand beside us. ¶ ⟨000C⟩ At your service, Princess.
