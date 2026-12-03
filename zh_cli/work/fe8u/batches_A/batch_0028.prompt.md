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

#0b1e [10段] D ⟨00090010@01420009⟩ Hello again, Ephraim. ¶ I let you flee once, but this time, there's no escape. ¶ ⟨00090011000C0010@0114000C⟩ Escape? I'm not going anywhere. ¶ I came here for you. I came to defeat you. ¶ ⟨000C001100090010@01420009⟩ What's this? ¶ A scurrying little mouse that roars like a lion? ¶ Are you saying this time will be different than last? ¶ Will you finally provide me with some amusement? ¶ ⟨00090011000C0010@0114000C⟩ I'll do far more than that. ¶ I'll provide you with a messy end to your sorry life.
#0b1f [18段] D ⟨00090010@01420009⟩ What now, Cormag? ¶ Have you betrayed your oaths and your emperor? ¶ ⟨00090011000C0010@0113000C⟩ I have. ¶ I can no longer serve Grado. ¶ But I must know the truth, Valter, and you will tell me. ¶ You're the one who murdered my brother, aren't you? ¶ ⟨000C001100090010@01420009⟩ ...Hmph. ¶ No reason for lies, seeing as you're nothing but a traitor. ¶ You're right, Cormag! ¶ I was the one who cut your brother down. ¶ He was just like you, a weak, pitiful fool. ¶ ⟨00090011000C0010@0113000C⟩ ...... ¶ ⟨0002⟩ Ha...ha ha ha... ¶ ⟨000C001100090010@01420009⟩ Why do you laugh, dolt? ¶ ⟨00090011000C0010@0113000C⟩ How can I not? ¶ I've dreamt of revenge, chased it for days... ¶ And now, it's here before me! ¶ Oh, Valter... Your death will be slow and agonizing.
#0b20 [14段] D ⟨00090010@01420009⟩ Is that you, Cormag? ¶ Even you have turned your back on your emperor? ¶ ⟨00090011000C0010@0113000C⟩ ...... ¶ ⟨000C001100090010@01420009⟩ Don't tell me you stand there thinking you can beat me. ¶ You're not strong enough. You know this to be true. ¶ ⟨00090011000C0010@0113000C⟩ ...... ¶ ⟨000C001100090010@01420009⟩ If you swear fealty to Grado again, I may let you live. ¶ You don't want to die an oath breaker, do you? ¶ Well? Will you crawl before me and beg for forgiveness? ¶ ⟨00090011000C0010@0113000C⟩ ...Yes, I have broken my vows, Valter. ¶ And yes, it may be I who falls when we tilt lances... ¶ But a dog like you will never see me crawl. ¶ ⟨000C001100090010@01420009⟩ Brave words from a traitor. ¶ Let's see if your lance is as sharp as your tongue.
#0b21 [31段] D ⟨000C0010@012A000C⟩ Caellach. ¶ ⟨000C001100090010@01430009⟩ Hey! If it isn't Joshua. ¶ It's been a long time. Have you been well? ¶ ⟨00090011000C0010@012A000C⟩ I've been all right. Still working as a mercenary. ¶ When did you get all proper and join the Grado army? ¶ ⟨000C001100090010@01430009⟩ Didn't I tell you? ¶ I wasn't about to waste my life as a nameless soldier. ¶ Still, I think back on those days a lot lately... ¶ My axe and your sword... ¶ The two of us were a deadly pair, eh? ¶ ⟨00090011000C0010@012A000C⟩ ...... ¶ ⟨000C001100090010@01430009⟩ By the way... I know all about you, Joshua. ¶ Who you really are I mean. The prince of Jehanna, huh? ¶ When did you plan on sharing the wealth, you sneaky dog? ¶ ⟨00090011000C0010@012A000C⟩ Listen... ¶ You can't reduce a nation to loot waiting to be divided. ¶ And more importantly, I made a vow to my mother. ¶ I'm going to succeed her as ruler of my homeland. ¶ ⟨0002⟩ Hey, Caellach... ¶ You're the one who killed my mother, aren't you? ¶ ⟨000C001100090010@01430009⟩ Yeah... Sorry 'bout that. Things happen, you know? ¶ C'mon, Joshua, don't hate me. ¶ This is war. There's nothing you can do about it. ¶ Besides, grudges get in the way of work, right? ¶ ⟨00090011000C0010@012A000C⟩ That's true. It's as you say. ¶ Listen, Caellach... I've got to kill you now. ¶ Don't hold it against me. ¶ ⟨000C001100090010@01430009⟩ You arrogant... You haven't changed a bit! ¶ I've always wanted to show you who's better, Joshua. ¶ And I'm even stronger than I used to be. ¶ I'm gonna wipe that smug look off your face for good!
#0b22 [33段] D ⟨000C0010@012A000C⟩ It's been a long time, Caellach. ¶ ⟨000C001100090010@01430009⟩ Is that really you, Joshua? How long's it been? ¶ ⟨00090011000C0010@012A000C⟩ About two years... What've you been doing? ¶ You know, that innkeeper's still mad you stiffed him. ¶ ⟨000C001100090010@01430009⟩ Oh, please... ¶ You telling me that old dog's still alive? ¶ ...How's the rest of the troop doing? ¶ ⟨00090011000C0010@012A000C⟩ They're getting by. ¶ Some of them ended up feeding the crows, though... ¶ ⟨000C001100090010@01430009⟩ Is that so? ¶ Those were good times, weren't they, Joshua? ¶ We were terrors on the battlefield and worse off it. ¶ ⟨00090011000C0010@012A000C⟩ Yeah, we were. ¶ You'd get carried away and pick fights with me... ¶ You always said the same thing: I will be king! ¶ ⟨000C001100090010@01430009⟩ Yeah. That's my dream. ¶ And I'll do anything to make it come true. ¶ What do you say, Joshua? Let's team up again? ¶ Leave those losers you're with and work for me. ¶ ⟨00090011000C0010@012A000C⟩ Sorry, can't do it. ¶ I'm not going to let you use me for anything. ¶ ⟨000C001100090010@01430009⟩ Bah... You're a cold fish, aren't you. ¶ That's one thing that hasn't changed about you. ¶ ⟨00090011000C0010@012A000C⟩ You haven't changed much either. ¶ You're still as shameless as ever. ¶ ⟨000C001100090010@01430009⟩ Ha ha! That's the truth. ¶ ⟨0002⟩ Well... ¶ You want to get started? ¶ ⟨00090011000C0010@012A000C⟩ Mm... Sure. ¶ ⟨000C001100090010@01430009⟩ I'm stronger than I used to be. ¶ No offense, but you're not in my league anymore. ¶ Don't hate me, Joshua. ¶ ⟨00090011000C0010@012A000C⟩ Same to you.
#0b23 [3段] D ⟨00090010@01420009⟩ I've no use for these bloodless minnows... ¶ Give me prey that will sate my bloodlust... ¶ ⟨0002⟩ I hunger!
#0b24 [1段] D ⟨00090010@01420009⟩ Urggh... Gaaaah!
#0b25 [2段] D ⟨00090010@01430009⟩ You're a stepping-stone... And I'm moving up. ¶ Don't take it personally.
#0b26 [2段] D ⟨00090010@01430009⟩ Bla... Blast... ¶ A bit more, and...a crown... would have been...mine...
#0b28 [15段] D ⟨000C0010@010200090010@011400090080@000C000A⟩ Eirika! ¶ ⟨000C⟩ Brother! ¶ ⟨000A⟩ You've done well, Eirika. ¶ ⟨000C⟩ Thanks to you, Ephraim. ¶ Ah... Wait a moment. I've something to give you. ¶ ⟨000A⟩ These are... ¶ ⟨000C⟩ These are the Sacred Twin relics of Jehanna. ¶ The ice sword Audhulma and the wind blade Excalibur. ¶ ⟨000A⟩ Jehanna's Sacred Twins? ¶ But it seems like we were too late... ¶ Jehanna Hall has fallen. ¶ ⟨000C⟩ Yes, and Queen Ismaire died resisting Grado. ¶ ⟨00080010@01220008⟩ Now that we have, at last, been reunited once again, ¶ perhaps this would be a good time to share information. ¶ I'm sure we all are most anxious to learn of what has happened.
#0b2b [12段] D ⟨00090010@0126000D0010@0120000D0080@000E000C⟩ Lady Myrrh. ¶ ⟨0009⟩ Saleh... ¶ ⟨000C⟩ I'm grateful to see you well. ¶ The people of Caer Pelyn will be overjoyed that you're safe. ¶ ⟨0009⟩ I must apologize to you, Saleh. ¶ You were there to protect me from the very start of my journey. ¶ When we were attacked, I was separated from you, and... ¶ I'm so sorry to have worried you. ¶ ⟨000C⟩ Lady Myrrh. ¶ As long as you are safe, we have nothing to be worried about. ¶ It will be my honor to serve you until your mission is complete. ¶ ⟨0009⟩ Thank you, Saleh.
#0b2c [7段] D ⟨00090010@01140009⟩ Eirika! ¶ ⟨000C0010@0102000C⟩ Brother? ¶ ⟨000C⟩ Is that really you? You're not some phantom, are you? ¶ ⟨0009⟩ No, it's really me. ¶ Hold. Enemies approach. ¶ ⟨00090011000C⟩ ...Ephraim. ¶ Even when we were children, you were always there to protect me.
#0b2d [9段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim. ¶ ⟨0009⟩ It's good to see you, Seth. You've served Eirika well. ¶ I knew my sister would be safe as long as you were with her. ¶ ⟨000C⟩ No, she's safe only because you came to our aid today. ¶ Our situation still is not one to promote optimism, but... ¶ ⟨0009⟩ Yes, this is the crux of the war. ¶ The majority of Grado's strength is arrayed before us... ¶ We're going to win, Seth. ¶ ⟨000C⟩ Yes, sir.
#0b2e [12段] D ⟨00090010@0114000C0010@01160009⟩ Forde! ¶ ⟨000C⟩ Ah, greetings, Prince Ephraim. Your timing is flawless, as ever. ¶ Riding in at the nick of time with your armor shining and your lance ready... ¶ It must be nice to be the dashing hero. I'd like to try it someday. ¶ ⟨0009⟩ ...That's just like you, Forde. ¶ You make even a crisis such as this seem like a stroll in the garden. ¶ ⟨000C⟩ They say that's one of my best traits. ¶ You know, Prince Ephraim, you've changed since the last time I saw you. ¶ You're more--how should I put it?--kingly? Is that even a word? ¶ ⟨0009⟩ You've changed a bit, too. It looks like the journey has made you strong. ¶ What say we show the Grado stragglers how tough we've become? Let's go! ¶ ⟨000C⟩ Music to my ears, milord.
#0b2f [15段] D ⟨00090010@0114000C0010@01180009⟩ Kyle! ¶ ⟨000C⟩ Prince Ephraim! ¶ ⟨0009⟩ You've done a great service in protecting Eirika all this time. ¶ Assigning you the task was the right thing to do. ¶ ⟨000C⟩ It was no task--it was an honor. I shall continue to protect her as best I can. ¶ Until your orders for me change, my prince, I'll guard her well. ¶ ⟨0009⟩ We'll do so together, Kyle, because this is where we join our forces. ¶ Let's you and I finish off these last remnants of Grado's army. ¶ ⟨000C⟩ Yes, sir! ¶ ⟨0009⟩ It looks like you've had plenty of chances to improve your swordsmanship. ¶ I expect you to surprise me out there. ¶ ⟨000C⟩ You've grown yourself, milord. ¶ You've the dignity of a king now. Like your father before you. ¶ ⟨0009⟩ D-do you mean that? You must be mistaken. ¶ ⟨000C⟩ I am not! It is precisely why I am, now and forever, your loyal servant!
