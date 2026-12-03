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

#0c73 [30段] D ⟨00090010@0114000D0010@0122000D⟩ ... ¶ ⟨0009⟩ L'Arachel... ¶ You don't have to be so defensive. Why don't you come talk to me? ¶ ⟨000D⟩ ...That depends. You're not going to try to attack me again, are you? ¶ You won't go ripping the armor from your...well-toned body, will you? ¶ ⟨0009⟩ L'Arachel... That was all just a simple misunderstanding. ¶ But I apologize if I offended your sensibilities in removing my armor. ¶ ⟨000D0080@000E000C⟩ Well, I suppose I can forgive you for this one indiscretion. ¶ I wasn't prepared. I've never seen a man's naked body before... ¶ ⟨0009⟩ Naked... I was only showing you the scar on my shoulder, like you asked! ¶ ⟨000C⟩ A naked shoulder is a big deal! ¶ I was so shocked. Why, I could hardly sleep at all that night! ¶ ⟨000C⟩ @0080@001E ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ ...? ¶ What's wrong, L'Arachel? You seem different somehow. ¶ ⟨000C⟩ @0080@001C ¶ ⟨000C⟩ N-no. Everything is fine... ¶ Please don't look at me in such a vulgar, leering way. ¶ I find it very inappropriate. ¶ ⟨0009⟩ Oh, I'm sorry. I had no idea. I certainly would never-- ¶ ⟨000C0080@000E000C⟩ What!? ¶ Are you saying that you do not find me attractive? ¶ ⟨0009⟩ No! I... What do you want me to say? ¶ ⟨000C⟩ How can you be so calm at a time like this? Don't you see what you've done!? ¶ Ahhhh! I'm so frustrated! ¶ Don't you ever forget this, Ephraim! ¶ I hope that, someday, some girl comes along and gets YOU all rattled, too! ¶ ⟨000C001100070009⟩ ...I just do NOT get her. ¶ She is rather cute, though.
#0c74 [29段] D ⟨00090010@0125000C0010@0114000C⟩ Duessel, can we speak? ¶ ⟨0009⟩ Oh, Prince Ephraim. Of course, my friend. ¶ ⟨000C⟩ I feel I should apologize for making you side against Grado in this. ¶ ⟨0009⟩ Bah. What nonsense! ¶ Please, use me however you would to end this war. ¶ ⟨000C⟩ I want you to know how honored I am to fight at your side again. ¶ Show me a little of your skill with the spear, like when you taught me. ¶ ⟨0009⟩ Hmm... ¶ Ephraim, your skills have grown significantly since then. ¶ Why, the first time I met you, you could hardly hold a spear! ¶ I couldn't even bring myself to lie and say you weren't THAT bad! ¶ ⟨000C⟩ ...There's no need to be cruel! I realize how helpless I was then. ¶ ⟨0009⟩ Let me finish! Even then, your strong will was most impressive. ¶ On your first day wielding a spear, you chose to challenge ME! ¶ I remember how enthusiastic your attack was. You were determined to win. ¶ But...you were destined to lose that day. Still, I was quite shocked. ¶ You weren't trying to learn my skill. You were trying to steal it from me! ¶ And I thought an apprentice was supposed to be obedient to his master. ¶ ⟨000C⟩ When you fight, you must respect your opponent, not obey him. ¶ ...Besides, you knocked me out so quickly, I hardly touched you. ¶ ⟨0009⟩ I never dreamed of testing my skills against a prince of Renais. ¶ After that match, though... Oh, I changed my mind. ¶ I knew it would be interesting to teach my skills to someone like you. ¶ ⟨000C⟩ Now, you're the one speaking nonsense! ¶ Ah, I know... ¶ Let's duel again after this battle! ¶ I'm older now, better trained. I'm sure I can beat you this time. ¶ ⟨0009⟩ Hmmm... Yes, fine. ¶ I'd like to see if you've been keeping up with your training.
#0c75 [12段] D ⟨00090010@0114000C0010@0125000C⟩ ... ¶ ⟨0009⟩ Duessel, do you have a moment? ¶ ⟨000C⟩ Oh, Ephraim. Of course. ¶ ⟨0009⟩ ...Were you thinking about Grado just now? You looked distracted. ¶ I wonder, was it the wrong decision to send you fighting against Grado? ¶ ⟨000C⟩ ...You've no need to worry. My reasons for leaving Grado are my own. ¶ It doesn't matter who I'm fighting. My resolve won't be weakened. ¶ ⟨0009⟩ That is good to hear... Actually, I'm here for a rematch. ¶ I have no idea how you beat me last time, but this time, I can do it! ¶ ⟨000C⟩ Hmm. It looks like you haven't learned your lesson yet. ¶ You know, they used to call me Obsidian. I was one of the Imperial Three. ¶ I'm not about to let a young punk like you best me at the spear!
#0c76 [35段] D ⟨00090010@0114000C0010@01250009⟩ Phew... ¶ ⟨000C⟩ Nicely done, Ephraim. ¶ There's nothing left for me to teach you, it seems. ¶ ⟨0009⟩ That's utter nonsense. I still have much to learn from you, Duessel. ¶ I intend to be the greatest spearman Magvel has ever known. ¶ I gave up on swords after seeing how they fare against spears. ¶ Sword, axe, spear, bow...and even magic. I've seen them all. ¶ The spear always comes out on top. And I want mine to be the best spear around. ¶ ⟨000C⟩ Hm... That's a bold statement. ¶ But you may yet be the one who can prove it true, lad. ¶ ⟨0009⟩ ...I thank you, Duessel. ¶ It's only because of the skills you gave me that I'm alive and here now. ¶ Our countries were friends, but you taught me like family... ¶ ⟨000C⟩ I am a warrior. All I can do is improve my skills and pass them on to a student. ¶ And if you best me using the skills that I taught you, well... ¶ That's just the nature of war. The young surpass the old. ¶ And I am glad to be fighting at the side of such a worthy student. ¶ ⟨0009⟩ Duessel... ¶ ⟨000C⟩ I know that I've been branded a traitor. I'm prepared for that. ¶ But I do have one regret... ¶ I regret that I betrayed my emperor... ¶ ⟨0009⟩ You never betrayed him. ¶ You remain as loyal to him now as when you swore your oaths. ¶ No, it is Grado who has betrayed the ideals it once held dear. ¶ ⟨0002⟩ And now, as then, you are my teacher. Nothing has changed. ¶ No, you are no traitor. If anything, you are the last true man of Grado. ¶ ⟨000C⟩ Ephraim... ¶ Hm... Yes. A student should not inspire his teacher. ¶ Ephraim. Be strong. Remain true. ¶ Believe in yourself, and act in accordance with your beliefs. ¶ ...No matter what happens, be a strong king. ¶ ⟨0009⟩ Yes, you needn't worry about that. ¶ Such has been my intention since the day I first held this spear. ¶ No matter what the future holds... I'm never going to change. ¶ I will let my faith and my beliefs drive my every action as king.
#0c77 [17段] D ⟨00090010@0114000C0010@012C000C⟩ Oh, Ephraim! ¶ I'm so glad to see you. ¶ ⟨0009⟩ Tana, you should pull back to a safer location. ¶ What would we do if you were attacked by archers? ¶ ⟨000C⟩ But...I want to go where you go. ¶ I feel safer when I'm close to you, Ephraim. ¶ ⟨0009⟩ I'm sorry, but I won't be able to protect you if I get into a duel. ¶ I have to focus on fighting our enemies. ¶ ⟨000C⟩ Oh, no... Please, Ephraim, don't speak to me like that. ¶ I've trained with Frelia's finest pegasus knights. I can fight, too! ¶ ⟨0009⟩ But... ¶ ⟨000C⟩ I'm sorry if I've been following you too closely lately... ¶ But I promise that I won't be a burden. I'll work my hardest. ¶ So, please! ¶ Don't make me stay behind and wait for you. ¶ ⟨0009⟩ Tana... ¶ All right. If it's what you want. We'll go together.
#0c78 [26段] D ⟨00090010@0114000C0010@012C000C⟩ Ephraim, do you remember when we first met? ¶ ⟨0009⟩ ...Ah, of course! It was at Castle Frelia, wasn't it? ¶ Eirika and I had been invited to visit for your birthday celebration. ¶ ⟨000C0080@000E000C⟩ Oh, I'm so glad you remembered! ¶ ⟨0009⟩ King Hayden seemed so delighted that we'd come to visit. ¶ I think that was the first time I met Innes, too. ¶ ⟨000C⟩ So, Ephraim, what did you think of the dress I was wearing? ¶ ⟨0009⟩ I... Hm... ¶ I'm sorry, but I don't think I got a good look at it at the time. ¶ Perhaps you don't remember, but as soon as I arrived, Innes challenged me. ¶ We ended up having an archery match right when the party began. ¶ I think Innes won that match. ¶ ⟨000C⟩ Do you remember my hair? I was so happy with it! ¶ ⟨0009⟩ Your...hair? Uh... ¶ Well, right after our archery match, Innes challenged me to the spear. ¶ I think I won that match! ¶ ⟨000C⟩ I'll bet you don't even remember what I said afterward! ¶ ⟨0009⟩ Er, Innes can be persistent. After spears, we moved on to jousting. ¶ That time, I think it was... ¶ ⟨000C0080@000E000C⟩ Oh, you! You only remember what happened with my brother! ¶ You don't care about me at all, do you!? ¶ ⟨0009⟩ Oh, no, no! That's not true. It's just... ¶ ⟨000C⟩ Fine! Why should I care about you when you can't even be bothered to care about me? ¶ You just keep having fun with my brother and don't pay me any mind at all! ¶ ⟨000C00110009⟩ Tana, wait a minute! Hey! Don't go off on your own! ¶ ...What is she so upset about?
#0c79 [37段] D ⟨00090010@0114000C0010@012C000C⟩ Hello, Ephraim. Shall we take a break together? ¶ ⟨0009⟩ Well, you're in a better mood today! ¶ ⟨000C⟩ Huh? What do you mean? ¶ ⟨0009⟩ Oh, nothing. Never mind. ¶ So, uh, what can I do for you? ¶ ⟨000C⟩ Eirika helped me prepare lunch. I haven't tried it yet, but I'm sure it's delicious. ¶ Would you like to eat with me? ¶ ⟨0009⟩ ...Tana. This is a battlefield. ¶ It's all right to take a break, but let's not let our guards down. ¶ ⟨000C⟩ ... ¶ You're always like that. ¶ You're so stiff and formal and detached all the time. ¶ ⟨0009⟩ Tana... What's the matter with you? ¶ You've been acting so odd lately. ¶ ⟨000C⟩ Yes, I am acting funny. And it's all your fault, Ephraim! ¶ Whenever I try to talk to you, you always keep your distance! ¶ No matter how hard I try, you never open up to me. ¶ ⟨0009⟩ That's not true... ¶ ⟨000C⟩ Is there someone else? ¶ ⟨0009⟩ What...? ¶ ⟨000C⟩ It's just... ¶ You never pay any attention to me. You never have... ¶ It makes me so sad. ¶ All I want to do is be near you more and more. ¶ ⟨0009⟩ ... ¶ Tana, you're still just a child at heart, aren't you? ¶ ⟨000C⟩ Ephraim! Don't talk about me like that... ¶ ⟨0009⟩ No, I meant it as a compliment. ¶ Because you're so young, your words have such a simple, honest purity... ¶ I do appreciate your affection. ¶ ⟨000C⟩ Ephraim... ¶ Do you think you could make more time for me, so we can chat? ¶ ⟨0009⟩ Yes...of course. ¶ But we don't have the luxury to stop and chat on the battlefield. ¶ We have an obligation to end this war first. Let's go. ¶ ⟨000C⟩ Yes, all right. ¶ I'll see you later. I'm looking forward to it.
#0c7a [16段] D ⟨00090010@0104000C0010@0106000C⟩ General! ¶ ⟨0009⟩ Franz. How are you holding up? ¶ ⟨000C⟩ Fine. I may be young, but I'm every bit a Knight of Renais. ¶ I'll fight to the end to protect the princess, just like you, sir! ¶ ⟨0009⟩ Good, good! That's the spirit! ¶ You know, you're looking much improved from when we set out. ¶ ⟨000C⟩ Hm. Do you really think so, General? ¶ ⟨0009⟩ Oh, definitely. You seem much more sure of yourself. All doubt has left your face. ¶ By the time you reach my age, you'll be the finest spear- and swordsman around. ¶ ⟨000C0080@000E000C⟩ Honestly? Sir, do you really believe that? ¶ ⟨0009⟩ ...I do... But we are in a battle right now, Franz. ¶ Concentrate on the enemies before you, and don't get too cocky. ¶ ⟨000C⟩ Yes, sir!!! ¶ You know I'd never let you down, sir! ¶ ⟨0009⟩ Don't be too eager for success. Know your limits. ¶ ⟨000C⟩ Yes, sir!
#0c7b [23段] D ⟨00090010@0104000C0010@0106000C⟩ General! ¶ ⟨0009⟩ Ah, Franz. Every time I see you, you're getting better and better. ¶ Your parry is a little stiff, but you are clearly improving. ¶ ⟨000C⟩ Are you serious? Do you really think so, sir? ¶ ⟨0009⟩ ...Why is it that, when I compliment you, you always ask me that? ¶ ⟨000C⟩ Oh, so sorry... I appreciate your praise, sir. ¶ I mean, you're General Seth, the Silver Knight. You're my hero. ¶ ⟨0009⟩ Hahaha... No more flattery, Franz. Please. ¶ ⟨000C⟩ But, General, it's true! ¶ ⟨000C0080@000D000B⟩ Do you remember when Grado's forces overran Castle Renais? ¶ Despite grave injuries, you outcharged the enemy, broke their lines, and escaped. ¶ And then, you delivered the princess, on your own, to Frelia safely. ¶ If I were you, I doubt I could have survived such a challenge... ¶ You are the only person I know who can make impossible feats possible. ¶ ⟨0009⟩ What pressure you put on me! How can I possibly fail now? ¶ You would lose all faith in me! Ah, but, Franz, you're still young. ¶ You will grow into a remarkable warrior, I have no doubt. ¶ Be confident. I'm counting on you. Train your mind and hone your skills. ¶ ⟨000B⟩ Really? Do you really think so, General? ¶ ⟨0009⟩ ...Franz... That's enough. ¶ ⟨000B0080@000E000C⟩ Oh, right! Sorry, sir! ¶ ⟨0009⟩ All right, back into the fray! Let's go, Franz! ¶ ⟨000C⟩ Yes, General! And remember, I've got your back!
#0c7d [16段] D ⟨00090010@010E000C0010@0104000C⟩ Sir Garcia. ¶ Your fighting form remains impeccable, despite your years of retirement. ¶ Fantastic... How I admire you. ¶ ⟨0009⟩ No, General Seth, I still have a long way to go. I've lost so much time. ¶ ⟨000C⟩ Sir Garcia... ¶ ⟨0009⟩ No, no honorifics. I gave up my title years ago so I could raise my son. ¶ I'm old and rusty, General. The man I am now is not fit for such fine company. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ But listen, General. ¶ I'm not finished yet! ¶ ⟨000C⟩ What do you mean? ¶ ⟨0009⟩ I'm telling you... ¶ I'm not yet done! This is not the end of me! ¶ ⟨000900110007000C⟩ ...He has a warrior's heart. ¶ Is it pride that keeps him from accepting his limitations? ¶ I'm afraid that we have awakened  an incredible warrior.
#0c7e [28段] D ⟨00090010@0104000C0010@010E000C⟩ General. ¶ ⟨0009⟩ Garcia. ¶ Did you come all this way to talk to me? I'm grateful. Thank you. ¶ ⟨000C⟩ Don't make a fuss. Might give me second thoughts before I do it again. ¶ ⟨0009⟩ Ah, right. Sorry, sir! ¶ ⟨000C⟩ Heh... ¶ You know, you remind me of myself as a young man. ¶ ⟨0009⟩ Back when you were in Renais? ¶ ⟨000C⟩ That's right. Oh, I was so ambitious then, focused on proving myself in battle. ¶ His Majesty commended my valor many times, he did. ¶ ⟨0009⟩ His Majesty always watched over us. ¶ Hardworking soldiers received words of praise to drive them to greater glories. ¶ The lazy ones, he spurred to action, giving them a reason to improve... ¶ He was a great king. He earned the trust and respect of his people. ¶ ⟨000C⟩ ...What a loss we've all suffered. ¶ ⟨0009⟩ When Castle Renais fell, it was all I could do to save Princess Eirika. ¶ I've never felt so powerless in all my time as a knight... ¶ ...I was mortified. ¶ ⟨000C⟩ ...I'm sorry. I wasn't blaming you for King Fado's death. ¶ I am the one who surrendered his duty to live a carefree life with his son. ¶ I have no right to cast blame on anyone but myself... ¶ ⟨0009⟩ Garcia, you needn't feel that way. ¶ You're fighting for Renais again, at the side of her crown prince and princess! ¶ There's no shame in that. ¶ ⟨000C⟩ General Seth... ¶ ⟨0009⟩ If you are still true to our late king, then let's win this war together. ¶ And together, we shall visit His Majesty's tomb to report our victory! ¶ ⟨000C⟩ Yes! You have my word!
#0c7f [22段] D ⟨00090010@010E000C0010@0104000C⟩ Garcia. ¶ ⟨0009⟩ Ah, General Seth! ¶ ⟨000C⟩ You seem much recovered from your poor spirits the other day. ¶ In fact, you seem quite energetic! ¶ ⟨0009⟩ I've finally accepted that I'm only ever truly alive when I'm fighting! ¶ ⟨000C⟩ Ah, now that is the great Garcia I remember from my youth! ¶ Yes, all hesitation is gone from your face. You're in rare form! ¶ ⟨0009⟩ Yes, and that hesitation is gone for good, I dare say. Except... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ To tell you the truth...I am not ashamed of the life I've lived. ¶ I'm not sorry that I abandoned my old life to raise my son. ¶ ⟨000C⟩ Sir Garcia... ¶ ⟨0009⟩ That decision made me who I am now. ¶ It's time I embraced both of these aspects of my past. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ I can only say this in hindsight, but... ¶ It is not so bad to have a family. ¶ ⟨000C⟩ Garcia, I can see it in your eyes. You don't need to tell me. ¶ ⟨0009⟩ Heh... I see! Well then, Seth. There is only one solution for it! ¶ You should marry! It will do you good to have a family to go home to. ¶ ⟨000C⟩ Ah, Garcia... ¶ You may be right, but I'm afraid it will take me some time to get there...
#0c80 [16段] D ⟨00090010@0111000C0010@01040009⟩ Oh, General Seth, how do you do? ¶ ⟨000C⟩ ...Sister Natasha, good day to you. ¶ I appreciate the care you give our wounded, but be sure to care for yourself, too. ¶ I heard about what happened the other day. It could have turned out badly... ¶ ⟨0009⟩ I'm sorry to have worried you. When I see an injured person, I must help. ¶ I seldom think of the consequences to myself. ¶ I shall be more careful in the future. ¶ ⟨000C⟩ Grado doesn't know what they've lost, Natasha. You're indispensable to us. ¶ If you were injured, our entire strategy could be slowed or lost altogether. ¶ Take care of yourself first, and worry about us later. ¶ ⟨0009⟩ Seth, you are the one who is indispensable, far more than I am. ¶ You race into danger, acting as a decoy or rescuing people alone. ¶ You're the one who is reckless. I wish you would watch yourself. ¶ ⟨000C⟩ I'm sorry. I didn't realize I'd been causing you so much worry. ¶ I promise to be less reckless. But you, don't do anything I wouldn't do. ¶ ⟨0009⟩ Yes, General. May you be guided to safety.
#0c81 [29段] D ⟨00090010@0111000C0010@0104000C⟩ Sister Natasha? Are you well? I heard you collapsed last night. ¶ Maybe you should rest more, instead of risking yourself on-- ¶ ⟨0009⟩ Oh, General Seth... I'm sorry about that... ¶ We had many wounded, and I drained myself healing them all. ¶ However, I rested well last night, and I am fully recovered. ¶ I'm sorry for giving you so much cause to worry once again. ¶ ⟨000C⟩ Oh, boy... You and Eirika... What am I going to do about you? ¶ You seem hell-bent on throwing away your lives in this conflict. ¶ ⟨0009⟩ ...Oh, I see... I always become a liability in battle. ¶ All I do is cause you worry and concern. ¶ ⟨000C⟩ You're always the first to race into battle to heal an injured person. ¶ Do you know what the others have started calling you? ¶ ⟨0009⟩ ...They're calling me names? ¶ ⟨000C⟩ They've taken to calling you the healing spirit. ¶ ⟨0009⟩ ...A healing spirit? Oh, no... I'm far from it. Why, I-- ¶ ⟨000C⟩ ...When you first joined us, I was not sure I could trust my life to you. ¶ You're from Grado, and we've seen the treacheries of which they are capable. ¶ But I've watched you, and I know now that I was wrong. ¶ I'm grateful for the kindness and compassion that you've showed us all. ¶ My men are right. You are a healing spirit, sent to rejuvenate us all. ¶ We're fortunate to have you as our friend. ¶ ⟨0009⟩ ...Friend...? ¶ ⟨000C⟩ More than a friend. You are an irreplaceable asset to our cause. ¶ ⟨0009⟩ Oh, my... I'm sorry... ¶ ...Please, return to the battle. And may you be guided to safety. ¶ ⟨000C⟩ ...Sister Natasha... ¶ If I am injured, I will not be reckless. I will race to your side. ¶ And I know that you will take care of me when that happens. ¶ ⟨0009⟩ Y-yes, of course I will! Oh, but...I hope that it doesn't.
#0c82 [29段] D ⟨00090010@0111000C0010@01040009⟩ General Seth. ¶ ⟨000C⟩ Sister Natasha. How are you? ¶ ⟨0009⟩ Well, thank you. And you? ¶ ⟨000C⟩ Yes, I'm fine. ¶ But it's only because you've been beside me as I've fought. ¶ You were always the one to heal my broken body. ¶ ⟨0009⟩ You have that wrong, General. You're the one constantly rescuing me. ¶ When I'm surrounded by enemies, when I'm separated from the others... ¶ ⟨000C⟩ Sister Natasha... Do you plan on returning to Grado someday? ¶ ⟨0009⟩ ...Yes. I must return to the temple. Our people need my services. ¶ ⟨000C⟩ Is that...what you really want? ¶ ⟨0009⟩ ...General Seth... ¶ ⟨000C⟩ Could anything sway you to stay in Renais instead? ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ General Seth, what are you... ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ I'm sorry. I'm-- ¶ I'll be more direct. Sister Natasha... ¶ When this war is over would you...come live with me? ¶ ⟨0009⟩ Oh! ¶ But, Seth... I'm a cleric. I'm sworn never to... ¶ ⟨000C⟩ I know you're a cleric. You've given your life over to a divine calling. ¶ But would the Everlasting not smile upon the love shared by its creations? ¶ ⟨0009⟩ ...Seth, I-- Yes, I believe so. ¶ ⟨000C⟩ I vow upon the sacred oaths you have sworn that I will make you happy. ¶ ⟨0009⟩ Seth... I hope you keep that promise. ¶ I'll wait for you until this war is finally at an end. ¶ ⟨000C⟩ I will keep my promise, Natasha. ¶ I will.
