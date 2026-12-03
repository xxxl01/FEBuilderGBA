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

#0c63 [38段] D ⟨00090010@0102000C0010@0116000C⟩ Princess Eirika! Good to see you. ¶ ⟨0009⟩ Ah, Forde. Yes, it's good to have you fighting at my side again. ¶ It's only because of your skill that I'm fighting here today. ¶ ⟨000C⟩ Well, we all seem to be deep in this fight, milady... ¶ ⟨0009⟩ Yes, there's no pulling back now. ¶ ⟨000C⟩ So it would seem. My lady, leave the fighting to us soldiers. ¶ Even if there be an unholy hail of arrows, we would ride into them for your sake. ¶ ⟨0009⟩ Ha ha... ¶ ⟨0005⟩ Why, thank you, sir knight! ¶ ⟨001500060009⟩ ...Say, Forde. ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ What will you do when all this fighting is over? ¶ ⟨000C⟩ When the fighting is over? ¶ ⟨0005⟩ Hm... Good question. ¶ Well... ¶ I suppose I'll return to Renais... and take a very, very long nap. ¶ ⟨0009⟩ That does sound like you. And then? ¶ ⟨000C⟩ Then? I would like to return to my painting, I think. ¶ ⟨0009⟩ You paint? ¶ ⟨000C⟩ Yes, milady. I paint. ¶ In the past, I've tried to be quiet about this little hobby of mine. ¶ However, quite a few of our group have unearthed my hidden secret. ¶ ⟨0009⟩ Is that so? Well, I'd love to view your work sometime. ¶ ⟨000C⟩ Ah, I'd be honored. ¶ It's hardly worthy of such an audience, but I'd be glad to show it to you. ¶ ⟨0009⟩ I look forward to it. ¶ Oh! ¶ ⟨0005⟩ And... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ Would you ever consider... doing a portrait of me? ¶ ⟨000C⟩ I'm sorry? ¶ ⟨0009⟩ Is that distasteful to you? ¶ ⟨000C⟩ No! No... ¶ It's just that I so rarely do portraits. ¶ ⟨0009⟩ So, it would be a bother? ¶ ⟨000C⟩ Not at all! A bother? Really. ¶ This request comes from my princess. I'd be more than happy to. ¶ ⟨0009⟩ Thank you, Forde.
#0c64 [49段] D ⟨00090010@0102000C0010@0116000C⟩ Princess Eirika. ¶ ⟨0009⟩ Forde. ¶ ⟨000C⟩ You asked me earlier what I would do when all this fighting ended... ¶ ⟨0009⟩ I remember... ¶ ⟨000C⟩ Well, I should have asked you, too. ¶ What will you do when this fighting ends? ¶ ⟨0009⟩ Me? ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ I... ... ¶ I'd like to restore Renais and bring happiness back to her people. ¶ ⟨000C⟩ ...Princess Eirika... ¶ ⟨0009⟩ It is not enough that this war end...that we go home again. ¶ It's not enough that my brother become king. ¶ These things aren't enough to make a good country. ¶ ⟨000C⟩ ... ¶ ⟨00050009⟩ People deserve happiness. They are the reason that we rule. ¶ Without the people, there can be no Renais. ¶ ⟨000C⟩ To live happily, to be proud of our nation... ¶ To restore the happiness of her people... ¶ ⟨0009⟩ Yes, that is my dream now. ¶ It is an abstract goal, and  perhaps a little vague, but... ¶ ⟨000C⟩ No, not at all! ¶ ⟨0009⟩ How so? ¶ ⟨000C⟩ I mean, rebuilding a country, now THAT is an abstract goal. ¶ But what you've described, that is a wonderful ambition. ¶ I've never been so proud to serve the kingdom of Renais. ¶ ⟨0009⟩ Forde... ¶ ⟨000C⟩ I've come to a decision! I know I've already sworn an oath, but... ¶ I want to renew that vow. Please, let me help make your dream come true! ¶ I'll do anything I can to help you...as long as it doesn't require heavy lifting. ¶ ⟨0009⟩ Thank you... I'm very grateful to you, Forde. ¶ It feels like this war might never end, and our people give in to despair quickly. ¶ But thanks to people like you, who smile in the face of sorrow, they can be saved. ¶ ⟨000C⟩ Oh, no. You make too much of it. I'm nothing special. ¶ I simply cannot allow myself to worry when there's fighting to be done. ¶ You're the special one. You have such a profound effect on us all. ¶ ⟨0009⟩ ...Me? How so? ¶ ⟨000C⟩ It is because of you that we can go on. ¶ You and the prince are here, risking your lives for the cause. ¶ Your guidance, your leadership... It gives us a reason to live as well. ¶ ⟨0009⟩ A reason...to live? ¶ ⟨000C⟩ Yes... To restore that radiant smile to your own lovely face. ¶ ⟨0009⟩ Oh! ¶ ⟨000C⟩ I fight to see you smile again, to drive the worry from your face. ¶ If I can do that, then I will be more than happy to paint your portrait. ¶ ⟨0009⟩ Forde... ¶ ⟨000C⟩ We'll do it together. Every day is another step closer to the end of war. ¶ One step closer to making your dream come true. ¶ ⟨0009⟩ ...Agreed!
#0c65 [19段] D ⟨00090010@0102000C0010@01200009⟩ Master Saleh! ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Master? ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ ... ¶ ⟨00150007000C⟩ ... ¶ ...Oh, I'm sorry, Princess Eirika. ¶ ⟨0009⟩ It's all right. Were you...praying? ¶ ⟨000C⟩ Not exactly. It's called Valega. ¶ ⟨0009⟩ Valega? ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ What is it? ¶ Is it something to do with Caer Pelyn's cultural history? ¶ ⟨000C⟩ Yes, in a sense. Think of it as a kind of wish. A very pure wish. ¶ It is a wish that expands far beyond individual desire. ¶ ⟨0009⟩ I see. I don't claim to understand, but it sounds very interesting. ¶ If you don't mind, I'd like to hear more about it later. ¶ ⟨000C⟩ If you like. ¶ ⟨0009⟩ Yes, I would.
#0c66 [40段] D ⟨00090010@0102000C0010@01200009⟩ Master Saleh. ¶ ⟨000C⟩ Princess. ¶ ⟨0009⟩ What you were telling me about Valega was most enlightening. ¶ It sounds as though you align your desires with the world around you. ¶ By knowing the vastness of creation around you, you come to know yourself. ¶ And then, by transcending your selfish needs, you wish for a better world. ¶ What you told me, it helped me rediscover the importance of that unselfish wish. ¶ It's the reason for the war we fight now... The dream of a better world. ¶ Because of your Valega, my own conviction was renewed. ¶ ⟨000C⟩ Ahhh. I'm glad to hear that. ... ¶ Princess Eirika, you remind me of the warrior princess, Nada Kuya. ¶ ⟨0009⟩ Nada Kuya? ¶ ⟨000C⟩ She's one of Caer Pelyn's ancient heroes. ¶ ⟨0009⟩ I'd like to hear about her. ¶ ⟨000C⟩ I've been told she was a strong woman, beautiful and proud. ¶ She spoke with the voice of nature, and she lived at one with the earth. ¶ ⟨0009⟩ But you called her a battle princess...? ¶ ⟨000C⟩ Well, in ancient times, Caer Pelyn was invaded by a foreign nation. ¶ ⟨0009⟩ Really? ¶ ⟨000C⟩ And leading the charge against the invaders was Nada Kuya. ¶ She carried a narrow sword made from a fang gifted to her by the dragonkin. ¶ With her dragon blade in her hand, she drove Caer Pelyn's enemies away. ¶ ⟨0009⟩ Wow... Quite a story. ¶ ⟨0005⟩ And you think I-- ¶ ⟨000C⟩ Yes. You remind me of her. ¶ ⟨0009⟩ No, no... ¶ When Grado invaded Renais, I was paralyzed. I couldn't do anything. ¶ It is only because of the sacrifices of others that I could even escape. ¶ ⟨000C⟩ But now, you are here. With your strength, courage, and dignity. ¶ ⟨0009⟩ Master Saleh... ¶ ⟨000C⟩ If you achieve victory, the legend will become reality. ¶ You will become the Nada Kuya of this age. ¶ ⟨0009⟩ I see... Yes, I see! ¶ I have a reason to fight. I have things to protect. ¶ I fight for the future. The future of Renais, the future of my people. ¶ Thank you, Master Saleh. ¶ Your stories always give me the courage to fight on. ¶ ⟨000C⟩ I'm glad to hear that. ¶ ⟨0009⟩ I pray your wisdom guides us through this war. ¶ ⟨000C⟩ I will do what I can.
#0c67 [33段] D ⟨00090010@0102000C0010@01200009⟩ ... ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ What troubles you, Princess Eirika? ¶ ⟨0009⟩ Oh, Master Saleh. ¶ No, nothing. My mind was somewhere else... ¶ Oh, and in the middle of a battle... I'm sorry. ¶ ⟨000C⟩ Don't be sorry. ¶ I am not going to judge you for how you think or act. ¶ ⟨0009⟩ Thank you. ¶ ... ¶ ⟨0005⟩ I was just remembering my home. ¶ I was thinking about the last time Renais was at peace. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ There were the most beautiful mountains, the clearest rivers... ¶ The scent of wildflowers filled the air. The sky was clear and bright. ¶ This was before war scarred the hills and scorched the skies. ¶ It was a wonderful place. Every day was filled with hope and possibility. ¶ My brother and I would go hunting with Prince Lyon. ¶ ...I would make lunches for us. Ephraim would tease, but Lyon was happy. ¶ ⟨0002⟩ I... I miss that time so very much. ¶ ⟨000C⟩ Princess Eirika... ¶ ⟨0002⟩ I give you my word that you will once again see the Renais you love restored. ¶ ⟨0009⟩ Master Saleh... I do hope so. ¶ But first, you and I must concentrate on the battle at hand. We must win. ¶ Thank you, Master Saleh. ¶ ⟨0002⟩ Your homeland, Caer Pelyn, was also a most beautiful place. ¶ ⟨000C⟩ We had nothing special. But, because of that, we had...everything. ¶ ⟨0009⟩ I didn't understand that before. ¶ Now, I think I know what you mean. ¶ ⟨000C⟩ I am glad. ¶ ⟨0009⟩ When we have to fight no more, please, let me visit you in Caer Pelyn. ¶ I would like to know more about your home. About Valega and Nada Kuya. ¶ ⟨000C⟩ You are welcome anytime. Caer Pelyn and I will welcome you with open arms.
#0c68 [14段] D ⟨00090010@0114000C0010@0118000C⟩ Prince Ephraim! ¶ ⟨0009⟩ Kyle, what's the matter? ¶ ⟨000C⟩ Prince Ephraim... ¶ You charged at the enemy line after you were injured, didn't you? ¶ ⟨0009⟩ Oh, that? That was nothing. Don't worry about it. ¶ ⟨000C⟩ It's not the injury I'm worried about. You're not supposed to do things like that! ¶ ⟨0009⟩ If I retreat at the first scratch, command will fall apart. ¶ ⟨000C⟩ My lord, you are the future of Renais, the commander of this army. ¶ If something were to happen to you, morale would be shattered. ¶ We would lose this war. All because of your misplaced pride. ¶ ⟨0009⟩ Fine, Kyle. I'll hang back and let you knights lead the charge. ¶ But I don't have time to talk about this now. I'm leaving. ¶ ⟨000900110006000C⟩ He says he's going to stop being so reckless, but I know better. ¶ I have to stop him before he gets himself killed...
#0c6a [30段] D ⟨00090010@0114000C0010@0118000C⟩ My lord prince... I must apologize. ¶ ⟨0009⟩ Why is that, Kyle? What do you need to apologize for? ¶ ⟨000C⟩ The other day, I was injured on the battlefield. ¶ You raced to my side without a moment's hesitation. ¶ As I lost consciousness, I heard you say something I won't forget. ¶ Treat this man as you would my own brother. Help him, regardless of cost. ¶ ⟨0009⟩ And why must you apologize for that? ¶ ⟨000C⟩ I ought to have been the one riding to your aid, my lord. ¶ And that you would consider a lowborn knight like myself a brother... ¶ All these years, I've thought of myself as nothing but a loyal retainer. ¶ I failed to understand that our bond runs deeper. ¶ ⟨0009⟩ ...Since I was a child, you've taught me how to be a warrior. ¶ A prince is raised to be detached. Distant. To rule the people from above. ¶ I could not afford to feel any real affection for anyone. Just Seth, Forde... ¶ And you, Kyle. You were the only ones. ¶ I realize that much separates us, but I still consider you family. ¶ Although...you do worry about me too much. And you have to stop snapping at me. ¶ ⟨000C⟩ Prince Ephraim, when I was injured the other day, I came to a realization. ¶ I was wrong. The decision I made you agree to the other day was wrong. ¶ You belong on the front lines, like any of the noble warriors of Renais. ¶ It will do the men's morale good to see you fighting at their side. ¶ From now on, fight as you must! ¶ I will be beside you, and I will protect you as you fight at our side. ¶ ⟨0009⟩ Thank you, Kyle. I was so caught in my worry that I couldn't fight well. ¶ And I will make a concession to you as well. ¶ I will not be so reckless anymore. I know I have an important position. ¶ Are we in agreement, Kyle? ¶ ⟨000C⟩ We are, my lord. Let's ride on together! ¶ ⟨0009⟩ Sounds good. Kyle... Don't fall behind! ¶ ⟨000C⟩ Yes, sire!
#0c6b [27段] D ⟨000C0010@0116000700090010@0114000C0080@000E00060009⟩ Hey, Forde... ¶ ⟨000C⟩ Yes? ¶ ⟨0005⟩ Oh! What is it, Prince Ephraim? ¶ ⟨0009⟩ ...What are you hiding? ¶ ⟨000C⟩ ...What are you talking about? We are in the middle of a battle, you know. ¶ Pay less attention to me and more to our enemies! ¶ ⟨0009⟩ No, no, Forde. Give it up. Come on--let me see it. ¶ ⟨000C⟩ ...Fine. ¶ ⟨0009⟩ ...What is that? Is that a painting? ¶ ⟨000C⟩ This? No, no... No, it's a topographic map! Yes. ¶ For strategy. We need to plot out our strategy, don't we? ¶ During battles, I like to look at this map and analyze enemy lines... ¶ ⟨0009⟩ But...that's clearly a landscape painting. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Did you paint this? ¶ ⟨000C⟩ Er... Yes. A long time ago. ¶ ⟨0009⟩ This is impressive, Forde. You're good with both a sword and a brush! ¶ You know, when Eirika and I were young, we'd sneak out for long horse rides. ¶ We used to watch the sunset sink behind the mountains while we talked for hours. ¶ Your painting reminds me of those days. ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ Prince Ephraim... ¶ ⟨0009⟩ But...during a battle probably isn't the right place to indulge your hobby. ¶ What if something happened to you? ¶ ⟨000C⟩ I'm no fool, Prince Ephraim. I always stay alert on the battlefield. ¶ I'll cut down any enemy that crosses my path. Well, Prince... Good luck! ¶ ⟨000C001100070009⟩ Heh... You're all talk.
#0c6c [19段] D ⟨00090010@0114000C0010@01160009⟩ So, Forde... Not goofing around today, are you? ¶ ⟨000C⟩ Of course not! I never fool around in a battle. ¶ ⟨0009⟩ ...Yes, but only in battle. ¶ Next to Franz, you seem like you're always half asleep. ¶ ⟨000C⟩ You surely understand how difficult it is to be compared with one's siblings. ¶ Next to you, the princess seems so kind and thoughtful. And caring, too! ¶ ⟨0009⟩ I see your point. Yes, it's rough being held to your sibling's standards. ¶ ⟨000C⟩ Isn't it, though? So let's stop all this and get back to the fighting. ¶ ⟨0009⟩ ...Although... ¶ ⟨000C⟩ Hm? ¶ ⟨0005⟩ What is it, Prince Ephraim? ¶ ⟨0009⟩ ...Eirika has never been far from my side--in good times and bad. ¶ Without her...I'm not sure I could lead my people back from this disaster. ¶ ⟨000C⟩ ...I think I understand what you mean, Prince. ¶ When we lost our parents, I was shattered. Franz helped me get back on my feet. ¶ If I didn't have his help then, I don't know where I'd be today... ¶ ⟨0009⟩ We are who we are now because they have always stood by us. ¶ ...Let's end this war quickly, Forde. For them. Especially for them. ¶ ⟨000C⟩ ...Yes.
#0c6d [28段] D ⟨00090010@0114000C0010@01160009⟩ How are you doing, Forde? ¶ ⟨000C⟩ Me? Oh, I'm fine as long as I've got a sword in my hand. ¶ ⟨0009⟩ ...Oh, by the way, Forde. ¶ When you have some time, would you show me your painting again? ¶ ⟨000C⟩ You'd like to see it? Why the sudden interest, Prince? ¶ ⟨0009⟩ The scene you painted, it's the Renais we once knew... ¶ Those magnificent fields and tranquil farming villages... ¶ When I look at it, I can forget, for a second, that we're on a battlefield. ¶ I want to restore the Renais you painted. ¶ I want to restore these landscapes that fill me with joy looking at them. ¶ I wanted to see the painting again so that I could carry it with me in my heart. ¶ ⟨000C⟩ If you like it, Prince Ephraim, I'd be honored if you would take it. ¶ ⟨0009⟩ ...Really? Are you sure, Forde? ¶ ⟨000C⟩ Yes, of course. Please take it. ¶ ⟨0009⟩ Thank you, Forde! It is truly beautiful. ...Did you study painting? ¶ ⟨000C⟩ No. I just... When we were young, I would paint for Franz. ¶ ...Our father spent much time away, and Franz wept every night, missing him. ¶ But I was just a child, too. I didn't know how to make him stop crying. ¶ One day, I showed him a drawing that I'd made of our parents... ¶ And Franz stopped crying. I've been painting ever since... ¶ ⟨0009⟩ ...I see... ¶ ⟨000C⟩ ...I've a thought... In exchange for this painting, there's something you can do. ¶ ⟨0009⟩ ...What is it, Forde? ¶ ⟨000C⟩ Once you've achieved your goal, once you've restored Renais to the way it was... ¶ Can I have a vacation? ¶ ⟨0009⟩ Is rest all you ever think about? If you want that vacation, earn it! ¶ ⟨000C⟩ Right, right. I'll just keep risking my life protecting you then, Ephraim. ¶ ⟨0009⟩ You do that. I'm counting on you, Forde.
#0c6e [35段] D ⟨00090010@0114000C0010@0126000C⟩ ...Ephraim. ¶ ⟨0009⟩ Myrrh! I'm happy to see you. ¶ You're still so young. Don't push yourself too hard today, all right? ¶ ⟨000C⟩ I won't... ¶ I have a favor to ask. Do you have time for me? ¶ ⟨0009⟩ What is it, Myrrh? ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Don't be nervous, Myrrh. You can ask me anything. ¶ ⟨000C⟩ Ephraim... ¶ May I call you... brother? ¶ ⟨0009⟩ Wha... What? ¶ Myrrh... What's come over you? ¶ ⟨000C⟩ ...I was watching you and Eirika together. ¶ You looked so close. ¶ ⟨0009⟩ Of course we're close. She is my sister, after all. ¶ ⟨000C⟩ I envy her. ¶ I...wish that I had a brother like you. ¶ That's why I ask... Even if just for this journey... ¶ Please be my brother. ¶ ⟨0009⟩ I don't know what to say... ¶ I wasn't expecting you to ask anything like that... ¶ ⟨000C⟩ No...? ¶ I'm sorry. I should not have asked... ¶ ⟨0009⟩ Oh... No, Myrrh... Wait. ¶ I'm not saying no. ¶ ⟨000C⟩ So, it's all right? ¶ ⟨0009⟩ Uhhh... Sure. ¶ Of course. ¶ ⟨0006⟩ If it will make you happy. ¶ ⟨000C⟩ Yes... It does. ¶ I'll come speak with you again soon...Brother. ¶ ⟨000C001100060009⟩ Oh, my... ¶ Eirika... Myrrh... ¶ How can I say no to that look? ¶ I guess sisters are my weakness.
#0c6f [35段] D ⟨00090010@0114000C0010@0126000C⟩ Hello...Big Brother. ¶ ⟨0009⟩ ... ¶ Myrrh, don't you find that to be a little awkward? ¶ ⟨000C⟩ ...Is it? ¶ ⟨0009⟩ I mean... You're a dragon, correct? ¶ And if I'm right, you're also far older than I am... ¶ ⟨000C⟩ That's correct... ¶ So, should I be your big sister? ¶ ⟨0009⟩ Well, that doesn't seem right, either. ¶ You look so much younger than I do. That would be odd... ¶ ⟨000C⟩ I am...very old. ¶ Perhaps mother? I...don't like grandmother. ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ ...Let's not dwell on this. Sister will be fine. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ Well. Did you have something you wanted to ask me? ¶ ⟨000C⟩ I did... ¶ You see, Brother, I have a favor to ask of you. ¶ ⟨0009⟩ Yes? ¶ ⟨000C⟩ In the forest...I was always with my father. ¶ Even when I slept, he was there, watching over me. ¶ ⟨0009⟩ Yes? ¶ ⟨000C⟩ So...Brother. ¶ Would you...stay with me at night and watch over me? ¶ ⟨0009⟩ No! ¶ Myrrh, I understand your insecurity, but this simply is not acceptable. ¶ Especially when we are on the march. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Oh, don't look so sad. ¶ ⟨0002⟩ When you see Eirika next, why don't you ask her? ¶ I'm sure she will agree. ¶ If you and I are brother and sister, then surely you and she are sisters, too. ¶ How does that sound? ¶ ⟨000C⟩ Yes... I'll do that. ¶ Thank you, Brother.
#0c70 [32段] D ⟨00090010@0114000C0010@01260009⟩ Hey, Myrrh... ¶ When this war is over... What will you do? ¶ Have you thought about where you will go? ¶ ⟨000C⟩ ... ¶ I've lived in Darkling Woods ever since I was a child. ¶ I think that I shall spend the rest of my life there. ¶ ⟨0009⟩ On your own? ¶ Do you have anyone waiting for you in the forest? ¶ ⟨000C⟩ I... I am on my own now. ¶ But you need not worry. I am a dragon, after all. ¶ ⟨0009⟩ ... ¶ I've been thinking, Myrrh. ¶ If you would like, you can live with us in Renais. ¶ ⟨000C⟩ What? ¶ ⟨0009⟩ When this war is over... When we restore peace to Magvel... ¶ Eirika and I will be going back to Renais to lead our people. ¶ Would you like to live in the castle? With us? ¶ ⟨000C⟩ Oh, but... ¶ I would not want to inconvenience you. ¶ ⟨0009⟩ It's nothing you need worry about. Castle Renais is a vast place. ¶ I'm sure we could spare a room for a small girl like you. ¶ And besides, you are my sister, right? ¶ Family should stay together, don't you think? ¶ ⟨000C⟩ ... ¶ But...you must not forget that I am a dragon. ¶ I must think about it. ¶ I would love to, but... perhaps I shouldn't, and so... ¶ I must think about it. ¶ ⟨0009⟩ As you wish. ¶ ⟨000C⟩ But... ¶ Thank you for the offer. It makes me very happy. ¶ Thank you, Brother.
#0c71 [19段] D ⟨00090010@0114000C0010@0122000C⟩ Oh, Ephraim! ¶ Why are you here? Do you not have somewhere to be? ¶ ⟨0009⟩ I'm sorry? ¶ ⟨0005⟩ What do you mean? ¶ ⟨000C⟩ Why don't you go fight someone or break down a wall or something? ¶ ⟨0009⟩ We all have our roles to play in this battle. I'm waiting for the right moment. ¶ ⟨000C⟩ Are you speaking honestly with me? ¶ Are you not simply making an excuse so that you have time to chat with me? ¶ ⟨0009⟩ ...There's no glory in dragging out a war without good reason. ¶ ⟨000C⟩ It does me good to hear that. ¶ If you or any of your good men are injured, come to me at once. ¶ I'll wait for you here, and I'll heal your wounds swiftly. ¶ ⟨0009⟩ Yes, well, that's why you're here, isn't it? We're counting on you. ¶ We fight with confidence only because we have your healing skills. ¶ ⟨000C⟩ Naturally! ¶ And today, I will serve you as well as I can, as always. ¶ Watch for me! ¶ ⟨000C001100070009⟩ She seems so reliable... and SO assertive! ¶ Are women of Rausten  all like that?
#0c72 [20段] D ⟨00090010@0114000C0010@0122000C⟩ Ephraim, wait a minute. ¶ ⟨0009⟩ Yes? ¶ ⟨000C⟩ I've heard such interesting things about you from so many people. ¶ I thought it best to ask directly: You are a reckless man, are you not? ¶ It seems an attitude unbefitting a commander, wouldn't you say? ¶ ⟨0009⟩ Don't speak to me that way. ¶ If I can save a life by taking a risk myself, I'll do it. ¶ This is war, and war is risky. I have no problem with that. ¶ ⟨000C⟩ ...Oh, dear. ¶ I'll bet your body is just covered with scars under that armor, isn't it? ¶ I can heal them all for you. Let me see them. ¶ ⟨0009⟩ Thanks. Let's see... ¶ ⟨00150006000C0080@000E000C⟩ Oh! ¶ Oh... Oh my! ¶ Wh-what are you doing? ¶ ⟨0009⟩ I have to take my armor off if I'm going to show you the scar on my shoulder-- ¶ ⟨000C⟩ Cad! Beast! Pervert! Devil! ¶ I simply will NOT allow you to take advantage of me in my confused state! ¶ ⟨0009⟩ Conf-- What!? ¶ Wait, L'Arachel! What about my scars...?
