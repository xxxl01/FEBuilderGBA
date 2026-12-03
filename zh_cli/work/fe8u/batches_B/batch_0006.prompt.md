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

#0c83 [20段] D ⟨00090010@0104000C0010@0113000C⟩ You're pretty good with a spear. ¶ ⟨0009⟩ Thank you. ¶ I don't think I've introduced myself. I'm the leader of the Knights of Renais-- ¶ ⟨000C⟩ I know you. Of course I know you. You're General Seth, the Silver Knight. ¶ ⟨0009⟩ ...Yes, that's right. ¶ And you are Cormag, the renowned wyvern rider of Grado. ¶ ⟨000C⟩ If the legendary Silver Knight knows my name, I can't be doing too bad, huh? ¶ ⟨0009⟩ You and your brother, Glen, are famous even among the Knights of Renais. ¶ We have no wyvern riders in Renais, and your stories are favorites among the men. ¶ I've been watching your combat style since you joined our forces. ¶ ⟨000C⟩ Oh, is that so? Well, tell me: what do you think? ¶ ⟨0009⟩ I'd love a chance to spar with you. ¶ ⟨000C⟩ Not a chance. I could never beat you. ¶ ⟨0009⟩ So you say, but I can see in your eyes that you'll never accept failure. ¶ ⟨000C⟩ Heh... ¶ ⟨0005⟩ And all this time, I thought you were just another loyal dullard. ¶ Guess I was wrong. We should chat some more sometime. ¶ ⟨0009⟩ Yes, I think I'd like that. ¶ Perhaps once things have eased up. I'm looking forward to it, Cormag. ¶ ⟨000C⟩ Sure thing.
#0c84 [40段] D ⟨00090010@0113000C0010@01040009⟩ Hey, Seth. ¶ ⟨000C⟩ Ah, Cormag. Good timing. ¶ I had something I wanted to ask you. Your family, are they all soldiers? ¶ ⟨0009⟩ Why do you ask? ¶ ⟨000C⟩ Your skill with the spear is amazing. Have you trained since you were a child? ¶ ⟨0009⟩ No, I come from a long line of dirt-poor farmers. I wielded a plough, not a spear. ¶ When we were kids, Glen and I had to chase birds and animals from our fields. ¶ We used sticks and stones, and I think that helped with our aim, to be honest. ¶ ⟨000C⟩ Is that so... So why did you join the army? ¶ ⟨0009⟩ It's a funny story, really. ¶ ...The emperor's caravan passed through our village one day. ¶ My brother and I watched the glorious procession from the top of a tree. ¶ Then, a stray dog started to harry the horses pulling the emperor's carriage. ¶ We threw rocks to drive off the mutt, but some soldiers decided to arrest us. ¶ ⟨000C⟩ Why? You were trying to help... ¶ ⟨0009⟩ Yes, well. We didn't just hit the dog. We got a few of the soldiers as well. ¶ ⟨000C⟩ Ah-ha... So, what happened next? ¶ ⟨0009⟩ Well, the emperor shows up in the room the soldiers had thrown us. ¶ He looks around and, in this very calm but stern voice, says to the soldiers: ¶ "What are you men doing, arresting mere children? They were trying to help!" ¶ Then, he invites us to dine at his table, and it was a luxurious feast, I tell you! ¶ Now, we were just kids. We lacked the basic courtesies. We were just filthy. ¶ And we kept droning on about the most idiotic things: chores, the village... ¶ But he listened to us intently, and that fatherly smile never left his face. ¶ And he said, You lads are good at driving off dogs with stones... ¶ Your skills are wasted in the fields. Let's see how you fare with spears instead. ¶ ⟨000C⟩ And that's how you were recruited. ¶ ⟨0009⟩ Exactly. It's difficult to ignore such a commanding presence. ¶ But...the emperor changed. I still can't believe what's happened. ¶ ⟨000C⟩ ...I was born into a family of knights, so it was a given that I should be one, too. ¶ I trained in spear and sword. I studied chivalry and swore my oaths of fealty. ¶ And because of my hard work, the late King Fado treated me like a second son. ¶ ...It's funny. You and I are from different worlds, but we share the same loyalties. ¶ ⟨0009⟩ True... ¶ But King Fado is dead now. ¶ And my emperor is the one who killed him... ¶ My emperor is as good as dead to me. ¶ ⟨000C⟩ ...I already serve a new lord. ¶ Cormag, you will find a ruler worthy of your loyalties, too. ¶ ⟨0009⟩ Yeah, I hope so...
#0c85 [23段] D ⟨00090010@0104000C0010@01130009⟩ Can I have a word with you, Cormag? ¶ ⟨000C⟩ Oh, Seth. Of course. What can I do for you? ¶ ⟨0009⟩ I've been thinking about your story, and I've come to a decision. ¶ ⟨000C⟩ Hm? What are you talking about? ¶ ⟨0009⟩ ...Cormag, listen. ¶ As general of the Knights of Renais, I'd like to offer you a post. ¶ ⟨000C⟩ What? You want me to join the Knights of Renais? ¶ ⟨0009⟩ Yes, exactly. ¶ I've been watching you fight, and I've been thinking about this for some time. ¶ Since we've been speaking, I've seen more than just your fighting prowess. ¶ I've seen that you're a strong and noble person as well. ¶ You are a man I would risk my life fighting beside. ¶ Prince Ephraim will be a great king. Would you fight for him with me? ¶ ⟨000C⟩ I really appreciate it. Thanks, Seth. ¶ But...Grado is my home. I can't trade loyalties to Renais just like that. ¶ ⟨0009⟩ ...I knew you would say that. ¶ ⟨000C⟩ Emperor Vigarde is my only lord. ¶ My duty now is to correct the mistakes he has made. ¶ That's why I'm here. I hope you can understand. ¶ ⟨0009⟩ Yes, of course... Still, I'm glad that I met you. ¶ ⟨000C⟩ Same here, Seth. Now, let's get this war over with, shall we? ¶ ⟨0009⟩ Yes, and when it's done, we'll get together and tell some stories. ¶ ⟨000C⟩ I'm looking forward to it!
#0c86 [20段] D ⟨00090010@0105000C0010@0106000C⟩ Say, Sir Gilliam, can I ask you a question? ¶ ⟨0009⟩ What is it, Franz? ¶ ⟨000C⟩ Are you disturbed about  fighting with me? ¶ ⟨0009⟩ Why would you say something like that? ¶ ⟨000C⟩ You and I are from different lands. We have different backgrounds... ¶ I thought that might've made you feel uncomfortable. ¶ ⟨0009⟩ Blast. I don't need to answer that. ¶ ⟨000C0080@000D000B⟩ Sir Gilliam! ¶ ⟨0009⟩ Listen: I'm here by my king's order, and by his order alone. ¶ I'm well aware that we have diverse backgrounds and experiences. ¶ I don't care who I pair up with. You can't always have your own way. ¶ That's just how it works in Frelia. It's luck of the draw, you follow? ¶ Do they let you swap partners until you find that special someone back in Renais? ¶ ⟨000B0080@000E000C⟩ Oh, no! No, no, no... That's not what I meant. ¶ It's just... I was worried that I might be slowing you down with my lesser skills. ¶ ⟨0009⟩ Franz, you're wasting your time worrying when there are better things to be done. ¶ ⟨000C⟩ Like what? ¶ ⟨0009⟩ Like training, of course. ¶ Quit your worrying and show me how good a Knight of Renais can be. ¶ ⟨000C⟩ I could ask for nothing better. Please!
#0c87 [22段] D ⟨00090010@0106000C0010@0105000C⟩ Franz, I can see your training has paid off. ¶ ⟨0009⟩ Yes, and I have to say, I'm surprised. I feel the energy flowing through me. ¶ I think it's because of my resistance training, actually. ¶ ⟨000C⟩ Frelia's resistance training, you mean. ¶ You mean to tell me that you have no training like that in Renais? ¶ ⟨0009⟩ We do have a system to strengthen our  chest, arms, shoulders, and legs. ¶ However, that's where we stop. We don't train each individual finger... ¶ ⟨000C⟩ Every muscle acts in relation to each other muscle. How can you neglect the fingers? ¶ That's how we Frelians think. ¶ ⟨0009⟩ Fascinating how our countries can have such distinct training systems, isn't it? ¶ ⟨000C⟩ And you've been training with our system every day without a single complaint! ¶ I'm impressed. ¶ ⟨0009⟩ Oh, that's because, each night before I go to sleep... ¶ I do our traditional relaxation exercises. ¶ ⟨000C⟩ Relaxation exercises? ¶ ⟨0009⟩ Before going to bed, flex each muscle you used, and you'll wake up feeling refreshed. ¶ ⟨000C⟩ What, no fatigue the following day? ¶ ⟨0009⟩ That's right. That's what it's for. ¶ ⟨000C⟩ That's wonderful! ¶ ⟨0009⟩ I can teach you if you like. ¶ ⟨000C⟩ Please. ¶ ⟨0009⟩ Fantastic! We'll start tonight!
#0c88 [18段] D ⟨00090010@0105000C0010@01060009⟩ Well, Franz, it looks like there's a lot I can learn from Renais. ¶ ⟨000C⟩ Why the change of heart, Sir Gilliam? ¶ ⟨0009⟩ I've been doing your exercises every night, and I feel fantastic. ¶ ⟨000C⟩ I'm glad you like it. ¶ ⟨0009⟩ I appreciate Renais much more, thanks to you. ¶ ⟨000C⟩ Really? ¶ ⟨0004⟩ I'm glad. ¶ I'm thrilled that the great Sir Gilliam approves of the training in Renais. ¶ ⟨0009⟩ Thrilled? You're overreacting. ¶ ⟨000C⟩ No, honestly! I am thrilled. It's a small thing, I know... ¶ But when someone recognizes the fine qualities of Renais, I get a thrill. ¶ Renais is a small country, but it contains much that is good. ¶ ⟨0009⟩ I don't know Renais, but I do know how you feel as a fellow knight. ¶ The more we are away, the more we think back on our beloved homeland. ¶ ⟨000C⟩ I'm glad that I'm not alone in this. ¶ ⟨0009⟩ Chin up, lad. Be proud of your country, Franz, Knight of Renais. ¶ As your friend from neighboring Frelia, I'm glad you're proud of your home. ¶ ⟨000C⟩ Yes, Sir Gilliam! Thank you very much!
#0c89 [27段] D ⟨00090010@0111000C0010@0106000C⟩ Sister Natasha. ¶ ⟨0009⟩ Hello, Franz. How are you doing? ¶ ⟨000C⟩ I'm doing fine, thank you. Everything is fine. ¶ And you look like you're doing well, too. I'm relieved. ¶ ⟨0009⟩ Yes, but it's all thanks to everyone's care and concern, really. ¶ I'm grateful for all the attention everyone has paid to my safety. ¶ That goes for you, too, Franz. ¶ ⟨000C⟩ Oh, pshaw, Sister Natasha. I am just a pawn, really. I don't do much... ¶ ⟨0009⟩ You are too modest, Franz. I'm telling you the truth. ¶ ⟨000C⟩ Thank you. ¶ ⟨0009⟩ By the way, that's a very interesting satchel you have. ¶ ⟨000C⟩ Huh? ¶ ⟨0009⟩ It's not military issue, is it? ¶ I haven't seen any of the other cavaliers carrying one like it. ¶ ⟨000C⟩ Oh, this old thing? To tell you the truth, I made it myself. ¶ ⟨0009⟩ Really? ¶ ⟨000C⟩ Yes. This pouch holds a skin of water, and this pocket is for food. ¶ There's also a pocket for herbs... I can find everything very quickly. ¶ Oh, and I've also fixed it so that it won't shake about while I'm riding. ¶ It's easy to carry on one shoulder or sling over both. And it goes with everything. ¶ ⟨0009⟩ That's nice! You're so handy. ¶ ⟨000C⟩ Thank you. It's...probably my only redeeming trait. ¶ Uh... Would you like one? I can make one for you. ¶ ⟨0009⟩ Really? That would be wonderful. ¶ But...are you sure? ¶ ⟨000C⟩ Yes, of course. No problem. ¶ ⟨0009⟩ Thank you, Franz.
#0c8a [44段] D ⟨00090010@0106000C0010@0111000C⟩ Franz. ¶ That satchel you made me is ingenious. Really. ¶ ⟨0009⟩ Really? Good... ¶ I made yours more lightweight than the one I made myself. ¶ ⟨000C⟩ Thank you so much. I'll cherish it. ¶ ⟨0002000C0080@000E000C⟩ Oh, ouch! ¶ ⟨0009⟩ Hn!? ¶ Sister Natasha, are you all right? What's wrong?! ¶ ⟨000C⟩ My hair... ¶ ⟨0009⟩ Oh... Your hair's gotten pinched in your clip. ¶ ⟨000C⟩ Ow... ¶ ⟨0009⟩ Oh, don't move. Let me help you. ¶ ⟨001C000C⟩ Thank you. ¶ ⟨0015000900110005000D0010@0106000C⟩ ... ¶ ⟨0015000D⟩ ...... ¶ ⟨0015000D0080@000F0007000D0080@000F000C⟩ ......... ¶ ⟨00150007000D⟩ Got it. ¶ ⟨0006000D00110006000500090010@0106001D000C⟩ Thank you so much. ¶ ⟨0009⟩ But your hair's still... Ah, I know. ¶ Hold on a moment. Let...me...see... ¶ ⟨000C⟩ Hm? ¶ ⟨0009⟩ Ah. Here it is. ¶ ⟨000C⟩ A comb...? ¶ ⟨0009⟩ Your hair is messed up. Would you like me to fix it? ¶ ⟨000C⟩ Yes, please. But where did you get that comb... ¶ ⟨0009⟩ Excuse me for a moment. ...... ¶ ⟨00090011000C0080@000D000D0010@0106000B⟩ ...... ¶ ⟨0015001C000D0080@000F0007000D0080@000F0007000D⟩ ...This comb is a memento of my mother. ¶ ⟨000B⟩ Your...mother...? ¶ ⟨000D⟩ Yes. See, when I left home, I was afraid of something bad happening. ¶ So I thought I'd take this comb with me as a good-luck charm. ¶ I usually keep it in front of the portrait of my mother Forde painted. ¶ ⟨000B⟩ I see... ¶ ⟨000D⟩ Yes... ¶ ⟨0015000D0080@000F0007000D⟩ ... ¶ ...... There! All done. ¶ ⟨0015000D0011000B0080@000E0006000500090010@0106000C⟩ Um...... ¶ ⟨000C0080@000E000C⟩ It looks good. Much better than when I do it myself... ¶ Franz, you truly are a remarkably handy person. ¶ When you're near me, I find myself comforted by your presence. ¶ ⟨0009⟩ Don't be silly. The pleasure's mine. ¶ ⟨000C⟩ No, I mean it. Thank you. ¶ I hope that this marks the beginning of a long friendship. ¶ ⟨0009⟩ As do I, milady. As do I.
#0c8b [51段] D ⟨00090010@0111000C0010@01060009⟩ You're holding up beautifully. ¶ ⟨000C⟩ Oh, no, Sister Natasha. I'm still such an amateur... ¶ ⟨0009⟩ You're serious and focused, Franz. ¶ You grow stronger every day, and you're sure to be a wonderful knight! ¶ ⟨000C⟩ Thank you... ¶ But I've never excelled in either the spear or sword, and I'm a small man. ¶ I'm not much when compared to the likes of our other men. ¶ ⟨0009⟩ There are many types of knights. ¶ Some are strong, some are swift, and others are intelligent. ¶ You possess a wonderful talent that no other man can match. ¶ ⟨000C⟩ Me...? ¶ ⟨0009⟩ Yes. You have a pure heart. ¶ It is stronger than any spear, and it possesses its own brand of power. ¶ You should have more confidence. ¶ ⟨000C⟩ Sister Natasha... ¶ ...... ¶ ⟨0005⟩ A...pure heart... ¶ ⟨0002⟩ Thank you very much. ¶ I'll take your words to heart and try to be more confident. ¶ ⟨0009⟩ That's good. ¶ ⟨000C⟩ Oh, by the way. Here you go... ¶ ⟨0009⟩ Hm? Oh, that's-- ¶ ⟨000C⟩ Yes, it's my mother's comb. ¶ I would like it if you chose to keep it with you. ¶ ⟨0009⟩ Franz... ¶ ⟨000C⟩ I've let myself believe that it protected me from harm. ¶ Now, I would like to believe that it protects you, too... ¶ ⟨0009⟩ ... ¶ Franz, I can't. This is something you should keep. ¶ ⟨000C⟩ Sister Natasha? ¶ ⟨0009⟩ You took this comb because you believed your mother was protecting you. ¶ This comb embodies all your memories of and feelings for your mother. ¶ It should remain in your hands. That's where it belongs. ¶ ⟨000C⟩ Sister Natasha... ¶ ⟨0009⟩ But I do thank you... It is a remarkably tender gesture. ¶ I'm very happy. ¶ ⟨0005⟩ ... ¶ Franz... The only reason I fight on with confidence is because you are with me. ¶ ⟨000C⟩ Well...that's just not true. ¶ ⟨0009⟩ No, I'm serious. ¶ You see, for me, you are the person who makes me feel... ¶ Well, strong. Strong and confident. ¶ Your presence is better than a good-luck charm or anything else. ¶ I hope that you and I spend more time together, fighting for this just cause. ¶ ⟨000C⟩ Yes! ¶ Thank you for all your kind words. I certainly hope so, too. ¶ ⟨0009⟩ Together, let's restore peace to all countries, not just Renais and Grado. ¶ ⟨000C⟩ Yes, Sister Natasha. ¶ It is a noble cause, and we will bring victory! ¶ ⟨0009⟩ Then let's fight. For victory and for friendship. ¶ ⟨000C⟩ Yes, my lady!
#0c8c [22段] D ⟨00090010@0116000C0010@0106000C⟩ Brother. ¶ ⟨0009⟩ Hey, Franz. ¶ ⟨000C⟩ I'm glad to see you're still in one piece! ¶ After that last battle, I was starting to get a little worried. ¶ ⟨0009⟩ I'm glad you're all right, too. Good job out there, by the way. ¶ Your fighting form is perfect. ¶ ⟨000C⟩ Thanks, Forde. ¶ I keep thinking about this war... What do you think will happen? ¶ ⟨0009⟩ Dunno. I mean, whatever happens happens, right? ¶ ⟨000C⟩ Always quick with a joke... ¶ But I'm serious this time. What do you think? ¶ ⟨0009⟩ Hey, I was being serious. ¶ We are the best and brightest of our age, but we face overwhelming numbers. ¶ If you ask me, all I can say is that I hope we win. ¶ ⟨000C⟩ It takes more than just hoping for it. ¶ We need to FIGHT for it. We are Knights of Renais, and it's our duty to fight. ¶ ⟨0009⟩ Sigh... You're so serious. You're just like Kyle. ¶ If you take the battle too seriously, you're sure to make a mistake. ¶ ⟨000C⟩ You think so...? ¶ ⟨0009⟩ Of course! ¶ It's good to be responsible, but you have more pressing concerns at times. ¶ ⟨000C⟩ All right, Brother. I know what you're saying.
#0c8d [27段] D ⟨00090010@0116000C0010@0106000C⟩ Brother... Are you painting again? ¶ ⟨0009⟩ Hm? Yes, well...it's a hobby. ¶ You fish, don't you? ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ What do you like about fishing? ¶ ⟨000C⟩ Well...it's different than hunting for other animals. More patient. ¶ And yet, when I hold a fishing pole, I feel my spear arm is getting stronger. ¶ ⟨0009⟩ When you're off duty, you should stop thinking about spears and swords. ¶ ⟨000C⟩ ...There's more... ¶ ⟨0009⟩ Yeah? ¶ ⟨000C⟩ I feel at peace. ¶ ⟨0009⟩ ...Hm. ¶ Fishing sounds nice. Lets you relax, purge your heart of the battlefield. ¶ ⟨000C⟩ Yes, exactly. ¶ ⟨0009⟩ And that is important, isn't it? ¶ In battle or in daily life, you just have to stop and rest, right? ¶ Hey, you should take a break sometime and go fishing around here! ¶ ⟨000C⟩ Ha! In the middle of a war? You can't be serious. ¶ How could I possibly do that? ¶ ⟨0009⟩ Hey, I'm not saying you should go right in the middle of a battle. ¶ Do it when you're off duty. Maybe you can help replenish our food supplies. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ Sure, yeah. ¶ You go catch us a big fish, and I'll eat it. It's a deal! ¶ ⟨000C⟩ Huh? Oh...right. ¶ ⟨0009⟩ Now, I've something to look forward to. ¶ ⟨000C⟩ Hm... Was this all just about you getting some fresh fish to eat?
#0c8e [48段] D ⟨00090010@0116000C0010@0106000C⟩ Brother. ¶ ⟨0009⟩ Franz, that was the best fish I ever tasted. Thanks. ¶ ⟨000C⟩ I was feeling guilty a little while I was fishing though. ¶ I was off duty, but still...we are in the middle of war. ¶ I guess it's fine. General Seth seemed to like it well enough, too. ¶ ⟨0009⟩ Yup. And as long as everyone's happy, there's no harm done. ¶ ⟨000C⟩ ... Brother. I've realized something. ¶ ⟨0009⟩ Huh? What's that? ¶ ⟨000C⟩ You are my role model. ¶ ⟨0009⟩ Franz, what's with you? All of a sudden, you-- ¶ ⟨000C⟩ No, it's not sudden at all. ¶ Come to think of it, I became a soldier so I could be like you. ¶ And now, I'm going to work harder, so I can be a great knight like you. ¶ ⟨0009⟩ That... ¶ That doesn't make any sense. Have you seen how lazy I am? Seriously. ¶ There are MUCH better role models out there for you to hero-worship. ¶ ⟨000C⟩ No, no. You like to act lazy. It's part of your charm, isn't it? ¶ But once the battle starts, everyone sees how sharp a warrior you are. ¶ ⟨0009⟩ Is that so? ¶ ⟨000C⟩ Yes, it is. And I also know that you like to play the part of the fool ¶ for no other reason than to give these weary soldiers a reason to smile. ¶ ⟨0009⟩ ... ¶ ⟨000C⟩ And your sword and spear skills surpass those of any knight in the service of ¶ Renais, Frelia, or any other kingdom. ¶ ⟨0009⟩ Wow. Your flattery is far more than I deserve... ¶ ⟨000C⟩ The only reason you paint is to acquire a better understanding of geography, ¶ so that you can use that knowledge in battle... ¶ ⟨0009⟩ Nah... It's just a hobby. ¶ Don't give me too much credit. ¶ ⟨000C⟩ I'm not. ¶ Think about it. You only paint landscapes, isn't that true? ¶ ⟨0009⟩ ...... ¶ ...The last portrait I ever painted was of Mother... ¶ ⟨000C⟩ Mother? ¶ ⟨0009⟩ Never mind. Not important. Anyway, I'm shocked. SHOCKED. ¶ Yeah, if you need a role model, look to General Seth. ¶ ⟨000C⟩ Of course I admire General Seth. ¶ But that's just admiration. You're still my role model. ¶ ⟨0009⟩ ... ¶ Well, I can't tell you what to think. I just hope you don't regret this later. ¶ ⟨000C⟩ Don't worry. I won't. ¶ ⟨0009⟩ Hm. Whatever you say. ¶ ⟨000C⟩ Yes. So, that's that. ¶ Now, make sure you don't get yourself killed in a fight. ¶ Bye. ¶ ⟨000C001100070009⟩ Franz... ¶ ⟨0002⟩ I need you to survive this war. You and I will go home together. ¶ When this war is over, you and I will go home and rebuild our lives.
#0c8f [38段] D ⟨00090010@0119000C0010@0106000C⟩ Oh, hello there. You're... ¶ ⟨0005⟩ Ah, it's Amelia, isn't it? ¶ ⟨0009⟩ Hm? Oh... Yes, and you're Franz! ¶ ⟨000C⟩ That's right. How are you? Getting the hang of things? ¶ ⟨0009⟩ Oh, yes. Quite! ¶ You know, everyone here is so much friendlier than the folks in Grado. ¶ I'm glad there are so many people around my age traveling with us. ¶ ⟨000C⟩ Yeah. I think I'm about the same age as you are, too. ¶ You know what that means? That means, from now on, you're my rival. ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ What do you say? ¶ ⟨0009⟩ Um... Well, does that mean... ¶ I have to fight you? ¶ ⟨000C⟩ No, no. It's nothing as complicated as all that. We'll just work together. ¶ See, I'll try to be better than you, and you try to be better than me! ¶ Every day, try to be a better person than you are today. ¶ It's easier to do when you've got someone to work with. ¶ ⟨0009⟩ I see... But why? ¶ ⟨000C⟩ Yes, well. Um... ¶ My brother's a knight, too, and he's had someone like that for a long time. ¶ I've always been envious of the competitive relationship he has. ¶ They compete, and they argue, and they bicker... ¶ But I know they respect one another, and they grow together. ¶ I envy that. ¶ ⟨0009⟩ Um... ¶ ⟨0005⟩ I'm not sure I can be like that. ¶ ⟨000C⟩ Ha ha ha... Don't worry about it. ¶ It doesn't matter who you are. ¶ All that really matters is that we have someone like that in our lives. ¶ Besides, you are a qualified soldier, are you not? ¶ ⟨0009⟩ Er... I'm not honestly sure I'm even qualified to be out here. ¶ ⟨000C⟩ Same here. That's why I picked you. ¶ Let's work together. ¶ ⟨0009⟩ All right! ¶ I'm not sure I can live up to your expectations... ¶ But I'll do my best. ¶ ⟨000C⟩ Good. It's nice to meet you, Amelia. ¶ ⟨0009⟩ It certainly is!
#0c90 [46段] D ⟨00090010@0106000C0010@0119000C⟩ Oh, Sir Franz! ¶ ⟨0009⟩ Amelia, hello. Call me Franz. ¶ ⟨000C⟩ What? But... ¶ ⟨0009⟩ We are rivals, right? There's no need for the formality of titles. ¶ ⟨000C⟩ Oh, of course not, sir! ¶ ⟨0009⟩ Ha ha ha... You did it again. ¶ ⟨000C⟩ Well, then... ¶ ⟨0005⟩ I got it, Franz. ¶ ⟨0009⟩ Good. ¶ ⟨000C⟩ Ha ha... I'm not used to being so casual. ¶ ⟨0009⟩ Can I ask you, what do you think of this war? ¶ ⟨000C⟩ What? ¶ ⟨0009⟩ I still don't understand why Grado chose to invade Renais. ¶ Grado and Renais were allies. Their royal families were close friends. ¶ Why, Prince Ephraim and Princess Eirika are friends with your Prince Lyon. ¶ I detect something funny here. ¶ I simply cannot believe a friendship so strong could end so abruptly. ¶ How many lives have been destroyed by such a seemingly random turn of events? ¶ Perhaps the prince and princess know more of the truth, but... ¶ ⟨000C⟩ I... ¶ ⟨0009⟩ Oh, I'm sorry. I don't mean to besmirch your homeland's name. ¶ ⟨000C⟩ No, it's all right. I wonder what drives Grado's ambitions now, too. ¶ I was born in a rural village and raised in Grado's countryside. ¶ Ever since I was a little child, I took pride in my home's origins. ¶ Grado, of course, is named after the legendary hero who saved all of Magvel. ¶ I thought I lived in a country that believed in justice and peace. ¶ But this war... It's something different than all that. ¶ ⟨0009⟩ Amelia... ¶ I'm sorry. ¶ This war must be especially painful for you... ¶ ⟨000C⟩ I'll be fine, Franz. But thank you, though. ¶ It was wrong of Grado to invade Renais. Nothing can justify it. ¶ Grado has no right to destroy whole nations, ruin people's lives. ¶ This is all so...so wrong! ¶ I began this war as a soldier in Grado's armies. ¶ But now... I just want to believe... ¶ I want to believe in justice! I want to know I'm doing the right thing! ¶ ⟨0009⟩ Amelia... ¶ I understand it all very well. Your love of your homeland... ¶ Your sense of justice, of honor... ¶ If there's anything I can do to help you, please let me know. ¶ We are rivals, but that doesn't mean we can't also be friends, right? ¶ ⟨000C⟩ Franz... ¶ ⟨0005⟩ Thank you. ¶ ⟨0009⟩ I won't let you down. ¶ ⟨000C⟩ No, neither will I!
#0c91 [54段] D ⟨000C0010@010600090010@0119000C⟩ Amelia. Can I ask you something? ¶ ⟨0009⟩ What is it? ¶ ⟨000C⟩ Why did you become a soldier? ¶ ⟨0009⟩ Hm? ¶ ⟨0005⟩ ...... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ Because I was alone. ¶ ⟨000C⟩ Alone? ¶ ⟨0009⟩ When I was little, I lived in a remote village with my mother. ¶ One day...bandits raided our village and took my mother. ¶ ⟨000C⟩ Oh! ¶ ⟨0009⟩ I had no father... My mother was my only family. ¶ She was so sick... and so very weak... ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ When the bandits came... I hid under the bed... ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ I hid there...trembling... ¶ ⟨000C⟩ Amelia... ¶ ⟨0009⟩ @0080@001C ¶ ⟨00090080@000B0009⟩ I wanted to protect her! I...wanted to be strong! ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ Even if I couldn't win... I wanted to fight! ¶ To protect the only person dear to me... ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ Oh... ...... ¶ ⟨000C⟩ ... ¶ I see now... Thank you for telling me your story. ¶ I want you to know this, Amelia. ...My parents are gone, too. ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ You...too...? ¶ ⟨000C⟩ Yes... Well, I do have a brother, though. But I don't remember my mother. ¶ But I swore that I would live my every moment to its fullest. ¶ I swore to my parents that I would live  a long life for them and be happy. ¶ Amelia... You're living the same way, embracing each passing moment. ¶ You believe in yourself, and your faith burns in you, making you shine. ¶ I don't know what it is you plan to do with your life, ¶ but as long as we travel the same path, would you let me walk beside you? ¶ I have my own path to follow, I know, but... ¶ I believe we're both walking toward the same goal. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ Franz...? ¶ ⟨000C⟩ You don't like that? ¶ ⟨00090080@000B0009⟩ No! That's not it. I'm...very happy! ¶ Franz...! ¶ ⟨000C⟩ Amelia, I'll protect you. ¶ ⟨0009⟩ Franz... Thank you... ¶ I'm really happy. But...I want to protect you, too. ¶ I am a soldier of sorts as well, you know. ¶ So...let me be your shield to protect you... ¶ ⟨000C⟩ And I will be your sword and fight for you. From now on. ¶ You're not alone anymore, Amelia. ¶ ⟨0009⟩ Thank you, Franz. ¶ ⟨001500090080@000D0005000B⟩ @0080@001D
