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

#0bab [34段] D ⟨000A0010@011400080010@0102000B0010@0104000D0010@0126001C000A⟩ This awful darkness... ¶ ⟨0008⟩ I know... I can feel it too. ¶ ⟨000B⟩ This is Darkling Woods... ¶ It was here the heroes met the Demon King and with the Sacred Stones defeated him. ¶ I've heard the lingering energies of that battle are the source of the monsters. ¶ But I never imagined it would be as bad as this... ¶ ⟨000D⟩ It's worse than before... It's grown so much stronger. ¶ Simply standing here is a struggle... ¶ But we don't need to worry. ¶ My father is here. He'll take care of everything. ¶ ⟨0008⟩ Your father? ¶ ⟨000D⟩ Over there. ¶ On the other side of that swamp is the Black Temple of the Demon King. ¶ My father stands guard near it. ¶ This is where my father and I have lived for as long as I can remember. ¶ ⟨000A⟩ I see. So this forest is like a home to you. ¶ ⟨000D⟩ Uh-huh... ¶ I get to see Father again. I'm so happy. ¶ My foster father leads the dragon tribe. ¶ In the last great war...both of my true parents were killed. ¶ Morva took me in and raised me as though I were his own child. ¶ ⟨0008⟩ So that's how you came to live here... ¶ ⟨000D⟩ My father holds back the monsters that are born in Darkling Woods. ¶ He's so strong, and so very gentle. ¶ One day, I hope to be like him... ¶ ⟨0002⟩ ......Oh! ¶ ⟨0008⟩ Myrrh, what's wrong? ¶ ⟨0080@0004000B⟩ Princess Eirika, Prince Ephraim, we're under attack. ¶ A horde of those foul beasts is headed straight for us. ¶ ⟨000D⟩ ...... ¶ ⟨0008⟩ Myrrh, are you well? If you're ill, we should get you to-- ¶ ⟨000D⟩ No, no... It's nothing. ¶ I'll fight with you. ¶ I'll fight, and we'll drive back the dark children.
#0bad [4段] D ⟨00090010@0148000C0010@014A000C⟩ Ha ha ha ha... ¶ Riev... I'm leaving this to you. ¶ ⟨0009⟩ Heh heh heh... As you wish. ¶ Please proceed with the rites of resurrection, sire.
#0bae [10段] D ⟨00090010@01480009⟩ Heh heh heh... ¶ Soon...soon... It happens soon! ¶ The Demon King will be restored to all his former glory! ¶ And I, his faithful servant, will bask in his radiant power... ¶ Then, oh, then I will have my revenge on those who scorned me! ¶ ⟨0002⟩ The Demon King has created for me a fine weapon--a draco zombie! ¶ This fierce beast and I will guard the Black Temple's entrance. ¶ As long as we stand watch, no one will interrupt his rituals. ¶ We will drown all who dare approach in this virulent mud! ¶ Heh heh heh... Heh heh heh heh heh!
#0baf [2段] D ⟨000C0010@0126000C⟩ ...Urrgh... ¶ I'm...sorry...
#0bb0 [8段] D ⟨00090010@01480009⟩ Heh heh heh. The young lady of Rausten... ¶ The more cruel and gruesome your death, ¶ the more that cur Mansel would weep, am I right? ¶ And that would make me so very, very happy. ¶ ⟨00090011000C0010@0122000C⟩ Do you think your words will frighten me? ¶ I am the princess L'Arachel! Slaying demons is my forte! ¶ ⟨0002⟩ You who have sold your soul to the soulless... ¶ I grant you release from your wretched existence.
#0bb1 [2段] D ⟨00090010@01480009⟩ Grrr... Your eyes annoy me... ¶ Why do you not despair? Why do you not surrender?
#0bb2 [4段] D ⟨00090010@01480009⟩ Heh heh heh... ¶ Even if you defeat me, ¶ ⟨0005⟩ you're too late to stop it. ¶ The one true demon... will rise...
#0bb3 [5段] D ⟨00090010@0102000C0010@0114000C⟩ So this is the Black Temple... ¶ The Demon King is here. ¶ ⟨000C⟩ @0080@001E ¶ ⟨0009⟩ We have to stop him before he can begin the ritual. ¶ Let's waste no time, Brother.
#0bb4 [31段] D ⟨000C0010@0126000C⟩ ...... ¶ ⟨0015000C⟩ I'm sorry...Father... ¶ ⟨00090010@01020009⟩ Myrrh... What is it? ¶ ⟨000C⟩ Um... ¶ I... ¶ I just met with my father. ¶ I had not seen or spoken with him for quite a while. ¶ ⟨0009⟩ You saw your father? ¶ Then we must speak with him-- ¶ ⟨000C⟩ No... He told me he couldn't see you. ¶ He said it wasn't a good idea for him to meet so many people. ¶ As the tribal chieftain, he feels he should maintain his distance. ¶ ⟨0009⟩ Is that so... That's too bad. ¶ ⟨000C⟩ But he offered me words of encouragement and praised my efforts thus far. ¶ He told me in his kindly voice to come home to him safely. ¶ I will do my best to honor his faith in me. ¶ ⟨0009⟩ He sounds like a good father. ¶ ⟨000C⟩ He is... ¶ Mistress Eirika... I'll do all I can. ¶ For my father--and for all of you as well. ¶ I will help you, and we will defeat the Demon King. ¶ ⟨0009⟩ Are you sure you want to go with us, Myrrh? ¶ You had so wanted to be with your father... ¶ ⟨000C⟩ Yes...I'm sure. ¶ Once we are finished dealing with this evil, I will have time then. ¶ Let's hurry, Mistress Eirika. ¶ ⟨0009⟩ Myrrh... ¶ I understand. Let's get moving. ¶ The faster we can end this nightmare, the better. ¶ ⟨000C⟩ From this building... a repulsive energy oozes. ¶ The Demon King... He's here.
#0bb5 [27段] D ⟨000C0010@0126000C⟩ ...... ¶ I'm sorry... ¶ Forgive me...Father... ¶ ⟨000E0010@0114000E⟩ Myrrh! Where are you?! ¶ ⟨000C⟩ Ah... ¶ ⟨00090010@01140009⟩ Here you are. Myrrh, we were worried... ¶ Myrrh? Are you...crying? ¶ ⟨000C⟩ N-no... It's nothing. ¶ The poison in these woods is thick. It burns my eyes. ¶ ⟨0009⟩ Wait a minute... That dragon... ¶ Could he have been-- ¶ ⟨000C⟩ O-of course not... There's nothing wrong. ¶ After everything you all have suffered, this is-- ¶ I can't... This is nothing... ¶ ⟨0009⟩ Myrrh... ¶ ⟨000C⟩ Ephraim... ¶ ⟨0009⟩ I'm so sorry. ¶ You kept silent this whole time so as not to trouble us. ¶ ⟨000C⟩ ... ¶ E-everything's fine, Ephraim... ¶ I'm fine. See? I'm ready to...to... ¶ ⟨0009⟩ Myrrh. ¶ Let yourself cry. ¶ These are dark times. There's no reason to hide your sorrow. ¶ ⟨000C⟩ Ephraim... ¶ I, I... ...Aaah... Sniff... ¶ Father... Father...
#0bb6 [25段] D ⟨00090010@01460009⟩ Urr...rrraa... ¶ ⟨0015⟩ @0080@0025 ¶ ⟨0009⟩ Lyon... It's almost time. ¶ Your beloved Eirika is on her way. ¶ @0080@0025 ¶ ⟨00150009⟩ Eirika... ¶ Don't...come. ¶ It's...already... ¶ ⟨0015⟩ @0080@0025 ¶ ⟨0009⟩ Ha ha... Lyon, prince of frailty. ¶ To believe that a weak man like you thought to oppose me... ¶ You're an arrogant little insect, nothing more. ¶ ⟨0002⟩ And now, you're dead... ¶ I will devour you, and you will be lost forever. ¶ @0080@0025 ¶ ⟨00150009⟩ Urr...ugh... ¶ Uh! Grrraaaaa!! ¶ ⟨0015⟩ @0080@0025 ¶ ⟨0009⟩ Ha ha. Does it hurt? Are you suffering? ¶ Oh, but it does not end for you yet. Oh, no. ¶ I've left you this one shard of awareness for a reason. ¶ I want you to watch yourself as you crush Eirika. ¶ You should thank me! Ha ha...hah hah hah! ¶ @0080@0025 ¶ ⟨00150009⟩ Ei...Eirika...
#0bb7 [44段] D ⟨000A0010@015000080010@012F000C0010@014E001C000A⟩ ...Father! ¶ Hold on, please! Father! ¶ ⟨000C⟩ Lyon... ¶ This is...the end for me. ¶ From now on...you... ¶ ⟨000A⟩ Don't say that, Father. ¶ ⟨000C⟩ You must concern yourself... with Grado... ¶ The people...our people must be saved... ¶ Lyon...tell me again. What will happen to Grado? ¶ ⟨000A⟩ I have seen it many times now, as have the court mages. ¶ It's the same every time, Father. It's always the same. ¶ Sometime in the coming years, the southern continent will collapse. ¶ Countless people will die instantly. Those who don't will likely starve. ¶ ⟨000C⟩ ...... ¶ ⟨000A⟩ None but the mages and I know of the vision, as you ordered. ¶ But...if we don't do something, all of those people will die. ¶ Please tell me, Father. What should I do? ¶ What... ¶ ⟨000C⟩ Lyon... ¶ When I die... You will be emperor... ¶ The emperor... must protect his country. ¶ There is nothing more... that I can do. ¶ It's you... You must protect our people. ¶ ⟨000A⟩ B-but, Father... I don't have the power... ¶ Ah! R-Renais... ¶ If I ask Eirika and Ephraim for help, I'm sure they would-- ¶ ⟨000C⟩ You would ask Renais to rescue us from...a natural disaster? ¶ They would not help us... ¶ Grado's borders would overflow with starving refugees by the thousands. ¶ Renais would close her borders to us. It's only natural... ¶ Renais has a duty to protect herself. ¶ ⟨000A⟩ No, that would never-- ¶ ⟨000C⟩ Lyon... ¶ You are the one... who must...save our people. ¶ You must take my place... ¶ The citizens of Grado... are counting on...you... ¶ ⟨000A⟩ Father?! ¶ No...wait! ¶ I cannot do anything without you, Father! ¶ ⟨0015000C0011000A⟩ Fa...Father... ¶ ⟨0008⟩ His Highness... ¶ ⟨000A⟩ I am...weak. ¶ Because I am weak...people will die. ¶ I...
#0bb8 [18段] D ⟨000A0010@015000080010@012F001C0008⟩ Prince Lyon... ¶ ⟨000A⟩ Knoll... I... ¶ Open the seal on the Sacred Stone of Grado. ¶ ⟨0008⟩ The Sacred Stone? But that's... ¶ ⟨000A⟩ You've seen the scrolls. You know there is a way to stop the coming disaster. ¶ If those scrolls are correct, the rites they describe can save all of Grado. ¶ But it will require a staggering amount of dark energy--and a sacrifice as well. ¶ The human body cannot contain the powers these rites demand... ¶ ⟨0002⟩ And yet... ¶ Of the five Sacred Stones, Grado's alone possesses a greater power... ¶ It is the very prison housing the soul of the ancient Demon King. ¶ If we could harness its power, well... ¶ If we can do that, we can avert disaster and save countless lives. ¶ ⟨0008⟩ But you forget... ¶ ⟨000A⟩ I forget nothing! I know I am too weak. ¶ Because of me, all of Grado will be destroyed. ¶ I need... I need the Sacred Stone. ¶ I must become stronger. I will become stronger.
#0bb9 [7段] D ⟨00090010@01460009⟩ Everything is in readiness. ¶ The Stones have been destroyed. The Demon King's power swells. ¶ The Black Temple possesses all the demonic power I will need. ¶ The rites can begin. ¶ All that remains is for me to sacrifice my life... ¶ The disaster will be averted. ¶ ⟨0002⟩ My people will be saved...
#0bba [25段] D ⟨00090010@012D000C0010@0150000C⟩ When tomorrow comes... You have to go home, don't you? ¶ ⟨0009⟩ Yes... Thank you for everything, Lyon. ¶ I'll never forget the time I spent here. ¶ ⟨000C⟩ Do you think we'll see each other again? ¶ ⟨0009⟩ Yes, of course. ¶ My brother and you and me. We are friends, after all. Aren't we? ¶ ⟨000C⟩ Eirika... ¶ Yep, you're right. ¶ ⟨0009⟩ I hope your study of the Sacred Stones is fruitful. ¶ I know you'll use the wisdom you glean to make your people happy. ¶ ⟨000C⟩ Thank you, Eirika. ¶ You know, you're the only reason I was able to save that girl. ¶ There were times when I wanted to give up, to admit failure. ¶ But you were always there. You were always encouraging me to succeed. ¶ That's what kept me going. I just thought of you. ¶ ⟨0009⟩ Lyon... ¶ ⟨000C⟩ Eirika... ¶ I... I've always... ¶ ⟨0015000C⟩ I'm sorry... Forget what I was saying. ¶ I could never be like Ephraim... ¶ ⟨0009⟩ Lyon, what do you-- ¶ ⟨000C⟩ I guess this is it, Eirika. Hope to see you again someday. ¶ I'm going to focus on my work and do my best until that day. ¶ My research will progress, and my discoveries will benefit us all. ¶ One day, I will be a prince worthy of you, and I will see you again.
