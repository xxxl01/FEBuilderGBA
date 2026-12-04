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

#0d17 [24段] D ⟨00090010@010F000C0010@01220009⟩ L'Arachel. ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ Are you sure you're supposed to be here? ¶ I wonder if you're truly here with the permission of your superiors. ¶ ⟨000C⟩ Of-of course I am! ¶ What gives you the right to speak to me in such a manner? ¶ ⟨0009⟩ Well, I have heard a bit about your wild behavior... ¶ ⟨000C⟩ H-how rude you are! ¶ If I were not a holy woman, I would beat you senseless. ¶ ⟨0009⟩ How savage YOU are. ¶ Perhaps you could learn self-control by observing Frelia's pegasus knights. ¶ Yes, there's something I'd like to show you. ¶ When the Frelia's pegasi gather in Walles Forest... ¶ It's a spectacle of such beauty... ¶ ⟨000C⟩ If it is beauty you seek, then Rausten is second to none. ¶ Do you know of Rausten's lofty peak Mount Mimir. ¶ I pity those who die without having gazed upon its breathtaking beauty. ¶ ⟨0009⟩ ... ¶ If you recommend it so highly, then yes, I would indeed like to see it. ¶ ⟨000C⟩ Yes. That would be splendid indeed. ¶ But there are many more equally beautiful places in Rausten. ¶ ⟨0009⟩ Then perhaps you should tell me about them for future reference. ¶ And in return, I shall take time to tell you about the beautiful places in my kingdom. ¶ ⟨000C⟩ Yes, I would love to hear more.
#0d18 [32段] D ⟨00090010@010F000C0010@01220009⟩ The Theocracy of Rausten certainly sounds like a spectacular land. ¶ ⟨000C⟩ As does Frelia, much more than I imagined it would. ¶ And yet... ¶ ⟨0009⟩ You mean to ask which is the more spectacular? Is that it? ¶ ⟨000C⟩ What? That's no question at all! Rausten is clearly superior in every way. ¶ ⟨0009⟩ I expected you would say so. ¶ But what of the truth? Your opinion is subjective, is it not? ¶ ⟨000C⟩ Well...um... All opinions are subjective, ¶ but I'm sure an objective evaluation would yield the same result. ¶ ⟨0009⟩ To prove that, we will need some fair and impartial third in our discussion. ¶ ⟨000C⟩ Indeed! And I have a splendid idea. ¶ Let the pair from Renais judge. ¶ Surely Ephraim and Eirika can come to a proper decision. ¶ ⟨0009⟩ Of course. I agree completely. ¶ I think I should remind the two of all the wonder Frelia holds. ¶ ⟨000C⟩ Then it's decided. ¶ They will visit both of our homes, and we'll show them such splendor as to ¶ leave them breathless. ¶ Invitations to tour our two nations will surely have them overjoyed. ¶ ⟨0009⟩ It would only be natural. ¶ ⟨000C⟩ It would be natural. ¶ Very well then. Let us deal with this evil and take those two home with us. ¶ First and foremost, it is a competition to see whose land is more magnificent! ¶ ⟨0009⟩ I can see this whole affair has you very enthralled. ¶ I cannot say where this little competition will lead us... ¶ But I am more than happy to go up against you. ¶ ⟨000C⟩ Don't blame me if you regret our contest later, though. ¶ You may be composed before others, but you'll surely be lonely on your own. ¶ ⟨0009⟩ Be warned yourself. Your words here may prove embarrassing to you later. ¶ ⟨000C⟩ It's not a problem. ¶ This is just another contest in the name of all that is holy and true. ¶ ⟨0009⟩ Ah, very well then.
#0d19 [29段] D ⟨00090010@011C000C0010@011B000C⟩ Tethys. How are you feeling? ¶ ⟨0009⟩ Oh, Chief. Things are as fine as one could expect. ¶ But I've been dancing so much I've worked up quite a sweat. ¶ At this rate I may even lose a few inches off of my waistline. ¶ Who knows, maybe my figure will be even more alluring than before. ¶ ⟨000C⟩ Ha ha ha! Well, I'm not sure that's even possible, but keep up the good work. ¶ Your dancing has had quite a restorative  effect on the troops. ¶ ⟨0009⟩ Really? I'm happy to hear it. I must keep dancing then, mustn't I? ¶ ⟨0002⟩ Oh, I almost forgot, Chief. ¶ I have good news, and then I have better news. ¶ ⟨000C⟩ What's the good news? ¶ ⟨0009⟩ I hear today's meal is one of your favorites, herbed stew. ¶ ⟨000C⟩ Oh, that is good news! It's been quite a while since I've had any. ¶ And the even better news? ¶ ⟨0009⟩ In this next battle, you'll get your hands on some sort of an incredible treasure. ¶ ⟨000C⟩ A treasure? ¶ ⟨0009⟩ Yes, that's right, some sort of treasure. ¶ ⟨000C⟩ Ha ha ha! I see. I don't know what it might be, but I can't wait for it. ¶ Nor for today's meal. ¶ ⟨0009⟩ I'm going to continue dancing a bit longer so as to work up a healthy appetite. ¶ ⟨000C⟩ So tell me, Tethys, when did you first start dancing? ¶ ⟨0009⟩ Oh... Well, that would have been... ¶ ⟨000C⟩ Hm? ¶ ⟨0006⟩ What's the matter? ¶ ⟨0009⟩ Um, well... ¶ Yes, it was long ago. Back when Ewan was still young. ¶ ⟨000C⟩ What is it, Tethys? ¶ ⟨0009⟩ ...I'm sorry, Chief. I'll explain  it  another time. Can we drop it for now? ¶ ⟨000C⟩ Tethys...
#0d1a [38段] D ⟨00090010@011C000C0010@011B0009⟩ Chief. ¶ The truth is, Ewan and I? We were abandoned by our parents. ¶ ⟨000C⟩ ... ¶ ⟨0005⟩ Oh, I see... ¶ ⟨0009⟩ Um... ¶ I wandered about with little Ewan in tow. He had no idea what was happening. ¶ I was a child myself with no job. ¶ We went to bed hungry every night, and our clothes were rags... ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Then one day I said to myself, We cannot go on like this! ¶ I watched a dancer on a street corner and memorized all of her moves. ¶ I wasn't a very coordinated child and it was so difficult. ¶ I didn't have real shoes, so my feet were a mess of blisters, ¶ and I fell so many times I was covered in cuts and bruises. ¶ It was painful. And miserable. And very, very difficult. But I never cried. ¶ Because if were to cry, he would cry. And I loved seeing Ewan's smiling face. ¶ I wanted him to smile all the time, so I worked hard so he could. ¶ ⟨000C⟩ Tethys... ¶ ⟨0009⟩ Tee hee hee. What a sad and miserable tale. I'm sorry. ¶ I was reminded of it all just recently, and I was overcome with emotion... ¶ But that's how I earned the dancing skills and physique I have now! ¶ All of the hard work I did back then  has made me the woman I am today. ¶ ⟨0009⟩ @0080@001F ¶ ⟨00050009⟩ @0080@001C ¶ ⟨0009⟩ What do you say to that? ¶ ⟨000C⟩ I'm not sure what to say. ¶ So before you met up with us, the two of you had a rough time of it, did you? ¶ ⟨0009⟩ OK, that's enough. The past is the past! You mustn't tell anyone about this. ¶ I don't share this story with others. I only told you because you're the chief. ¶ A story of toil and hardship doesn't quite  fit my mysterious image, does it? ¶ ⟨0002⟩ You know what I'd like? ¶ ⟨0005⟩ For you to tell me more about you. ¶ ⟨000C⟩ Sure. Another time, though, OK? ¶ ⟨0009⟩ All right. Let's see this thing through to the end. ¶ If we do our best, good things will come of it. And then better things after that. ¶ Right, Chief? ¶ ⟨000C⟩ Right, Tethys. You be careful. ¶ ⟨0009⟩ Of course! And you too, Chief!
#0d1b [68段] D ⟨00090010@011B000C0010@011C000C⟩ Um, Chief, there's actually one thing I've been wanting to ask you. ¶ ⟨0009⟩ And what's that? ¶ ⟨000C⟩ Sorry if this brings up any bad memories, but how'd you get that scar on your face? ¶ ⟨0009⟩ This? ¶ I got this beauty when I had just started out as a mercenary. ¶ ⟨0002⟩ I was still a novice, but I was feeling pretty good about my swordsmanship. ¶ I got to a point where I was arrogant enough to believe no one could best me. ¶ Then one day it happened... It's something I've never been able to forget. ¶ ⟨000C⟩ What happened? ¶ ⟨0009⟩ It was just another battle. I'd been hired on as another sword and then I met him. ¶ He was a knight from some country or another. ¶ I had fought knights on several other occasions and had beaten them all. ¶ Even though he was a bit tougher, I was sure I'd defeat him in the end. ¶ That's what I thought. ¶ But... ¶ ⟨0002⟩ His strength was beyond me. I may as well  have been using a broomstick to fight. ¶ I remember thinking, What a tiny little world I've been living in. ¶ He crushed me effortlessly, and the wound he inflicted became this lovely scar. ¶ ⟨000C⟩ I see... ¶ ⟨0009⟩ I was truly frightened. It was the first time I'd experienced fear as a mercenary. ¶ So this knight saw how scared I was and said, Go. ¶ He didn't kill me. He let me escape. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ I was humiliated and ashamed. ¶ My eyes were finally opened to  my own weakness. ¶ It goes without saying I lost every shred of self-confidence. ¶ ⟨00020005⟩ I still dream about it sometimes. It wakes me up every time. ¶ I've never forgotten that knight. He thought I was weak and pathetic. ¶ ⟨000C⟩ Chief... ¶ ⟨0009⟩ I was young and stupid. This scar is my punishment. ¶ ⟨000C⟩ But that knight spared your life. ¶ Because of that, good things and better things have happened? ¶ ⟨0009⟩ What do you mean, Tethys? ¶ ⟨000C⟩ First of all, Chief, you're alive. ¶ If you had died, all the good times you've had since that day, ¶ and all the joy you're sure to have from this day onward, wouldn't exist. ¶ And another thing, because you lived, you made many friends and you met me. ¶ I also don't think that knight thought you were pathetic. ¶ I think he saw a young man with his whole life ahead of him. ¶ That's why he let you go. ¶ ⟨0009⟩ Tethys... ¶ ⟨000C⟩ Yep. ¶ ⟨0005⟩ I'm sure that's it. So try thinking about it in a more positive light. ¶ ⟨0009⟩ Ha ha ha. ¶ ⟨0004⟩ You're right. I was a lot calmer after that. ¶ And while I've had hard times, there've been far more good times. ¶ I guess you could say I owe my success as a mercenary to that knight. ¶ ⟨000C⟩ Yep. You've got your knight, ¶ and I've got my dancer. Thanks to the two of them, the two of us are here now. ¶ Say, Chief, why don't we become like them? ¶ I think we should work at being inspirations to other people. ¶ ⟨0009⟩ Hm...good idea. ¶ ⟨0002⟩ Thanks, Tethys. I think I'll sleep soundly tonight. ¶ ⟨000C⟩ Good. ¶ ⟨0005⟩ You know, Chief, I'm really happy. ¶ ⟨0009⟩ Yeah, me, too. I've got a life I enjoy  and good companions. ¶ All that and a wonderful woman to love. Everyone should be so lucky. ¶ ⟨000C⟩ Oh! ¶ ⟨0005⟩ Chief! ¶ ⟨0015000C0080@000C00090080@000A001C000A⟩ @0080@001D ¶ ⟨0008⟩ Whoa! ¶ ⟨0006⟩ ... ¶ ⟨0008⟩ @0080@001E ¶ ⟨0008⟩ Hey now... This is a battlefield. This isn't the place for that... ¶ ⟨000A⟩ No one's looking... ¶ ⟨0008⟩ Um... ¶ ⟨0008⟩ @0080@001D ¶ ⟨0008⟩ Oh, all right...
#0d1c [32段] D ⟨00090010@011B000C0010@011E0009⟩ Hello, Marisa. ¶ ⟨000C⟩ Chief. ¶ ⟨0009⟩ How're you doing? Your sword still sharp? ¶ ⟨000C⟩ Same as always. ¶ ⟨0009⟩ You're not seriously injured or ill, are you? ¶ ⟨000C⟩ No. ¶ ⟨0009⟩ I see. So you can continue on? ¶ ⟨000C⟩ Yes. Why all the questions? ¶ ⟨0009⟩ Oh. ¶ I'm the commander, you know? I'm supposed to check on you now and then. ¶ Well, see you later. ¶ ⟨000C⟩ Wait. ¶ ⟨0009⟩ Hm? ¶ ⟨000C⟩ I'd like you to keep talking. ¶ I don't mind talking to you. ¶ ⟨0009⟩ You know, we've known each other for a long time, so I understand you... ¶ But listen, Marisa, it wouldn't hurt you to be a bit more sociable. ¶ Not for me, mind you, but some of the others have a hard time working with you. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Speaking of which, when I first met you, you were always working alone. ¶ I remember thinking how odd that was. ¶ I figured a woman as beautiful and talented as you would have men all around her. ¶ ⟨000C⟩ Don't need 'em. ¶ ⟨0009⟩ You see, that's what I'm talking about! Your beauty belies your words. ¶ ⟨000C⟩ Chief? ¶ ⟨0009⟩ Hm? ¶ ⟨000C⟩ Do you like sociable women? ¶ ⟨0009⟩ Um...sure, I guess. I mean, doesn't everyone? ¶ If you go to an inn, aren't the sociable gals the most popular? ¶ ⟨000C⟩ I understand. OK. I'll be more sociable. ¶ This better? ¶ ⟨0009⟩ Huh?!
#0d1d [30段] D ⟨00090010@011E000C0010@011B000C⟩ Say, Marisa. ¶ ⟨0009⟩ Hello. ¶ ⟨000C⟩ Listen, you've been acting a bit odd lately. ¶ You don't talk to me as much as you used to. ¶ ⟨0009⟩ ... ¶ I'm practicing. ¶ ⟨000C⟩ Practicing? Practicing what? ¶ ⟨0009⟩ Being sociable. ¶ ⟨000C⟩ Oh... ¶ Because it's you I'm going to assume that you're serious. ¶ You know what I said before? I wasn't really serious, so don't worry about it. ¶ ⟨0009⟩ But. ¶ I've practiced. ¶ I'm a bit more sociable. ¶ ⟨000C⟩ In what way? You don't appear to have changed at all. ¶ ⟨0009⟩ You're wrong. Let me show you. ¶ ⟨000C⟩ What? You're going to be sociable? This I've got to see. ¶ Well, go ahead. ¶ ⟨0009⟩ You won't laugh, will you? ¶ ⟨000C⟩ No, I won't laugh. ¶ ⟨0009⟩ Truly? ¶ ⟨000C⟩ Yes, I promise. ¶ ⟨0009⟩ Here goes... ¶ ⟨0002⟩ Hello, Gerik! Wonderful day for a battle, isn't it! ¶ ⟨0006000C⟩ ...... ¶ ⟨0009⟩ Why are you looking away? ¶ ⟨000C⟩ N-n-no...reason... ¶ ⟨0006⟩ Mmha... ¶ Bwa ha ha ha ha! ¶ ⟨0009⟩ Oh!
#0d1e [33段] D ⟨00090010@011E000C0010@011B000C⟩ C'mon, Marisa, don't be like that. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ I'm sorry, I didn't mean to laugh. Are you still mad? ¶ ⟨0009⟩ I'm mad. ¶ ⟨000C⟩ Forgive me. I really and truly apologize. ¶ Still mad? ¶ ⟨0009⟩ I'm still mad. ¶ ⟨000C⟩ Sigh. OK, I get it. ¶ What do I have to do to get you to forgive me? ¶ I don't have much gold, but I could get you a snack... ¶ ⟨0009⟩ You're the chief. ¶ You don't have to apologize. ¶ Just give orders. ¶ ⟨000C⟩ Well, I know, but I was wrong. I was the bad guy. ¶ My crime was not being sensitive to your feelings. ¶ I tell you what, I'll buy you anything you want. ¶ ⟨0009⟩ You're soft. ¶ Leaders are normally harsher than you. ¶ You're too nice. Too nice to all of us. ¶ That's why... ¶ ⟨000C⟩ That's why what? ¶ ⟨0009⟩ Nothing. ¶ ⟨000C⟩ Well, I said too much and I'm sorry. You're fine just the way you are. ¶ ⟨0009⟩ Really? ¶ ⟨000C⟩ Yeah, of course. ¶ ⟨0009⟩ Th-then... If you would... ¶ I wouldn't be mad anymore. ¶ ⟨000C⟩ Hm? ¶ ⟨0005⟩ What did you say? ¶ ⟨0009⟩ Nothing. Forget it. ¶ ⟨000C⟩ C'mon, it wasn't nothing. ¶ If it'll put you in a better mood, I don't have a problem with... ¶ ⟨0009⟩ Forget it!
#0d1f [28段] D ⟨00090010@0120000C0010@011B000C⟩ Hello, Saleh! ¶ ⟨0009⟩ Gerik... ¶ ⟨000C⟩ Imagine! You and me fighting together. Life's full of surprises, isn't it? ¶ ⟨0009⟩ I suppose so. ¶ ⟨000C⟩ So, what do you think of our commander? ¶ ⟨0009⟩ I'm here. There's your answer. ¶ ⟨000C⟩ Good point. ¶ You know this job seems to have more meaning than any of my previous ones. ¶ And it's not because it deals with the continent and all the nations and all that. ¶ I simply want to accomplish my employer's goals. That's my prime motivation. ¶ ⟨0009⟩ I think it will all work out. As long as you and I are here... ¶ ⟨000C⟩ Ha ha ha! Well said. No one can touch us, is that it? ¶ I do imagine with us in the field we'll win most battles, eh? ¶ Can't get overconfident, though. ¶ ⟨0009⟩ Mm. ¶ ...... ¶ ⟨000C⟩ Huh? What is it? ¶ ⟨0009⟩ Gerik... Do you... ¶ ⟨000C⟩ Do I what? ¶ ⟨0009⟩ Nothing... Pay me no mind. ¶ ⟨000C⟩ C'mon, now. What is it? ¶ ⟨0009⟩ Forgive me. It's nothing... ¶ ⟨000C⟩ All right... ¶ ⟨0005⟩ Well then, let's get going. ¶ When there's a break in the fighting, we should get together for a meal. ¶ ⟨0009⟩ Very well. ¶ We'll eat to our mutual good fortune... ¶ ⟨000C⟩ Yes, to luck!
#0d20 [39段] D ⟨00090010@011B000C0010@01200009⟩ Tell me, Saleh, how fares the elder? ¶ ⟨000C⟩ She hasn't changed a bit. ¶ ⟨0009⟩ Is that so? ¶ You know I was so surprised the first time I visited Caer Pelyn. ¶ The elder's eyes...they were not the eyes of your average person. ¶ They were filled with a lifetime's wisdom and seemed to look right through you. ¶ Deep...and sharp. And they were so clear. ¶ I've looked into the eyes of many people, but no one had eyes like hers. ¶ But the thing about the elder is that her eyes weren't harsh, or judgmental. ¶ That's what I like about her. ¶ Actually, when I first met her, she intimidated me. ¶ But she treated me with such kindness. ¶ She's why I grew to enjoy Caer Pelyn,  even if it doesn't have any nightlife! ¶ I want you to take good care of the elder, Saleh. ¶ ⟨000C⟩ Yes, I intend to. ¶ ⟨0009⟩ You say the right words, Saleh, but are you being sincerely considerate? ¶ ⟨000C⟩ Considerate? ¶ When I'm home, I look after  her personal belongings. ¶ I also take care of her meals and watch over her health... ¶ ⟨0009⟩ That's only natural. You have no idea what I'm talking about, do you? ¶ That's just like you, though. ¶ ⟨000C⟩ Is there...something else I should be doing? ¶ ⟨0009⟩ Next time you go home, make sure you take her a gift. ¶ Bring her some jewelry or something that's popular in town. ¶ ⟨000C⟩ But... ¶ ⟨0005⟩ I don't know what she likes... ¶ ⟨0009⟩ Oh, please, Saleh. That's not the issue. ¶ Simply receiving that sort of present from her grandson will make her happy. ¶ ⟨000C⟩ Oh...is that so? ¶ ⟨0009⟩ That's what I'm trying to tell you. ¶ ⟨000C⟩ I understand. I'll take it into consideration. ¶ ⟨0009⟩ When we next pass through a city, I'll help you pick something out. ¶ ⟨000C⟩ That would be helpful. ¶ ⟨0009⟩ Studying magic is all well and good, but you should pay attention to these things, too. ¶ And in your case, you need to work on understanding women's hearts. ¶ ⟨000C⟩ ...... ¶ I'll look into it. ¶ ⟨0009⟩ Ha ha ha. ¶ ⟨0004⟩ I'll help you out in that area, too.
#0d21 [38段] D ⟨00090010@011B000C0010@0120000C⟩ Gerik... ¶ ⟨0009⟩ Hm? What is it, Saleh? You look even more serious than usual. ¶ ⟨000C⟩ Gerik... You truly despise me, don't you? ¶ ⟨0009⟩ Huh?! ¶ ⟨0005⟩ What? ¶ ⟨000C⟩ I... ¶ ⟨0009⟩ ... ¶ ⟨000C⟩ Your friend, I... ¶ ⟨0009⟩ Don't say it, Saleh! ¶ ⟨0006⟩ That was an act of fate. Right? ¶ All you did was brush those sparks away from yourself. ¶ ⟨000C⟩ Gerik... ¶ ⟨0009⟩ Listen, we're mercenaries. ¶ We end up working together with old foes, and crossing blades with former allies. ¶ It's just part of the job. ¶ My friend Zabba died by your act. That much is true. ¶ And at that moment, I could think of  nothing but avenging him! ¶ But after that, you saved my life... ¶ We became friends. That's the truth of it, isn't it? ¶ ⟨000C⟩ Yes... ¶ ⟨0009⟩ I trust you now. You are my friend. ¶ I'm not lying to you. I don't lie to my friends. ¶ That's something I don't do. ¶ ⟨000C⟩ And you are my friend. ¶ Since that day, it's you who has saved me time and time again. ¶ ⟨0009⟩ We're all human after all. Helping our friends is part of our nature. ¶ ⟨000C⟩ Gerik... ¶ You... You're a good man... ¶ ⟨0009⟩ That's enough of that! You keep that up and I'll be blushing like a schoolgirl. ¶ ⟨000C⟩ Ha! ¶ ⟨0009⟩ Hey! Ha ha ha! I caught a rare glimpse of you smiling. ¶ Listen, Saleh, I know we're risking our lives here, but this war's not our whole lives. ¶ Let's not do anything stupid. We're going to get past this. ¶ Then you're going to haul your carcass back to Caer Pelyn and care for the elder! ¶ ⟨000C⟩ Yes... And you'll visit, too. ¶ ⟨0009⟩ Sure. When things calm down I'll let you throw me a feast. ¶ I can't wait to have Caer Pelyn's famous mutton stew again. ¶ ⟨000C⟩ We'll be waiting for you, Gerik.
#0d22 [15段] D ⟨00090010@011C000C0010@0121000C⟩ Hey, Tethys! Check out my magic!? ¶ ⟨0009⟩ Ewan! How many times am I going to have to say it? ¶ This isn't a field trip. Please promise me you'll behave. ¶ ⟨000C⟩ Oh, you don't have to worry about me. ¶ But since I'm here, I'd like to be of use. Otherwise I'm just in the way. ¶ You gotta let me do something. ¶ ⟨0009⟩ You have a point, but you're still too young. ¶ ⟨000C0080@000E000C⟩ Too young? I'm not a child anymore! I can look after myself! ¶ ⟨0009⟩ What are you talking about? You're not a full-fledged mage, are you? ¶ ⟨000C⟩ Well, no, not yet. But someday I'm gonna be one of the best mages ever! ¶ These soldiers recognize my talent. That's why I'm here on the battlefield. ¶ Just watch me! You wouldn't say that I'm too young or inexperienced if you saw me! ¶ ⟨000C001100090080@000C000A⟩ Wait! Ewan, wait up! ¶ Oh, he's gone... ¶ Only a child would say something like, Just watch me.
#0d23 [31段] D ⟨00090010@0121000C0010@011C0009⟩ Hey, Tethys. You've been getting pretty chummy with that guy lately. ¶ ⟨000C⟩ What do you mean, Ewan? Who's that guy? ¶ ⟨0009⟩ You know, THAT guy. Look, he's right over there... ¶ And that guy waving his sword around... ¶ I'd say you've been a little too friendly with all of them! ¶ ⟨000C⟩ Too friendly? I wonder. I think chatting now and again is normal. ¶ Wait a minute... Ewan, are you feeling jealous? ¶ ⟨00090080@000B0009⟩ D-don't be stupid. That's not it at all! ¶ ⟨000C⟩ Hold on. ¶ You know, that man told me he found a frog in his boots the other day. ¶ And that man woke up to find half his moustache shaved off. ¶ You wouldn't know anything about that, would you? ¶ ⟨0009⟩ N-no. This is the first I've heard of it. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ Um, yeah... ¶ ⟨000C⟩ Ooh! It WAS you, wasn't it? ¶ Ewan, you can't do things like that. Even if it is kind of funny. ¶ ⟨0009⟩ But they're morons! All they do is get you to dance, and then they run around ¶ on the battlefield challenging each other to contests of strength and valor! ¶ They're dumb braggarts, and I was just taking 'em down a peg. ¶ But I'm not jealous! ¶ ⟨000C⟩ All right, all right. ¶ I'll keep your secret this time,  but you must stop! ¶ ⟨0009⟩ They're the troublemakers, you know? Oh...OK. I got it. ¶ I'll leave 'em alone. But, Tethys? ¶ ⟨000C⟩ What is it? ¶ ⟨0009⟩ I'll always be here to protect you. I'm not too young for that! ¶ So instead of always helping those guys, dance for me once in a while. ¶ I know it'll make me stronger! ¶ ⟨000C⟩ Ewan... ¶ ⟨0009⟩ I'll see you later! You gotta promise to dance for me!
#0d24 [29段] D ⟨00090010@011C000C0010@0121000C⟩ It's not such a good idea for you to dance too close to the front lines. ¶ ⟨0009⟩ Hee hee! Thanks for worrying about me, Ewan. ¶ But are you sure it's not just the jealousy talking? ¶ ⟨000C⟩ Th-that's not it at all! It's dangerous! That's it! ¶ ⟨0009⟩ I'm sorry, I'm sorry. But you know, Ewan... ¶ Since you joined up with the army, you really have gotten stronger. ¶ ⟨000C⟩ I have, haven't I? So I'm no longer a novice, right? ¶ ⟨0009⟩ No, you've truly grown. I'm glad, but also a little sad. ¶ ⟨000C⟩ Hmm. So when I'm a full-fledged mage, you're gonna be sad? ¶ ⟨0009⟩ I guess so. A little sad, anyways. ¶ I'm so much older than you that I've always thought of you as a child. ¶ That's why I always thought I had to protect you. ¶ ⟨000C⟩ You know, at the beginning of all of this  I really was treating it like a game. ¶ Then I saw the dangers you faced to help everyone. ¶ I knew I couldn't treat it like a game any longer. ¶ ⟨0015000C0080@000D000B⟩ Battles threaten people's lives and need to end quickly. ¶ That's why I need to boost my powers. I want to help you and the others. ¶ I have to become a full-fledged mage to really do my part. ¶ So, don't be sad. I just want to protect you... ¶ ⟨0009⟩ Ewan... ¶ ⟨001500090080@000C0005000B⟩ You've been looking after your little brother for so many years. ¶ Now it's my turn to return the favor. I mean, I am the man of the family. ¶ So from now on, I'm gonna be helping  you out. ¶ ⟨000A⟩ Thank you, Ewan. Hearing you say that makes me very happy. ¶ It proves to me how much you've truly grown. ¶ But that doesn't mean you need to rush off on your own or anything. ¶ If I thought you didn't need me anymore, I would feel really sad. ¶ ⟨000B⟩ There's no reason to get all weepy. ¶ No matter how old I get, you'll always be my big sister. My one and only.
#0d25 [25段] D ⟨00090010@011E000C0010@011C000C⟩ Say, Marisa, you're left-handed, right? ¶ ⟨0009⟩ How did you know that? ¶ ⟨000C⟩ Well, when you're carrying a sword, don't you always have it in your left hand? ¶ ⟨0009⟩ No, I can use either hand... But my left hand is stronger. ¶ ⟨000C⟩ So that's like a warning sign: left hand equals danger. ¶ ⟨0009⟩ Warning sign... ¶ ⟨000C⟩ So why is it you always sleep on your right side? ¶ You know you never roll over in your sleep? ¶ And even the slightest noise causes you to spring up. Do you ever really sleep? ¶ ⟨0009⟩ I have to do that. Otherwise I wouldn't survive. ¶ ⟨000C⟩ Wouldn't survive? You must be exaggerating. ¶ ⟨0009⟩ I sleep with my dominant arm up. ¶ That way, if I'm attacked, my good arm is ready to go. ¶ ⟨000C⟩ Huh... ¶ Do all sword fighters sleep that way? ¶ ⟨0009⟩ If your dominant arm is cut, you're at a disadvantage in battle. ¶ That means death. ¶ ⟨000C⟩ But doesn't your arm ever fall asleep? Aren't there times when you can't use it? ¶ ⟨0009⟩ No. My father trained me when I was a child, so that doesn't happen. ¶ ⟨000C⟩ When you were a child? How? Kids always roll around in their sleep. ¶ ⟨0009⟩ My father placed blunt swords at my sides when I slept to keep me from moving. ¶ ⟨000C⟩ Your father did that? But that's so dangerous... ¶ ⟨0009⟩ No, the blades were rounded and dull. And it worked. I don't roll over when sleeping. ¶ ⟨000C⟩ Wow, sword fighters have some intense training methods, don't they? ¶ I'm glad I was an average kid. I mean, I was poor, but at least I slept freely.
