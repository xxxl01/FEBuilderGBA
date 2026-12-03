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

#0a74 [3段] D ⟨00090010@013A0009⟩ Argh... ¶ It can't be...I... ¶ You can't have my gold... It's all...mine...
#0a75 [3段] D ⟨00080010@013B0008⟩ Rausten knights?! ¶ That means Caellach's-- ¶ Curses... All troops! Retreat at once!
#0a76 [2段] D ⟨00080010@016B0008⟩ Rausten knights?! ¶ No... All troops! Retreat at once!
#0a77 [1段] D ⟨00090010@016F0009⟩ Forward the lances! Show them the might of Rausten!
#0a78 [4段] D ⟨000A0010@0102000A⟩ The Knights of Rausten! ¶ Just as L'Arachel said... Reinforcements have arrived in Jehanna! ¶ ⟨000E0010@0122000E0080@000A0008⟩ What I'd like to know is what took them so long! ¶ However, it seems that all has worked out in the end.
#0a79 [19段] D ⟨000A0010@012200080010@0123000B0010@0102000F0010@016F000F0080@000F001C000D⟩ Princess! Knights of Rausten, 2nd battalion, reporting for duty! ¶ ⟨000A⟩ Well done. You may lift your eyes. ¶ ⟨000B⟩ Princess? L'Arachel, you're a-- ¶ ⟨000D0080@0011000A⟩ What? Oh, you mean... ¶ Don't be silly. This is nothing. Please don't concern yourself. ¶ ⟨0008⟩ I do believe, milady, that your disguise has been penetrated. ¶ ⟨001D000A⟩ Oh...I suppose there's naught to be done about it now. ¶ ⟨0002⟩ Very well, Eirika. You've found me out! ¶ The beauteous wanderer who's been your boon companion is none other than... ¶ the jewel of the theocracy of Rausten, Princess L'Arachel herself! ¶ I was acting under divine order to strike down evil in this land. ¶ ⟨000B⟩ ...... ¶ Is that so? But why did you... ¶ ⟨001C000F0080@000F000D⟩ The truth is... ¶ The princess was enflamed by the words of the court troubadour, Saaga... ¶ She forced us to allow her to journey forth anonymously on a quest for justice. ¶ ⟨000B⟩ I-I see... ¶ ⟨001D000D⟩ Princess. ¶ This is from King Mansel.
#0a7a [16段] D ⟨000A0010@012200080010@0123000B0010@0102000A⟩ What's this? War funds? ¶ Oh, what a grand uncle. He's just so thoughtful. ¶ ⟨0015000A⟩ Princess Eirika of Renais. Rausten will not yield to Grado. ¶ Together, let us defeat the empire in the name of righteousness! ¶ ⟨0080@0004000D0010@0104000D⟩ Princess Eirika. Prince Innes. I've received word from the front. ¶ The palace of Jehanna was attacked by Grado forces and has surrendered. ¶ ⟨0080@000400080010@010F0008⟩ What? How did that... ¶ ⟨000B⟩ And the queen? Is she safe? ¶ ⟨000D⟩ That remains unknown. ¶ ⟨0008⟩ She may yet live. We must hurry. ¶ ⟨000D⟩ The palace has already been occupied by imperial troops. ¶ The Grado army is being led by Lyon, the imperial prince. ¶ ⟨000B⟩ Lyon?! ¶ ⟨000A⟩ What is it, Eirika? ¶ ⟨000B⟩ It's nothing... ¶ ⟨0002⟩ ...Lyon...
#0a7b [16段] D ⟨000A0010@0122000B0010@0102000F0010@016F000F0080@000F000D⟩ Princess! Knights of Rausten, 2nd battalion, reporting for duty! ¶ ⟨000A⟩ Well done. You may lift your eyes. ¶ ⟨000B⟩ Princess? L'Arachel, you're a-- ¶ ⟨001C000D0080@0011000A⟩ What? Oh, you mean... ¶ ⟨0002⟩ Oh, there's no point in this charade any longer... You're right! ¶ The beauteous wanderer who's been your boon companion is none other than... ¶ the jewel of the theocracy of Rausten, Princess L'Arachel herself! ¶ I was acting under divine order to strike down evil in this land. ¶ ⟨000B⟩ ...... ¶ Is that so? But why did you... ¶ ⟨000F0080@000F000D⟩ The truth is... ¶ The princess was enflamed by the words of the court troubadour, Saaga... ¶ She forced us to allow her to journey forth anonymously on a quest for justice. ¶ ⟨000B⟩ I-I see... ¶ ⟨001D000D⟩ Princess. ¶ This is from King Mansel.
#0a7c [16段] D ⟨000A0010@0122000B0010@0102000A⟩ What's this? War funds? ¶ Oh, what a grand uncle. He's just so thoughtful. ¶ ⟨0015000A⟩ Princess Eirika of Renais. Rausten will not yield to Grado. ¶ Together, let us defeat the empire in the name of righteousness! ¶ ⟨0080@0004000D0010@0104000D⟩ Princess Eirika. Prince Innes. I've received word from the front. ¶ The palace of Jehanna was attacked by Grado forces and has surrendered. ¶ ⟨0080@000400080010@010F0008⟩ What? How did that... ¶ ⟨000B⟩ And the queen? Is she safe? ¶ ⟨000D⟩ That remains unknown. ¶ ⟨0008⟩ She may yet live. We must hurry. ¶ ⟨000D⟩ The palace has already been occupied by imperial troops. ¶ The Grado army is being led by Lyon, the imperial prince. ¶ ⟨000B⟩ Lyon?! ¶ ⟨000A⟩ What is it, Eirika? ¶ ⟨000B⟩ It's nothing... ¶ ⟨0002⟩ ...Lyon...
#0a7d [13段] D ⟨00090010@013B000C0010@0143000C⟩ Hey, Aias. ¶ ⟨0009⟩ Caellach... ¶ ⟨000C⟩ That was something awful. ¶ I never expected to see you get beaten so roundly. ¶ ⟨0009⟩ Yes. It was a complete failure. ¶ The Rausten knights arrived far more quickly than I'd anticipated. ¶ But it doesn't matter, does it? Whether I won or lost? ¶ You were planning on abandoning me from the start, weren't you? ¶ ⟨000C⟩ ...Yeah, sorry. ¶ I'm not going to let things end for me here. ¶ I want to rise... To climb higher and higher. ¶ ⟨0002⟩ I will not be chained to my past. I will not be chained to you. ¶ I truly apologize, but you die here. Good-bye, my friend.
#0a7e [27段] D ⟨00090010@0106000C0010@01190009⟩ Oh, who are you? ¶ ⟨000C⟩ What? What? ¶ ⟨0009⟩ Are you one of the locals? This is a dangerous spot. You should hide. ¶ Here, come with me. ¶ ⟨000C⟩ But... But I'm... ¶ ⟨0009⟩ I'm Franz, a Knight of Renais. ¶ What's your name? What are you doing here? ¶ ⟨000C⟩ I-I'm Amelia. ¶ I'm... Actually, I'm a Grado soldier. I'm supposed to be fighting you. ¶ ⟨0009⟩ Really? ¶ So, uh, you're my enemy? ¶ ⟨000C⟩ ...I guess... ¶ Are you... ¶ Are you going to make me your prisoner?! ¶ ⟨0009⟩ No! No, I wouldn't do that. ¶ But...this is a problem. ¶ ⟨000C⟩ What should we do? ¶ ⟨0009⟩ First of all, you must listen to me and do as I say. ¶ We'll talk to Princess Eirika later. ¶ ⟨000C⟩ What? NO! ¶ My commander told me Eirika's a cruel and merciless fiend who-- ¶ ⟨0009⟩ Oh, that's utter nonsense. ¶ I've never heard the princess utter an unkind word to anyone. ¶ I understand why you're frightened. You think we're the enemy. ¶ But if you'd only trust me... Will you come with me? ¶ ⟨000C⟩ Mm... ¶ Well, all right. I'll trust you, Franz.
#0a7f [26段] D ⟨00090010@0102000C0010@01190009⟩ Who are you? ¶ ⟨000C⟩ What? What? ¶ ⟨0009⟩ Are you from around here? ¶ You should find someplace to hide. These men are after me. It's not safe. ¶ ⟨000C⟩ But... But I'm... ¶ ⟨0009⟩ Yes? ¶ ⟨000C⟩ I'm a Grado soldier. I'm here to stop the princess of Renais... ¶ ⟨0009⟩ Huh? ¶ You're with Grado? ¶ ⟨000C⟩ And you're Princess Eirika? ¶ But the commander said Eirika's a cruel and merciless fiend... ¶ ⟨0009⟩ What? No, I'm... ¶ ...I don't know what Grado's officers have been telling you, but... ¶ Our two countries are at war, so I suppose they can say what they want. ¶ ⟨000C⟩ ...Mistress Eirika... ¶ I, uh, I surrender. I won't fight you. ¶ ⟨0009⟩ Huh? ¶ ⟨000C⟩ I became a soldier because I admired General Duessel's sense of honor. ¶ But the general has been very opposed to this war from the beginning... ¶ And now I see you, and you look so sad about all of this. ¶ I don't know what's right anymore. ¶ ⟨0002⟩ I'm just a soldier, but I want to decide for myself. ¶ I want to understand the truth myself, to see it with my own eyes. ¶ ⟨0009⟩ ...I see. ¶ So...does this mean you're coming with us? I suppose I should ask your name then. ¶ ⟨000C⟩ Amelia. Amelia of Silva.
#0a80 [34段] D ⟨00090010@0102000C0010@0113000C⟩ You're Eirika, aren't you? ¶ ⟨0009⟩ And you're... ¶ ⟨000C⟩ You don't know me, but you know my brother well enough. I'm Cormag. ¶ I'm the brother of Glen, general of the Grado army, whom you killed. ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ This is no longer war, and this is not a battlefield. ¶ This is a duel, and I fight to avenge my brother. ¶ He died in combat, and I'll not foul his name by murdering you unarmed. ¶ ⟨0002⟩ But I will have vengeance. ¶ ⟨0009⟩ Hold! What is the meaning of this? ¶ Glen... Are you telling me General Glen is dead? ¶ ⟨000C⟩ Do not play me for a fool! You will not... ¶ Your lies do nothing but stain your honor. Nothing more. ¶ ⟨0009⟩ You've got it wrong! You're making a mistake. ¶ Your brother and I never fought. ¶ He lowered his lance and left the battlefield to confront your emperor. ¶ ⟨000C⟩ ...My brother? ¶ You lie! Where is your proof? ¶ ⟨0009⟩ I've no proof. But... ¶ Here are the words he spoke to me. ¶ He told me he believed I possessed a gentle heart when we met before. ¶ He said I had not lost that quality... ¶ ⟨000C⟩ ...... ¶ I see... Those are indeed my brother's words. ¶ But then who? Who benefits from-- ¶ ⟨0002⟩ ...Ah! ¶ ...Valter! ¶ ⟨0009⟩ What is it? ¶ ⟨000C⟩ ...Princess Eirika of Renais. ¶ I would be your ally. ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ I don't care why you're fighting. I've no interest in your goals. ¶ ⟨0002⟩ I want nothing but revenge, and I will have it. ¶ If I can kill Valter with these two hands, what care I if Grado brands me traitor?
#0a81 [19段] D ⟨00090010@012D000C0010@0150000C⟩ ...I yield. The point is yours, Eirika. ¶ You're swift, aren't you? Compared to you, I'm-- ¶ I've been bested at fencing by a woman. Pitiful crown prince, am I not? ¶ ⟨0009⟩ That's not true... ¶ ⟨000C⟩ Oh, no, Eirika. It is. The people need a strong ruler. ¶ They don't want a weakling like me. They want the strength you and Ephraim share. ¶ ⟨0002⟩ My body is frail. I prefer to spend my time locked away in the castle, reading... ¶ I think my father would be better served if someone else took my place. ¶ I'm sure all of our retainers feel the same... ¶ ⟨0009⟩ You're wrong, Lyon. ¶ An emperor without compassion will never hold the people's love. ¶ And one day, your compassion will surely save us all. ¶ I believe that. ¶ ⟨000C⟩ Eirika... Thank you. ¶ ⟨0002⟩ Yes. I...I will do my best. ¶ Even though I lack your strength, there must be some good I can do. ¶ ⟨0009⟩ There is. ¶ ⟨000C⟩ By the way, Eirika... ¶ If it please you, would you accept this?
#0a82 [14段] D ⟨00090010@0102000C0010@0104000C⟩ Princess Eirika? Is there something wrong? ¶ ⟨0009⟩ N-no. It's nothing. ¶ ⟨0080@0004000C⟩ Jehanna Hall has been completely occupied by Grado soldiers. ¶ I'm sorry to report that Queen Ismaire is already... ¶ ⟨000C0011000B0010@010F000B⟩ And the one giving orders to the troops in the palace is Crown Prince Lyon? ¶ ⟨000D0010@0122000D⟩ What is there to give us pause? ¶ Should we not storm the palace and retake it by strength of arms? ¶ ⟨000B⟩ Frelia's spy network reports that Prince Lyon is an initiate of dark magic. ¶ If this is true, even approaching him will be a serious challenge. ¶ I'd heard the prince dislikes violence. However, it could all have been a ruse. ¶ ⟨0009⟩ ...... ¶ ⟨000B⟩ Still, if we don't retake the palace, we've no hope of defeating Grado. ¶ We must rescue the queen, no matter the cost... ¶ ⟨0009⟩ I understand. Let's go!
