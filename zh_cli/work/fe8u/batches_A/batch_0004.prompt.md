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

#0961 [1段] D ⟨00090010@01320009⟩ Urgh... Blast...
#0963 [19段] D ⟨00090010@0102000C0010@0158000C⟩ Thank you so much for your help. Please, stay the night and rest... ¶ ⟨0009⟩ We would if we could, but we have much to do and far to travel. ¶ Your safety is reward enough. ¶ ⟨000C⟩ Ah, well... ¶ ⟨0002⟩ My, that is a splendid bracelet you're wearing. ¶ ⟨0009⟩ Thank you. My father gave this to me. ¶ ⟨000C⟩ It's a wonderful gift. ¶ But you should be careful, wearing such a valuable item so openly. ¶ Since Renais was invaded, things have become so dangerous around here. ¶ There are gold-hungry thieves and bandits everywhere. ¶ ⟨0002⟩ The most wicked are Bazba's Bandits. They are...cruel beyond words. ¶ If you have something they want, your life is worth less than nothing. ¶ Just the other day they assaulted some travelers and... Oh, it was awful. ¶ ⟨0009⟩ I...I can't believe such things... ¶ ⟨000C⟩ Oh, Renais is finished, mark my words. The Grado Empire's stolen our future. ¶ Our only hope against them was that Prince Ephraim would prevail, but... ¶ Rumor has it that he's on the verge of being crushed by Grado's vast numbers. ¶ These are dark days. Travel with care. ¶ ⟨0009⟩ ......
#0964 [1段] D ⟨000A0010@0102000A⟩ Ephraim...
#0965 [23段] D ⟨00090010@012E000C0010@012D0009⟩ It's time to start. Are you ready, Eirika? ¶ ⟨000C⟩ Yes, Ephraim. Let's begin. ¶ ⟨0009⟩ Tell me, though: why do you want me to teach you to fight? ¶ I thought you didn't care for violence... ¶ ⟨000C⟩ I do not like uncivilized behavior. ¶ I think one can solve one's problems without fighting. ¶ And yet... ¶ ⟨0009⟩ And yet what? ¶ ⟨000C⟩ I've always relied on you to protect me, Brother. ¶ I would rather not be such a burden to you in the future. ¶ So, I thought maybe I should learn to protect myself... ¶ ⟨0009⟩ I'm your brother. Brothers are supposed to protect their sisters. ¶ It's nothing for you to worry about. It's no cause for concern. ¶ ⟨000C⟩ Yes, but... ¶ I am your sister. Sisters are supposed to worry about their brothers. ¶ ⟨0002⟩ So I would like to learn something of swordplay, if only a little. ¶ And maybe, someday, I can protect you in your time of need... ¶ So please, Ephraim. ¶ ⟨0009⟩ All right, all right. How could I say no? ¶ Honestly, once you get an idea into your head, that's it. I might as well give in. ¶ ⟨0002⟩ It's agreed. I'll teach you, but won't hold back because you're my sister. ¶ And I want no complaining once we've started, Eirika. ¶ ⟨000C⟩ Complain? Me? Never!
#0966 [15段] D ⟨000A0010@0102000E0010@010C000A⟩ ...... ¶ ⟨000E0080@000A0008⟩ Oops! Beg your pardon. ¶ ⟨000A0080@000C000A⟩ Hey! ¶ ⟨00080080@0011000C0010@0104000C⟩ Princess, are you all right? ¶ ⟨000A⟩ Y-yes... Someone bumped into me is all. I was jarred. ¶ ⟨000C⟩ Hm? ¶ ⟨0005⟩ Your Highness, where is your bracelet? ¶ ⟨000A⟩ My bracelet? It's...gone. ¶ Where could it be? Did that man-- ¶ ⟨000C⟩ I'll find him! ¶ ⟨000A⟩ Don't worry about it, Seth. ¶ That bracelet was a gift from my father, but Ephraim needs our help. ¶ I can't let sentimentality get in the way of my duty. ¶ ⟨000C⟩ No, Princess... We must retrieve  your bracelet regardless of cost. ¶ You cannot lose it. Let's go. We must hurry.
#0967 [14段] D ⟨00090010@0102000C0010@0109000C⟩ Hey, listen! My village is being attacked by bandits. ¶ My name's Ross. ¶ Come on! You have to help me wipe those thugs out! ¶ ⟨0009⟩ All right, just... Just take a deep breath and calm down, Ross. ¶ Leave the villages to us. We'll drive off the bandits. ¶ Seth, take the boy somewhere safe. ¶ ⟨000C0080@000E000C⟩ No! Wait! I'm going to fight, too! ¶ ⟨0009⟩ But... ¶ ⟨000C⟩ My father is out there all alone, fighting those bandits. ¶ I've got to get back to him as quickly as possible! ¶ I'm the son of the great Garcia! ¶ As long as I have my axe, no bandit will ever defeat me! ¶ ⟨0009⟩ All right, I can see you're not going to be swayed... ¶ But you must promise you will stay close to us.
#0968 [8段] D ⟨00090010@0109000C0010@010E00090080@000B0009⟩ Dad! ¶ ⟨000C⟩ Ross?! Boy, what did I tell you!? What are you doing here? ¶ Don't worry about me. Hurry up and get yourself to safety! ¶ ⟨0009⟩ Did you really think I could just run away while you fight, Dad? ¶ You taught me that fighters fight for what's important to them! ¶ There's no way I'm leaving! I'm fighting just like you! ¶ ⟨000C⟩ Ross... ¶ All right, listen to me. We'll cut our way out of here together!
#0969 [27段] D ⟨00090010@0160000E0010@0102000C0010@013F0009⟩ This is terrible... What are we going to do? Those bandits are so close. ¶ If we can't find some way to protect ourselves, the village is doomed. ¶ ⟨000C⟩ Perhaps... ¶ ⟨0009001100090010@01020009⟩ People, listen to me! You must close the village gates immediately. ¶ Hurry, before the bandits arrive! ¶ ⟨000C⟩ Who are you? You aren't from one of the neighboring towns, are you. ¶ And your weapons give you away... You're no peasant. ¶ ⟨0009⟩ I am Er... ¶ My name is Erina. I'm a mercenary. ¶ ⟨000C⟩ A mercenary named Erina, is it? ¶ There's more to you than that, I feel. But don't worry--it's none of my affair. ¶ I haven't told you who I am yet, have I? I am Selena, a general in Grado's army. ¶ ⟨0009⟩ Ah! ¶ ⟨000C⟩ Is something wrong? ¶ ⟨0009⟩ No...uh, nothing. ¶ ⟨000C⟩ It looks like these villagers have some bandit troubles. ¶ I would like to help, but I have orders... ¶ I'm to leave for the capital immediately, and I cannot stay. ¶ You're armed, and you claim to be a mercenary. Will you help them? ¶ ⟨0009⟩ Um... ¶ ⟨000C⟩ Is there a problem? ¶ ⟨0009⟩ No! Of course I'll help them! ¶ It's just... You're one of Grado's generals... Why... ¶ ⟨000C⟩ These aren't soldiers. They're people. ¶ Should they suffer because their leaders fight? ¶ I've petitioned your aid. Take this as payment. ¶ ⟨000C00110009⟩ ......
#096a [7段] D ⟨000C0010@013F00090010@FFFF000C⟩ And who are you? ¶ ⟨0005⟩ You don't look like one of the local peasantry. ¶ ⟨0002⟩ As you can see, these villagers have some bandit troubles. ¶ I would like to help, but I have orders to follow... ¶ I am required to quit this area at once. ¶ I would ask you to aid them in this fight. ¶ I will pay you for your trouble, of course.
#098b [10段] D ⟨00090010@0104000C0010@01020009⟩ The local villagers tell me that Bazba's Bandits keep their lair nearby. ¶ A few of them saw a lad matching the description of our bracelet thief. ¶ It seems a fair guess that the youth is one of these bandits. ¶ ⟨000C⟩ Bandits... Here in Renais, our homeland. I had no idea... ¶ Burning our villages... Stealing from our people with no fear of reprisal? ¶ ⟨0009⟩ It wasn't always like this. The knights used to protect the citizenry... ¶ However, with Renais in ruins and her army tattered, law and order are hard to find. ¶ It doesn't look like the Grado army is interested in maintaining order here. ¶ If nothing changes, Renais will continue this sad plunge into savagery. ¶ ⟨000C⟩ ......
#098d [6段] D ⟨00090010@0102000C0010@0104000C⟩ It figures. The doors are locked. ¶ With no keys and no thief to pick the locks, we're stuck outside. ¶ ⟨0009⟩ I see. We're at an impasse then, aren't we? ¶ ⟨000C⟩ Actually... No, we're in luck. You see that wall there, milady? ¶ ⟨0009⟩ Yes, I do. It's cracked... ¶ ⟨000C⟩ That's right. A few well-aimed blows should bring it crumbling down.
#098e [7段] D ⟨00090010@010A000C0010@01040009⟩ Um... Is there anything I can do to help? I feel so... ¶ When I was little I used to go hunting with my grandfather. ¶ What I mean is I can-- I'm not bad with a bow. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ Uh-huh. ¶ ⟨000C⟩ I see. ¶ You should remain behind and protect Princess Eirika.
#098f [10段] D ⟨00090010@010A000B0010@0102000D0010@01040009⟩ Um... Is there anything I can do to help? I feel so... ¶ When I was little I used to go hunting with my grandfather. ¶ What I mean is I can-- I'm not bad with a bow. ¶ ⟨000B⟩ A bow? ¶ ⟨0009⟩ Uh-huh. ¶ ⟨000B⟩ What do you think, Seth? ¶ ⟨000D⟩ An archer would come in handy in tight quarters like these. ¶ With a good bow, we could attack from afar without fear... ¶ ⟨000B⟩ Well, Neimi, can you take orders and keep out of danger? ¶ ⟨0009⟩ I... I'll try, Your Highness.
#0990 [2段] D ⟨000C0010@0133000C⟩ Hm. Not sure who's out there, but it looks like we've got guests. ¶ Let's give 'em a warm welcome, lads. You see a stranger, stick an axe in him!
#0991 [4段] D ⟨000C0010@0133000C⟩ Huh? Don't know who it is, but it looks like we got guests. ¶ Let's give 'em a warm welcome, lads! ¶ Remember, use your axes to hit 'em from this side of the wall! ¶ They can't hurt what they can't hit! Now, get out there and cut 'em up!
