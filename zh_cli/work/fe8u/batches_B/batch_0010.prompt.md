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

#0cc3 [35段] D ⟨00090010@0121000C0010@0109000C⟩ Hey, you! ¶ ⟨0009⟩ Oh, hi, Ross. ¶ ⟨000C⟩ I have an answer for your brainteaser! ¶ ⟨0009⟩ You got it, huh? That's amazing! ¶ ⟨000C⟩ Y-yeah. The answer is... ¶ ⟨0009⟩ Yes, yes? ¶ ⟨000C⟩ Four times! ¶ ⟨0009⟩ You must have worked really hard to figure that out! ¶ ⟨000C⟩ See! See! I told you I'd get it! Fighting's not the only thing I'm good at. ¶ ⟨0009⟩ However, that's not the correct answer. ¶ ⟨000C0080@000E000C⟩ What do you mean? I can't believe it! Ugh! ¶ If that's not the right answer, then  what is? ¶ ⟨0009⟩ You were close.  The right answer is three times. ¶ ⟨000C⟩ Only three times? How? Tell me! ¶ ⟨0009⟩ The key is how many pebbles you put on the scales at first. ¶ First, put eight rocks each on either side  of the scale. ¶ The side with the lighter rock will be higher than the other, right? ¶ Or, if the sides are balanced, it means that the lighter rock is in the rest of the pile. ¶ So that was one turn on the balance.  The rest is pretty easy to figure out. ¶ Let's assume that the lighter rock was in the remaining pile of nine rocks... ¶ Then you'd put three rocks on each side of the scale. So that's the second turn. ¶ If either side of the scale tips, then the rock is in one of those two piles. ¶ If the scale is balanced, then the rock is one of the remaining three rocks. ¶ So, now you've figured out which group of three pebbles has the lighter one. ¶ What you do now is put one rock from this pile on each side of the scale. ¶ Like before, if the scale tips to one side,  the lighter pebble is on the scale. ¶ If the scale is balanced, then the remaining pebble is the lighter one. ¶ And that was the last turn on the scale. Did you get all that? ¶ ⟨000C⟩ Huh? Well, I think I got it... ¶ ⟨0009⟩ What?! I just explained it all very clearly. You still don't get it? That's really... ¶ ⟨000C⟩ Really what?! ¶ ⟨0009⟩ Um, nothing. Forget it. A ha ha ha ha! ¶ ⟨000C⟩ A ha ha ha what?  What do you mean forget it? ¶ ⟨0009⟩ Anyway, it's been fun hanging out. Let's get together again sometime, OK? ¶ ⟨000C⟩ It wasn't fun for me at all! Hey!
#0cc5 [22段] D ⟨00090010@011B000C0010@0109000C⟩ Um... Ahem. ¶ Are you Sir Gerik by any chance? ¶ ⟨0009⟩ What do you want, boy? ¶ ⟨000C⟩ Oh, my name is Ross. I'm the son of warrior Garcia. ¶ ⟨0009⟩ I see...... So, Ross, are you an axeman? ¶ ⟨000C⟩ Yeah! Don't be fooled by my appearance. I'm actually pretty good. ¶ ⟨0009⟩ Ha ha ha! If you say so. ¶ ⟨000C⟩ Well, I think so.  But it's important to keep improving. ¶ ⟨0009⟩ Why is that so important to you? ¶ ⟨000C⟩ My father is such an amazing warrior. ¶ I've always wanted to be worthy of the title son of Garcia. ¶ And I want to be able to go home and  rebuild my village. ¶ After that, I want to go on a voyage and train in the open ocean. ¶ And after that, I'd like to go back home. ¶ To do all this, I need to be the best warrior I can be. ¶ ⟨0009⟩ Those are admirable goals.  I'll help you out sometime. ¶ ⟨000C⟩ How? You'll give me a lesson? ¶ ⟨0005000C0080@000E000C⟩ Are you serious? That's great! ¶ ⟨0009⟩ I might not be able to beat your father, but I could teach you a thing or two. ¶ Why don't you try landing a hit on me? ¶ ⟨000C⟩ That'd be great! But before we start, let me go practice on those guys first! ¶ ⟨000C001100050009⟩ It's great that he's so eager to learn, but he's really not ready to go solo yet!
#0cc6 [27段] D ⟨00090010@0109000C0010@011B000C⟩ Ross, didn't you say that you wanted to go  on an ocean voyage to train yourself? ¶ The sea is a great place to train because it strengthens both the mind and body. ¶ ⟨0009⟩ Have you ever been on a voyage? ¶ ⟨000C⟩ Of course. I've escorted many commercial  ships before. ¶ It's embarrassing, but I got seasick for  the first few days. ¶ That was very painful. But I got used to it in a few days. ¶ It was a long trip. Nature was more brutal than the enemies who pursued us. ¶ But after the voyage ended, I realized that I grew up a lot. ¶ The sea is an amazing combination of  brutality and expansiveness. ¶ ⟨0009⟩ Now I definitely want to go on a  sea voyage. ¶ ⟨000C⟩ By the way, Ross, how's your injury from our last session? ¶ ⟨0009⟩ Oh, that little thing? It healed right up! ¶ ⟨000C⟩ Ha ha ha... You sure are tough, boy! ¶ ⟨0009⟩ Sir Gerik? ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ What should I do to be strong like you? ¶ ⟨000C⟩ That's a tough question... I would  have to say that it's all in the mind. ¶ ⟨0009⟩ Mind? ¶ ⟨000C⟩ If your desire to win is stronger than your opponent's, you've already won. ¶ Your mind is your most important weapon. ¶ ⟨0009⟩ Come to think of it, I have noticed that. ¶ At our last lesson, before we even started, I was thinking that I could never win. ¶ I guess it was like admitting defeat before even trying. ¶ All right! You've convinced me! ¶ I'll start strengthening my mind as well as my axe skills. ¶ Thank you, Sir Gerik. I can't wait until our next lesson! ¶ ⟨000900110005000C⟩ His energy is refreshing, but I must teach him patience next time.
#0cc7 [39段] D ⟨00090010@0109000C0010@011B0009⟩ Hey, Sir Gerik... ¶ ⟨000C⟩ What is it, Ross? You seem down today. ¶ ⟨0009⟩ Why is the sword stronger than the axe? ¶ ⟨000C⟩ What are you talking about? Just use a stronger axe to beat a sword. ¶ ⟨0009⟩ That's not what I mean! ¶ I want to be strong enough to split a silver sword with an iron axe. ¶ ⟨000C⟩ Your father... ¶ ⟨0009⟩ What about him? ¶ ⟨000C⟩ He could defeat many swordsmen with just one axe. ¶ ⟨0009⟩ So you've seen him in battle? ¶ ⟨000C⟩ Just once. He was leading a unit of the Renais army. ¶ He was swinging his axe at the front line. ¶ ⟨0009⟩ Wow, my dad was really strong, wasn't he! ¶ ⟨000C⟩ He was more than just strong.  He was like a war god. ¶ I have to be honest with you, Ross. I was on his enemy side at the time. ¶ ⟨0009⟩ What?! ¶ ⟨000C⟩ I was a mercenary hired by the other side. ¶ It was a fierce battle against Garcia's unit, and we ultimately had to retreat. ¶ Come to think of it, this is a perfect  example of the power of the mind. ¶ You see, I was so intimidated by Garcia that I had lost even before I started. ¶ That was an unforgettable failure for me. ¶ After that, I swore to myself that I would  be as strong as him with a sword. ¶ ⟨0009⟩ Wow, I can't believe Dad beat you down  like that! He's the greatest. ¶ But you're pretty great, too. ¶ ⟨000C⟩ Someone who lost to your father? ¶ ⟨0009⟩ Yeah! ¶ You might have lost that time, but you  became a great swordsman because of it! ¶ OK. I'm going to stop moping around. ¶ From this moment on, I swear that someday  I will destroy swords with my axe. ¶ You are my witness, Sir Gerik! ¶ ⟨000C⟩ Truly, you are the son of the warrior Garcia. ¶ ⟨0009⟩ That's not all! I'm also the best student of the master swordsman Gerik! ¶ ⟨000C⟩ When did you become my student? ¶ ⟨0009⟩ When I met you! ¶ ⟨0006⟩ Oh! ¶ ⟨0004⟩ Enemy detected! ¶ I'll catch you later! Give me another lesson someday, Sir Gerik. ¶ I'll be much stronger by then, and maybe I'll win a match with you! ¶ ⟨000900110006000C⟩ I believe he will surpass Garcia someday.
#0cc8 [24段] D ⟨00090010@010A000C0010@010C000C⟩ Neimi. ¶ ⟨0009⟩ Oh, hi, Colm... How are you doing? ¶ ⟨000C⟩ This is no time for pleasantries! You need to concentrate in battle! ¶ ⟨0009⟩ I was just being polite... ¶ ⟨000C⟩ I never thought I'd see you on the  battlefield. ¶ ⟨0009⟩ Well, I might not be the best, but when something needs to be done...I do it. ¶ ⟨000C⟩ It's amazing how war affects people. I mean, look at you. ¶ You're a bumbling crybaby, but even you've pulled yourself together temporarily. ¶ ⟨0009⟩ Uh... ¶ ⟨000C⟩ When we were little, you followed me  everywhere, tripping and crying... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ Oh! Sniff...  Why are you always so mean? Waaa! ¶ ⟨0009⟩ @0080@001D ¶ ⟨000C⟩ And now look at you! You're still following me everywhere, tripping and crying, ¶ but now you're doing it on the battlefield. ¶ ⟨0005⟩ Will you PLEASE stop your boo-hooing? ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ Sniff... OK... I'll try... ¶ ⟨000C⟩ Man, you can't do anything without me,  can you! And stop crying! ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ But... Sniff... ¶ ⟨000C⟩ What is it?! ¶ ⟨0009⟩ You're the one who's...making me cry. ¶ ⟨000C⟩ Ugh!
#0cc9 [28段] D ⟨00090010@010A000C0010@010C0009⟩ Whew! ¶ ⟨000C⟩ What are you doing? ¶ ⟨0009⟩ Oh! C-Colm... I-I was just restringing my bow... ¶ ⟨000C⟩ Wow. You really take after your grandfather. The way you handle your bow is great! ¶ ⟨0009⟩ Grandpa taught me how to shoot when I was little... ¶ ⟨000C⟩ Yeah. Your grandfather was a really top-notch archer. ¶ I still remember how he tried to shoot me. ¶ ⟨0009⟩ W-well, Colm... ¶ That's because you were stealing fruit from our tree. ¶ ⟨000C⟩ He really taught me how frightening an archer with a good shot can be. ¶ ⟨0009⟩ But... He never hurt you. ¶ He just wanted to scare you.  He missed on purpose. ¶ ⟨000C⟩ No, he was aiming for me. I was  just too fast for him to hit me. ¶ ⟨0009⟩ He never missed a target  when we went hunting. ¶ ⟨000C⟩ Well, then, I guess I'm just  faster than wild animals. ¶ ⟨0009⟩ Hee hee! Ha ha ha! ¶ ⟨000C⟩ Hey! You're laughing at me, aren't you? ¶ ⟨0009⟩ Hee hee! That's not true... ¶ It's just that... You haven't  changed much since then. ¶ ⟨000C⟩ What's that supposed to mean? ¶ ⟨0009⟩ J-just that you still exaggerate a lot. ¶ But now that I think about it, you've  always been on my side. ¶ ⟨000C⟩ Not always! ¶ And now especially, I can't always be there to protect you. ¶ I have many responsibilities to this unit, you know. ¶ ⟨0009⟩ I know... ¶ ⟨000C⟩ But I can't leave you alone, either. ¶ ⟨0009⟩ Thank you...
#0cca [50段] D ⟨00090010@010B000C0010@010C0009⟩ Waaaaaah! ¶ ⟨000C⟩ Neimi! ¶ ⟨0005⟩ What's wrong? ¶ ⟨0009⟩ Oh... Sniff... Colm... ¶ ⟨000C⟩ What's wrong? Did someone attack you? Are you hurt? ¶ ⟨0009⟩ No... ¶ ⟨000C⟩ Did someone say something mean to you? Did someone steal your mirror again? ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ That's not it... ¶ ⟨000C⟩ Then what is it? ¶ ⟨0009⟩ I j-just...have something in my eye... ¶ ⟨000C⟩ What?! ¶ ⟨00090010@010A0009⟩ Whew! It's gone now. ¶ ⟨000C⟩ I thought you were hurt! ¶ ⟨0009⟩ Colm... ¶ ⟨000C⟩ What's the matter now?! ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ Uh... I'm sorry for alarming you... ¶ ⟨0009⟩ But... I'm happy that-- I mean-- Thank you for caring for me... ¶ ⟨000C⟩ No need to get all mushy about it. You shouldn't cry so much. ¶ ⟨0009⟩ I know. The other day, when I was in battle, ¶ I was remembering all the times you helped me when we were little. ¶ ⟨000C⟩ Oh? ¶ ⟨0009⟩ Like that time I fell into the river and you came and rescued me. ¶ Or the time I broke Grandpa's bow. You helped me fix it. ¶ And all the times bullies picked on me, you defended me. ¶ ⟨000C⟩ Seriously, Neimi. You've always been such a crybaby. ¶ ⟨0009⟩ Yes, but... ¶ Because you were there with me, I was never sad... ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ When Grandpa died, you were by my side the whole time, holding my hand... ¶ ⟨000C⟩ Neimi... ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ Thank you, Colm. For then and now... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ I like you a lot... ¶ ⟨000C⟩ Oh... ¶ If anything is troubling you, come see me first, all right? ¶ I'll take care of anyone who makes you cry. ¶ ⟨0009⟩ I will... ¶ ⟨000C⟩ I think your haplessness is permanent. But don't worry, I'll take care of you. ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ Oh! Sniff... Colm... Sniff... ¶ ⟨000C⟩ Oh, no. I made you cry again, didn't I. ¶ ⟨0009⟩ Sniff... Yes... But for different reasons this time. ¶ ⟨000C⟩ That's better. ¶ ⟨0009⟩ Sniff... ¶ ⟨000C⟩ Neimi... ¶ I'm the only one who can make you cry. For now and ever, got that? ¶ ⟨0009⟩ All right...
#0ccb [24段] D ⟨00090010@010C000C0010@011E0009⟩ Hey, you! Have you seen a scary-looking woman? ¶ ⟨000C⟩ ...Scary-looking woman? Is she your sister? ¶ ⟨0009⟩ NO.  I don't have any sisters. ¶ The woman I'm talking about was  beautiful, but also very scary. ¶ Have you seen someone who fits that description? ¶ ⟨000C⟩ I don't think so. ¶ Beautiful but very scary... What do you mean by that? ¶ ⟨0009⟩ Well, I'm not exactly sure, either. ¶ I just heard from one of Gerik's mercenaries that there is a woman sword fighter here. ¶ Apparently, she's very talented and was  hired for an unbelievable sum. ¶ ⟨000C⟩ A woman sword fighter?? ¶ ⟨0009⟩ Rumor is that if you speak to her without thinking, ¶ she's likely to attack you out of nowhere! ¶ ⟨000C⟩ Is that so. ¶ ⟨0009⟩ Maybe her face is scarred from fighting. Yeah, that's probably it! ¶ She's beautiful, but has a very sad past behind that scar. ¶ And that's why she's so scary! ¶ ⟨000C⟩ A scarred face? A sad past? ¶ ⟨0009⟩ Or maybe it's because her lover was killed, and she's trying to avenge him. ¶ That seems equally plausible, doesn't it? ¶ Anyway, if you see her around, would you  tell her that I was looking for her? ¶ See ya. ¶ ⟨000900110006000C⟩ Well, I'm the only female sword fighter here. I guess he was looking for me. ¶ He is so clueless...
#0ccc [25段] D ⟨00090010@011E000C0010@010C000C⟩ Oh, hi, Marisa! I'm sorry for what I said the other day. ¶ I figured out that you were the scary woman I was talking about. ¶ I'm Colm. Nice to meet you. ¶ ⟨0009⟩ OK. ¶ ⟨0005⟩ So, what did you want from me? ¶ ⟨000C⟩ Oh, nothing special. ¶ I just wanted to meet the famous swordswoman. ¶ I was going to challenge you to a match, ¶ but I've seen you fight and know how good  you are. You'd beat me senseless. ¶ ⟨0009⟩ I'll accept a match with you anytime. ¶ ⟨000C⟩ Well, I don't know how else to say this. ¶ ⟨0005⟩ You're scaring me. ¶ ⟨0009⟩ Scaring? ¶ ⟨000C⟩ Yeah. It sounds funny, but you never look at the enemy... ¶ I mean...you don't care about the enemy at all. ¶ ⟨0009⟩ I have no idea what you're talking about. Speak English. ¶ ⟨000C⟩ I mean... Even when the enemy is right in front of you, ¶ you aren't even looking at him.  You're fighting something else. ¶ ⟨0009⟩ Something else? ¶ ⟨000C⟩ I'm not that smart, and I don't know  much about swords. ¶ So I can't say exactly who or what it is you are really fighting. ¶ ⟨0009⟩ I see. ¶ ⟨000C⟩ Um... What I mean to say is  good luck in all your battles. Um... ¶ That's it. See you later! ¶ ⟨0009⟩ The enemy...I'm really fighting?
#0ccd [38段] D ⟨00090010@011E000C0010@010C0009⟩ Colm. ¶ ⟨000C⟩ Hi, Marisa. ¶ ⟨0009⟩ I was thinking about what you were saying  the other day. ¶ ⟨000C⟩ You mean about you not fighting the enemy in front of you, but something else? ¶ Is that what you're talking about? ¶ ⟨0009⟩ Yes. ¶ ⟨000C⟩ What about it? ¶ ⟨0009⟩ Do you want to know? What I'm really fighting with? ¶ ⟨000C⟩ Huh? Y-yeah...... If you want to tell me, sure. ¶ ⟨0009⟩ What I'm really fighting with is... ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ My father. ¶ ⟨000C⟩ Your father?! ¶ ⟨0009⟩ Well, to be more precise, his shadow. ¶ ⟨000C⟩ Was he a swordsman also? ¶ ⟨0009⟩ He was one of the most famous swordsmen  in Jehanna. He was also a mercenary. ¶ ⟨000C⟩ I see why you're so good. ¶ ⟨0009⟩ Ever since I was a child, my father  taught me how to live as a mercenary. ¶ ⟨000C⟩ Since you were a kid? ¶ ⟨0009⟩ The harsh conditions of Jehanna breed strength and ruthlessness. ¶ The only way to survive is by being  a mercenary. ¶ ⟨000C⟩ Oh. ¶ ⟨0009⟩ My father is my parent, my teacher, and  above all, a mountain I must conquer. ¶ ⟨000C⟩ A mountain? ¶ ⟨0009⟩ Once I conquer the mountain, I can accomplish anything I want. ¶ ⟨000C⟩ That must be a...big mountain. ¶ ⟨0005⟩ So, where are you on the mountain? ¶ A third of the way up? Halfway up? Or can you already see the summit? ¶ ⟨0009⟩ ...I'm only at the base. ¶ ⟨000C⟩ You still have a long way to go, huh? ¶ ⟨0009⟩ ...Yes. I don't even know where the summit is yet. ¶ ⟨000C⟩ Well, then, you don't know how long  it will take, do you? ¶ ⟨0009⟩ I'll just keep climbing.  Even if it takes me forever... ¶ ⟨000C⟩ Oh. I see. ¶ Well, good luck. I'm sure you'll make  it to the top. ¶ ⟨0009⟩ Yes. Someday. For sure. ¶ ⟨0005⟩ You're...a nice guy. ¶ ⟨000C⟩ Ha ha ha! Oh, please. You're embarrassing me.
#0cce [29段] D ⟨00090010@0124000C0010@010C000C⟩ Hey, you! I know your secret. ¶ ⟨0009⟩ Huh? ¶ ⟨0005⟩ My secret? ¶ ⟨000C⟩ You're a thief, too, aren't you? ¶ Do you think that's acceptable behavior for someone in the princess's entourage? ¶ ⟨0009⟩ Ha ha ha! Where'd you learn a big word like entourage, boy? ¶ Not that it's any of your business, ¶ but Her Highness already knows about  my...hobbies. ¶ You're not, by any chance, trying to threaten me, are you? ¶ That's funny. I never thought I'd be reprimanded by a boy! ¶ ⟨000C⟩ Hey, old man, don't you talk down to ME! ¶ I'm not a boy. I'm Colm! And I'm not threatening you, either. ¶ I was just surprised that you're a thief because you dress so nicely. ¶ ⟨0009⟩ I assume you're in the same trade.  Those rags are a dead giveaway. ¶ Well, you may not take any pride in your appearance, but I'm different. ¶ Do you see this jacket? ¶ It has silk embroidery, a trend that  I started in Carcino. ¶ Where are the stitches, you ask? ¶ They're on the inside of the jacket. But I'm not going to show you. ¶ The truly cultured man cares about  every detail. ¶ It would be a waste of my time to even try to explain it to a poor urchin like you. ¶ ⟨000C⟩ Why are you bragging about something so lame? ¶ And I'm not a poor urchin! Man, I've  never met anyone as annoying as you! ¶ ⟨0009⟩ Oh, don't be so sensitive, little urchin. ¶ If you want to be like me, make more money. Improve your skills. ¶ The name of the game is making money.  Money is all that matters. ¶ It's your only way out. Work hard and escape from poverty. ¶ ⟨000C⟩ First of all, I don't want to be like you! Second of all, I'll show you! ¶ ⟨0009⟩ Well, don't pull a muscle, little urchin!
#0ccf [28段] D ⟨00090010@0124000C0010@010C0009⟩ Hey, urchin, have you made any money yet? ¶ ⟨000C⟩ Stop calling me urchin! ¶ I heard that your dad is a wealthy  merchant in Carcino. ¶ ⟨0009⟩ Yes. So what? ¶ My father is a wealthy merchant, and his son is a thief. ¶ Great family, huh? ¶ ⟨000C⟩ If you're rich, you don't need to steal. You can just buy whatever you want. ¶ ⟨0009⟩ You are so green, boy. Greener than the  fruit I left out for a month. ¶ ⟨000C⟩ What's that supposed to mean? ¶ I've never had dried fruit, so I don't know what you're talking about! ¶ ⟨0009⟩ Oh, that's too bad. ¶ Listen, urchin. Merchants are always stingy. It's part of who they are. ¶ And my father was especially stingy.  He gave us nothing for free. ¶ We had to work for everything we had. ¶ So my brothers and I learned the value of hard work from a young age. ¶ And this just happens to be my job. Get it? ¶ ⟨000C⟩ It's not easy being the son of a  merchant, huh? ¶ Forced to work from a young age. I had a tough childhood, too. ¶ I always had to hunt and garden with  my dad. ¶ I guess our lives aren't so different  after all, huh. ¶ ⟨0009⟩ Er, a little hunting and gardening  is quite different from actual work. ¶ You can see that just by looking at how you and I turned out. ¶ ⟨000C⟩ Well! I'll show you! ¶ Maybe you'll wake up one morning and find that something important to you is gone! ¶ Consider yourself warned, old man! ¶ ⟨0009⟩ You know, ¶ warning people of your plans isn't really the most effective thieving strategy. ¶ Anyhow, I look forward to seeing what you can muster.
#0cd0 [25段] D ⟨00090010@010C000C0010@0124000C⟩ Hi there, urchin. I haven't heard you bragging in a while. ¶ I thought maybe you gave up on your  big plans. ¶ ⟨0009⟩ I'm more persistent than you think I am. I came to see you because I remembered-- ¶ Wait, you haven't noticed yet? ¶ ⟨000C⟩ Noticed what? ¶ ⟨0009⟩ Ha ha ha! I won! ¶ ⟨000C⟩ What? Did you actually steal something? ¶ ⟨0004⟩ Don't tell me... ¶ ⟨0005000C0080@000E000C⟩ A ha! ¶ ⟨0009⟩ So you finally noticed! ¶ Yes, I secretly stole only the embroidery off your precious jacket. ¶ So, how's that for stealth? That's some pretty fine thieving, if I do say so myself. ¶ ⟨000C⟩ I see. The embroidery IS missing. Good work. ¶ It's a little early for a victory celebration, though. ¶ The embroidery was of a pony, correct? ¶ ⟨0009⟩ Huh? Yeah... ¶ ⟨000C⟩ Unfortunately for you, that was a fake. ¶ I knew you would try to steal it, so I replaced it with a fake beforehand. ¶ The real embroidery is of a phoenix. But I won't show it to you. Nope, never. ¶ ⟨000C0080@000F0009⟩ You! That's a cheap trick! ¶ ⟨00090080@000C000D⟩ In this business, anything goes. ¶ However, I'm impressed that you got as far as you did. ¶ I definitely don't want you for an enemy. ¶ ⟨000A⟩ Heh heh heh... Same here, I guess. I'm glad that we're on the same side. ¶ Now give me my boots!
#0cd1 [23段] D ⟨00090010@0118000C0010@010C000C⟩ Kyle, do you have a minute? ¶ ⟨0009⟩ What is it, Colm? ¶ ⟨000C⟩ Well... It's about Princess Eirika. ¶ ⟨0009⟩ Is something the matter with her? ¶ ⟨000C⟩ It was a while ago, but when she went  to bed, she was... ¶ ⟨0009⟩ What happened after she retired to her room? ¶ Colm, don't toy with me. Just tell me! ¶ ⟨000C⟩ The princess looked like she was  having trouble falling asleep. ¶ She kept pacing. ¶ ⟨0009⟩ Having trouble falling asleep? ¶ ⟨000C⟩ Yup. ¶ ⟨0009⟩ That's not good. ¶ It's very important for her to get enough rest during this tough march. ¶ This war has been very hard for Prince Ephraim and Princess Eirika. ¶ I'm sure she's probably spent a few  nights worrying, but-- ¶ ⟨000C⟩ Hey! I just remembered that I have this secret remedy my mother used to make. ¶ It started off as a freckle cream, ¶ but it turns out that it works pretty well  with insomnia, too. ¶ ⟨0009⟩ Really. That's a good idea. ¶ I'm sure Prince Ephraim and Lady Eirika would love to have something like that. ¶ ⟨000C⟩ OK, then. I'll give it to her next time I see her. ¶ I'll let you know how it goes. ¶ ⟨0009⟩ All right, Colm.
#0cd2 [17段] D ⟨00090010@0118000C0010@010C000C⟩ Kyle, big news! ¶ ⟨0009⟩ What is it this time, Colm? ¶ ⟨000C⟩ It's about Prince Ephraim. ¶ ⟨0009⟩ What? What happened? ¶ ⟨000C⟩ He's just like me! ¶ ⟨0009⟩ Just like you? In what sense? ¶ ⟨000C⟩ He hates studying, too! ¶ ⟨0009⟩ And...? That doesn't seem like news or anything. ¶ ⟨000C⟩ It's big news for me! And for you, too! ¶ The future of Renais is not looking good if he hates studying as much as I do. ¶ ⟨0009⟩ Don't worry about it. ¶ He might not like studying much, but no one is as bad as you. ¶ Besides, if you're bringing this up to denigrate him, you are in serious trouble. ¶ ⟨000C⟩ Not at all! ¶ I'm just worried about Prince Ephraim and Princess Eirika. ¶ ⟨0009⟩ I understand. But this news was really useless. ¶ In the future, please only bring me  relevant information.
