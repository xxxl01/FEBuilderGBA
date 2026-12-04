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

#0d26 [15段] D ⟨00090010@011C000C0010@011E000C⟩ Tethys. Are you right-handed? ¶ ⟨0009⟩ Will wonders never cease? You actually started a conversation. ¶ ⟨000C⟩ When you dance, you often begin by putting your right foot forward. ¶ ⟨0009⟩ Now I'm really amazed. I can't believe you noticed. ¶ But footwork in dancing has nothing to do with being right- or left-handed. ¶ Dancing is a way of expressing feelings through body movement. ¶ All of one's experiences are incorporated and displayed in the way one dances. ¶ ⟨000C⟩ Experiences? What kind of experiences? ¶ ⟨0009⟩ That, my dear, is my little secret. Mine may be a bit unique, though. ¶ My life's taken some odd turns, but it's because of them that I started dancing. ¶ And when I'm dancing, I'm happy. ¶ ⟨000C⟩ Hmmm. Your dances give people courage. ¶ Dancing suits you. ¶ ⟨0009⟩ Doesn't it, though? All the mercenaries tell me that, too. ¶ Now that you understand my dancing, you're truly a member of Gerik's team.
#0d27 [32段] D ⟨00090010@011E000C0010@011C000C⟩ Tell me, Marisa, have you ever thought about wanting to be reborn? ¶ ⟨0009⟩ Reborn? ¶ ⟨000C⟩ You know, coming back as someone else after you die? ¶ If you were going to be reborn, what would you like to be? ¶ Perhaps a beautiful dancer like me? ¶ ⟨0009⟩ I'm fine with being me. I can't imagine anything else. ¶ ⟨000C⟩ I thought that's what you'd say. ¶ Actually, I thought of lots of things, but really can't imagine any other life. ¶ I guess that means that in spite of all the hardships we've faced, we're really happy. ¶ ⟨0009⟩ I suppose so... ¶ ⟨000C⟩ Living in this age means that we face many  bad things and then worse things. Yet... ¶ We're alive, so that means we also get good things and then better things, too. ¶ In tough times, I sometimes think I'd like to be reborn in another time, but the ¶ important thing is to not give up and to live your life to the fullest. ¶ ⟨0009⟩ When you die, life is over. There's no such thing as being reborn. ¶ ⟨000C⟩ Well, you may be right. ¶ ⟨0009⟩ We only get one chance. So all I can do is keep fighting. ¶ ⟨000C⟩ After all's said and done, you truly like who and what you are, right? ¶ We have completely different lives, but we have that in common. ¶ That and the same man, right? ¶ ⟨0009⟩ What?! ¶ ⟨0004⟩ What do you mean?!? ¶ ⟨000C⟩ You can't hide it from me. ¶ I guess I should ask, do you think you're hiding it? ¶ ⟨00090080@000B0009⟩ I-I'm hiding nothing. Nothing at all! ¶ ⟨000C⟩ What an interesting reaction. Youth is so cute. ¶ ⟨00090080@000B0009⟩ Wh-why are you smiling?! Ah... ¶ ⟨000C⟩ Don't be embarrassed. ¶ We're going to be around each other for a long time. We should talk. ¶ ⟨00090080@000B0009⟩ I've got to go! ¶ ⟨000C⟩ There's no need to run away. We may be rivals, but we're still friends. ¶ ⟨00090080@000B0009⟩ I'm not running away! I'm just...leaving!
#0d28 [21段] D ⟨00090010@011C000C0010@0124000C⟩ Are you Tethys, the dancer who captivates all audiences? ¶ ⟨0009⟩ Who are you? ¶ ⟨000C⟩ Oh, you don't know me? That's so disappointing. ¶ I am Rennac of Carcino. I beg your indulgence... ¶ ⟨0009⟩ It's a pleasure to meet you, Rennac. ¶ However, I'm a bit busy at the moment. Perhaps we could talk another time. ¶ ⟨000C⟩ Is that so? Very well then. Another day. ¶ ⟨0009⟩ Yes. ¶ ⟨000C⟩ And perhaps I could have you dance for me and me alone. ¶ ⟨0009⟩ Hm? ¶ I will of course dance if you ask, but... For you and you alone? ¶ Are you perhaps attempting to woo me? If that's the case, you should stop. I've... ¶ ⟨000C⟩ No, no, that's not what I was intending at all. ¶ Yet many women who say they're not interested end up in my arms all the same. ¶ ⟨0009⟩ Well, if that's the case, maybe I'll keep my eye on you. ¶ If you turn out to be such a catch, I may rethink my stance. ¶ ⟨000C⟩ It's a deal then. ¶ I ask that you observe my conduct closely. ¶ Good day. ¶ ⟨000C001100060009⟩ Oh, dear... I think he took me seriously. ¶ I hope he doesn't get his hopes up too high.
#0d29 [10段] D ⟨00090010@011C000C0010@0124000C⟩ Ah, the beauteous Tethys. It's a pleasure to see you again. ¶ Well? Have I made an impression on  you yet? ¶ ⟨0009⟩ Well... ¶ You seem to be...unobjectionable. ¶ Yet you've a long way to go, I think. ¶ ⟨000C⟩ That's a bit severe, isn't it? Is there something specific you desire? ¶ ⟨0009⟩ Oh, well...perhaps you could bring me something? ¶ ⟨000C⟩ Bring you something? A gift, is that it? ¶ Very well. What shall it be? ¶ ⟨0009⟩ Um...
#0d2a [25段] D ⟨00090010@011C000C0010@01240009⟩ Oh. ¶ ⟨000C⟩ Tethys. I've been looking for you. ¶ You haven't been avoiding me, have you? ¶ ⟨0009⟩ Oh, of course not. Hee hee... ¶ ⟨000C⟩ The object you spoke of the other day? I have it here. Please take a look. ¶ ⟨0009⟩ Um. Oh, yes. That. Of course. ¶ ⟨000C⟩ You forgot what you asked for, didn't you? ¶ ⟨0009⟩ That's, that's...not true. ¶ ⟨000C⟩ OK, then take a look. Here it is. ¶ ⟨0009⟩ Ooh... ¶ ⟨000C⟩ What do you think? ¶ ⟨0009⟩ It's nice. Very pretty. ¶ ⟨000C⟩ It's as big as a fist. ¶ Notice how the red, white, and blue colors play across the surface of the gems. ¶ ⟨0009⟩ It really exists. ¶ ⟨000C⟩ Did you say something? ¶ ⟨0009⟩ No, nothing. Pay me no mind. ¶ ⟨000C⟩ Well, I brought it to you as promised. ¶ So this proves that I'm worthy, does it not? ¶ ⟨0009⟩ Yes. ¶ I now realize that despite your appearance, you're a very hard worker. ¶ Does that make you a good catch? Hmm...I'm still not convinced. ¶ ⟨000C⟩ Really? How disappointing. ¶ Is there something else you desire? ¶ ⟨0009⟩ Let me see... There is this...
#0d2b [24段] D ⟨00090010@0126000C0010@01200009⟩ ...... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ ...... ¶ Um... ¶ ⟨000C⟩ May I help you? ¶ ⟨0009⟩ Saleh, wherever we go, you're always at my side. ¶ Don't you ever do anything YOU want to do? ¶ ⟨000C⟩ I came from Caer Pelyn. ¶ I have been entrusted with the honor of being your escort. ¶ Protecting you, Great Dragon, gives my life meaning. ¶ ⟨0009⟩ Great Dragon? Please, there's no need to call me that. ¶ My father is the great one. ¶ I've done nothing. I'm not great at all. ¶ ⟨000C⟩ It is true, Great Dragon, that your exalted father once saved mankind. ¶ On that day so long ago, he shielded us from evil. He is our true savior. ¶ However, mankind has forgotten that most sacred debt we owe him. ¶ I do, as we all must, what I can to atone for that crime of neglect. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Great Dragon, does my presence bother you? ¶ If it does, please do not hesitate to tell me. ¶ I would remove myself at once and not bother you again until needed. ¶ ⟨0009⟩ ... ¶ It's fine. Do whatever pleases you. ¶ ⟨000C⟩ ...Thank you.
#0d2d [41段] D ⟨00090010@0120000C0010@0126000C⟩ ...... ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Great Dragon... ¶ I know I'm being rude, but I've a favor to ask. ¶ ⟨000C⟩ What is it? ¶ ⟨0009⟩ Would you please come to our village? ¶ ⟨000C⟩ To Caer Pelyn? ¶ But... ¶ ⟨0009⟩ Dara and the other villagers would be overjoyed to see you. ¶ The village is quite spare, but we would do our best to entertain you. ¶ You could stay for as long as you wanted... ¶ ⟨000C⟩ ... ¶ Saleh, you made that request on my behalf, didn't you? ¶ ⟨0009⟩ No, not at all. ¶ I apologize. I have been disrespectful. ¶ ⟨000C⟩ No, I'm pleased. ¶ However... ¶ I doubt I should stay too long. ¶ ⟨0009⟩ Why is that? ¶ ⟨000C⟩ It's because I'm a dragon. ¶ My father explained it to me. ¶ We are both human and monster. ¶ And because we are both, we are also neither. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ We have the power of dragons; therefore, we cannot live together with humans... ¶ We have the hearts of humans; therefore, we do not belong with monsters. ¶ We are outcasts in this world, never a part of either community. ¶ And so we live our lives alone, never to be understood by anyone. ¶ ⟨0009⟩ But there are humans whose actions make them monsters in the eyes of others. ¶ I do not think of you as such when there are many worse monsters among my own kind. ¶ Regardless, I believe the villagers would be most pleased to have you visit. ¶ ⟨000C⟩ Saleh... ¶ Thank you. Your words have cheered me up a little. ¶ Please wait for my answer. When all of this is finished... ¶ When peace returns, I'll give you my answer then. ¶ ⟨0009⟩ I understand. ¶ ⟨000C⟩ And when I do return to Darkling Woods, I will not be sad. ¶ Because of the time I've spent with you, the memories you've given me, ¶ I shall not be lonely. I shall never feel like an outcast again. ¶ ⟨0009⟩ Lady Myrrh...
#0d2e [32段] D ⟨00090010@0120000C0010@01210009⟩ ...... ¶ ⟨000C⟩ Teacher! ¶ ⟨0009⟩ ...... ¶ Oh, Ewan! ¶ ⟨000C⟩ You were practicing Valega, weren't you? ¶ To know the harmony of heaven and earth, body and spirit...right? ¶ ⟨0009⟩ Yes, you are correct. ¶ ⟨000C⟩ Um...To contemplate oneself... And...what was the rest? ¶ ⟨0009⟩ To contemplate the world and to envision all creation. Thus, to be enlightened. ¶ ⟨000C⟩ Oh, that's right. ¶ Doesn't it get to be a bother finding a quiet place like this, though? ¶ ⟨0009⟩ Contemplation takes time, Ewan. It doesn't matter where, so long as you do it. ¶ ⟨000C⟩ Oh... ¶ Well, if Valega is an important part of Caer Pelyn's culture and history, ¶ I think I might give it a try. ¶ ⟨0009⟩ Really? And I wonder how many days you'll last at that. ¶ ⟨000C⟩ Heh. I guess you're right. Knowing the harmony of the heavens sounds tough. ¶ Do you have anything easier I could practice in the meantime? ¶ ⟨0009⟩ Hm. Let me think. Your skill level is still quite low, but... ¶ ⟨000C⟩ Thanks, Teacher. ¶ I remember when you first decided to teach me some magic. ¶ I was so excited that I went out and practiced over and over again. ¶ ⟨0009⟩ You must pace yourself. Using too much magic can drain both body and soul. ¶ ⟨000C⟩ Yeah. Boy, I know that. ¶ After that time, I was so tired that I couldn't stay awake. ¶ I was so tired that I slept for a full day. I woke up in bed... ¶ ⟨0009⟩ Technically, it was two days. ¶ ⟨000C⟩ Oh, so that was you who carried me home? ¶ ⟨0009⟩ Mm-hm. ¶ ⟨000C⟩ Now that I think about it, no one else would have bothered! Thank you. ¶ ⟨0009⟩ Ewan, don't push yourself too hard. Magic is no game. ¶ ⟨000C⟩ I know, and don't worry!
#0d2f [52段] D ⟨00090010@0120000C0010@0121000C⟩ Teacher. ¶ ⟨0009⟩ What is it, Ewan? ¶ ⟨000C⟩ Do you remember a few years ago when you went to visit Commander Gerik? ¶ That was when I met you and followed you back to Caer Pelyn. ¶ I never said thank you for taking me in, Teacher. I've never regretted it. ¶ ⟨0009⟩ I remember it clearly. I kept thinking, What have I gotten myself into? ¶ ⟨000C⟩ If that's the way you felt about it, why did you let me be your student? ¶ ⟨0009⟩ Your eyes. ¶ ⟨000C⟩ My eyes? ¶ ⟨0009⟩ You had a spark in your eyes. ¶ I knew that I saw an exceptional talent for magic in those eyes. ¶ ⟨000C⟩ Wow. That's really something. I would never have guessed. ¶ ⟨0009⟩ I'm sure, as your training progresses, that you will feel your power grow. ¶ ⟨000C⟩ I'll train even harder, then! ¶ Back when I first started, I... thought you were kinda scary. ¶ ⟨0009⟩ Me? ¶ ⟨000C⟩ Well, you don't really talk much. ¶ I always thought you were angry with me, and I didn't know why. ¶ ⟨0009⟩ All that because I was so silent all the time? ¶ ⟨000C⟩ Yep. But after a while, I figured out it was just the way you were. ¶ ⟨0009⟩ Ewan, you can never find truth in words, spoken or unspoken. ¶ Truth lives within the heart. ¶ ⟨000C⟩ But other people can't see what's inside your heart, can they? ¶ ⟨0009⟩ If you can trust one another, you can see. And you will understand. ¶ ⟨000C⟩ Oh! Is that how it works? I think I get it now. ¶ But talking is so important in building friendships, isn't it? ¶ We use words to communicate things like feelings and ideas. ¶ But all that stuff, it's just on the surface. Does that mean that ¶ if people use their hearts, they can communicate without using words? ¶ ⟨0009⟩ That's right. ¶ ⟨000C⟩ You really are great, Teacher. ¶ You teach me by making me teach myself, and I mean more than just magic... ¶ ...Remember how angry you were at me that one time? ¶ Back when I took out that magic tome? ¶ ⟨0009⟩ ...... ¶ I wasn't angry that you took the tome out with you. ¶ It's that you took it with you without asking and went for a stroll. ¶ And then you stopped to play in the river... ¶ ⟨000C⟩ That's right. Then I dropped it and SPLASH!! Right in it went... ¶ It wasn't in the water long, but those pages were totally illegible... ¶ ⟨0009⟩ That utter carelessness-- No, your lack of consideration. ¶ That's what made me angry. ¶ ⟨000C⟩ I'm s-sorry. ¶ But I never took any books with me when I went to the river after that. ¶ ⟨0009⟩ And there were other things, as well. ¶ ⟨000C⟩ Oh, you don't mean...that? Oh, yeah. Ha ha ha. ¶ ⟨0009⟩ Unbelievable... ¶ I've never had a student so troublesome as you. ¶ ⟨000C⟩ But I promise to be much more careful in the future! ¶ ⟨0009⟩ Is there even a shred of truth in those words? ¶ ⟨000C0080@000E000C⟩ Y-yikes! ¶ ⟨0009⟩ You rascal...
#0d30 [28段] D ⟨00090010@0120000C0010@01210009⟩ Ewan. ¶ ⟨000C⟩ Oh, Teacher. ¶ ⟨0009⟩ Ewan... If something happens to me, take all my scrolls and magical items, and... ¶ keep them for your own. ¶ ⟨000C⟩ What? Why would you say that? ¶ ⟨0009⟩ This conflict has grown bitter. I'm not sure I'll see it to its end. ¶ And...if something does happen, I want you to care for Dara. ¶ Watch over her and Caer Pelyn. ¶ ⟨000C0080@000D000B⟩ Oh, come on! There is no way anything is going to happen to you, Teacher! ¶ And besides, if you weren't around, I would have no clue what to do. ¶ ⟨0009⟩ Ewan... Don't underestimate yourself. One day, you will surpass me. ¶ ⟨000B⟩ Huh? Really? Do you mean that, Teacher? ¶ ⟨0009⟩ It all hinges on your own efforts. ¶ ⟨000B0080@000D000B⟩ I won't let you down! ¶ ⟨0009⟩ Only those who choose magic can handle it. And you are special even among them... ¶ Be confident. You have a rare gift that others can never duplicate. ¶ ⟨000B⟩ Teacher... ¶ If you really mean that, then there's no way I'm going to let you die. ¶ ⟨0009⟩ Ewan... ¶ ⟨000B⟩ I'll be at your side protecting you. ¶ If the two of us combine our power, we can get through anything that arises! ¶ ⟨0009⟩ Whew... Protect...me? ¶ I had no idea until this moment how dependable you've become. ¶ ⟨000B⟩ Right! That's because I'm the great sage Saleh's number-one student! ¶ ⟨0009⟩ Well spoken, Ewan. Come on, follow me. ¶ I'll use this war to teach you every last bit of the magic I know. ¶ My dear, sweet student. ¶ ⟨000B⟩ Sounds good, Teach!
#0d31 [34段] D ⟨00090010@0121000C0010@0123000C⟩ Hello, laddie. ¶ ⟨0009⟩ Oh, hi! ¶ ⟨0005⟩ Uh... ¶ ⟨000C⟩ Gwah ha ha! The name's Dozla. ¶ ⟨0009⟩ I'm Ewan. It's nice to meet you, Dozla, sir! ¶ ⟨000C⟩ Aren't you a little bundle of energy? I bet you're a regular troublemaker. ¶ So, what were you so lost in thought over? You having any problems? ¶ ⟨0009⟩ Nope, nothing. I don't have any problems. ¶ I was thinking of something interesting. You want to hear about it? ¶ ⟨000C⟩ Sure. Tell me everything. ¶ ⟨0009⟩ Well, I was thinking of how much fun it would be if I could do something... ¶ ⟨000C⟩ Uh-huh. ¶ ⟨0009⟩ Some battlegrounds are full of plants and stuff, but others are dreary and dead. ¶ ⟨000C⟩ Yeah. ¶ ⟨0009⟩ If a place like that were suddenly filled with beautiful colors, it'd be neat, right? ¶ Like if it could suddenly become a flower garden? ¶ ⟨000C⟩ Ho ho, a battleground becoming a lovely flower garden? ¶ Aye, that would be nice. It would help heal the hearts and minds of the soldiers. ¶ But how would you do it? Do you have some sort of magical powers or something? ¶ ⟨0009⟩ Yeah, I do, but I've decided that wouldn't be the best way. ¶ If I did that, people would be more impressed by the magic than by the flowers. ¶ I think it would be better to make it something that anyone could do and enjoy. ¶ ⟨000C⟩ Oh... ¶ It's all too difficult for me to follow, but it sure sounds like a nice dream. ¶ If you could pull it off, I'm sure people would really enjoy it. ¶ ⟨0009⟩ Ha ha... I haven't really thought much about how I would do it. ¶ I was just thinking how nice it would be, that's all. ¶ ⟨000C⟩ Gwah ha ha! That's fine. That's what young people are supposed to do. ¶ Many great things come from the daydreams of youth. ¶ ⟨0009⟩ Really? Do you think so? All right! I like you, mister. ¶ ⟨000C⟩ Gwah ha ha! Is that so? ¶ ⟨0009⟩ Yep. And I'm going to call you Uncle Dozla from now on! ¶ It's about time for me to get going. I'll talk to you later, Uncle Dozla! ¶ ⟨000C⟩ All right, laddie! Till next time!
#0d32 [38段] D ⟨00090010@0121000C0010@0123000C⟩ Ho, laddie. ¶ ⟨0009⟩ Uncle Dozla! ¶ ⟨000C⟩ So, you're in high spirits today? ¶ ⟨0009⟩ Yep! I'm always in high spirits. How about you, Uncle? ¶ ⟨000C⟩ Oh, I'm doing as well as can be expected. I'm a bit tired, actually. ¶ I'm a bit closer to the ground than everyone else, so my legs tire easily. Gwah ha! ¶ It would be nice if there were an easier way to move around, wouldn't it? ¶ ⟨0009⟩ Oh, that reminds me. I've been thinking of something. ¶ Do you want to hear about it? ¶ ⟨000C⟩ What's this? Have you come up with yet another fabulous idea? ¶ ⟨0009⟩ Yep! ¶ ⟨000C⟩ Well, what is it? ¶ ⟨0009⟩ Coaches! You're familiar with coaches, right? ¶ ⟨000C⟩ Uh-huh. ¶ ⟨0009⟩ And we've got a coach in our convoy because it can carry people and supplies. ¶ ⟨000C⟩ Yeah, they're useful enough. ¶ They're nice if you're traveling far with  wounded men, children, and whatnot. ¶ But without roads, they're almost useless, and forget about dense forests. ¶ Oh, and they can be quite vulnerable in a battle. Not very useful at all, really. ¶ ⟨0009⟩ Exactly! So I was thinking about coaches that could travel in the air... ¶ ⟨000C⟩ What's that? ¶ ⟨0002⟩ Are you talking about using pegasus knights? ¶ ⟨0009⟩ That's what I was thinking at first. But you know, that probably wouldn't work. ¶ I mean, a pegasus can get mighty picky about who it lets ride him, right? ¶ I haven't really thought about how to actually make a flying coach, but... ¶ But wouldn't it be amazing if one really existed? ¶ It would be fast, and all that stuff like bad roads and forests wouldn't matter! ¶ ⟨000C⟩ Ho ho ho ho! ¶ ⟨0009⟩ And even if people lived far apart, they could visit one another quickly! ¶ What do you think? ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! It's fantastic! And it would be useful, that's for sure! ¶ Sounds like fun, too. I'd sure love to ride about in a flying coach. ¶ Think about it--the land spread out below, glittering dawn skies...and the wind! ¶ Ah, it all sounds like a dream. ¶ ⟨0009⟩ I hope it becomes reality someday. ¶ ⟨000C⟩ Me, too. ¶ I like the way your mind works, laddie. Let's talk more later. ¶ ⟨0009⟩ Yep!
#0d33 [51段] D ⟨00090010@0121000C0010@01230009⟩ Ah, Uncle Dozla. ¶ Listen to this, will you? I've been thinking about something new. ¶ ⟨000C⟩ Ooh, I can hardly wait. ¶ ⟨0009⟩ Imagine people far away from each other talking. ¶ ⟨000C⟩ Far away? You mean, like, if you and I were maybe...100 paces apart? ¶ ⟨0009⟩ Nope. Farther than that. ¶ ⟨000C⟩ All right, 1,000 paces! ¶ ⟨0009⟩ Not even close. Farther still! ¶ ⟨000C⟩ 10,000 paces? You must be kidding. ¶ ⟨0009⟩ No, I'm not. And even farther than that! For example... ¶ What if one person were in Frelia, and the other person were in Rausten? ¶ ⟨000C⟩ What?! ¶ ⟨0009⟩ That's right! Anyone you could think of, you could talk to. ¶ I read about magical devices that could do the same thing, but... ¶ Wouldn't it be better if anyone could do it, and not just mages? ¶ ⟨000C⟩ Impressive! I think I see it... ¶ People could send and receive important messages instantly, is that it? ¶ ⟨0009⟩ No, even better than that! ¶ I'm not talking about just sending messages back and forth. ¶ I mean like if they could talk, just like you and I are now! ¶ We wouldn't need messengers at all! It would all happen instantly! ¶ ⟨000C⟩ I just can't wrap my head around this one, laddie. It's too much for me. ¶ ⟨0009⟩ Great, isn't it? ¶ You could contact your people in Rausten from anywhere, at any time! ¶ ⟨000C⟩ My, oh my... You've got quite an imagination, don't you? ¶ The things you come up with always surprise me, laddie. ¶ ⟨0009⟩ Ha ha ha. ¶ I used to get in trouble for always thinking up these outlandish things. ¶ ⟨000C⟩ Gwah ha ha! That's a shame, laddie. ¶ After all, I'm sure a lot of the things we have now seemed outlandish once. ¶ If nobody dreamed, nothing new would ever be created, would it? ¶ ⟨0009⟩ Uncle Dozla... ¶ You always have time to listen to my ideas, Uncle. It makes me really happy. ¶ ⟨000C⟩ It's always worth the time to listen to you youngsters and your ideas. ¶ It's sad, but I know people who are so busy that they've no time to spare. ¶ But me, I've got time. As you know, I'm one of Princess L'Arachel's men. ¶ I'm not the brightest fellow around, so she doesn't give me a lot to do. ¶ But that gives me lots of free time, and I'm always happy to spend it with you. ¶ ⟨0009⟩ Thank you. I think you're the best, Uncle Dozla! ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! What a nice thing to say. And I think you're the best, laddie. ¶ I think when you're fully grown, you're going to be a great and interesting man. ¶ ⟨0009⟩ Do you really think so? ¶ ⟨000C⟩ I do. It's that sparkle in your eyes that convinces me. ¶ ⟨00090080@000B0009⟩ Yahoo! Ha ha ha. ¶ ⟨000C⟩ I'm looking forward to the day when I see one of your ideas made reality. ¶ ⟨0009⟩ And that day will surely come. ¶ It's weird...but there are times when I can almost picture a world like that. ¶ ⟨000C⟩ Gwah ha ha! Now that would be something. ¶ I'll have to make sure I live long enough to see it. ¶ ⟨0009⟩ Yep! And you'll have to stay my friend, too! ¶ ⟨000C⟩ Well, of course!
#0d34 [35段] D ⟨00090010@0119000C0010@0121000C⟩ Hey! ¶ ⟨0006⟩ What's your name? ¶ ⟨0009⟩ Me? I'm Amelia. ¶ ⟨000C⟩ Ah. Amelia... My name's Ewan. Hi! ¶ ⟨0009⟩ Hi, Ewan. It's nice to meet you. ¶ So, are you fighting with us? ¶ ⟨000C⟩ Yep, I am. I'm a mage. ¶ ⟨0009⟩ Really? ¶ You look like you're only about my age. That's neat. ¶ ⟨000C⟩ Ha ha! Ah, I'm nothing special compared to my teacher. ¶ You want to see some magic? ¶ ⟨0009⟩ H-here? Now? But... isn't that dangerous? ¶ ⟨000C⟩ Oh, don't worry. Magic isn't just for combat. For example... ¶ Voila! It can do stuff like this! ¶ ⟨0009⟩ Wow... They're so pretty! ¶ All those little lights, spinning around together... ¶ Is this really magic? ¶ ⟨000C⟩ This? ¶ ⟨0004⟩ This is magic used to make girls happy. ¶ ⟨0009⟩ Hm? ¶ ⟨0005⟩ Ah! Oh, Ewan, stop teasing. ¶ ⟨000C⟩ Ha ha ha. ¶ ⟨0009⟩ Ha ha. ¶ ⟨000C⟩ You should show me how good you are with your lance sometime. ¶ ⟨0009⟩ Huh? Um, all right. But... I'm sure you'd be bored. ¶ ⟨000C⟩ That's not true. ¶ And even if it were, it's simply a matter of how you make it fun. ¶ ⟨0009⟩ How you...make it fun? ¶ ⟨000C⟩ Uh-huh. Like this war, for example. ¶ Well, Amelia, I'll see you later! ¶ ⟨000C00110009⟩ Hey! ¶ ...... ¶ ⟨0005⟩ Ewan sure moves at his own pace... ¶ ⟨0002⟩ How you make it fun? Hmm... ¶ That seems like a good rule to live by, when you think about it.
#0d35 [47段] D ⟨00090010@01190009⟩ Ah... ¶ ⟨001500090080@000F000D⟩ Whew. This looks like a good place to take a break. ¶ ⟨0006000E0010@0121000E0080@000B0009⟩ ...! ¶ ⟨0005⟩ ...... ¶ ⟨001500090080@000D0006000B⟩ Boo! ¶ ⟨000D0080@000F000D⟩ AHHHH! ¶ ⟨000D0011000B0011000700090010@0121000C0010@01190009⟩ Ha ha ha! Amelia, it's me. ¶ ⟨000C⟩ Ah! ¶ ⟨0004⟩ Ewan? ¶ Why did you do that? I thought you were one of the enemy! ¶ ⟨0009⟩ Ha ha ha. We talked about this, remember? How you make it fun? ¶ I just wanted to make our meeting here a little more fun. ¶ ⟨000C⟩ Well, it wasn't fun for me at all. ¶ ⟨0009⟩ Ha ha ha. ¶ Oh, yeah, Amelia? ¶ Do you remember you promised to show me your lance work? ¶ ⟨000C⟩ Um...yeah. I remember. ¶ Well, all right. Here. Watch closely. ¶ ⟨0009⟩ Oh, I will. ¶ ⟨000C0080@000D000B⟩ ...... ¶ ⟨000B0080@000D000B⟩ HA! ...YAH! ¶ ⟨0009⟩ That's good. ¶ ⟨000B0080@000F000D⟩ AH! ¶ ⟨000D0080@000F000D⟩ ...WAH! ¶ ⟨0009⟩ Neat. ¶ ⟨000D0080@000E000C⟩ ...... ¶ ⟨000C0080@000E000C⟩ ...YAAAH!! ¶ ⟨0009⟩ That was great! ¶ ⟨000C⟩ Thanks. ¶ ⟨0009⟩ You're good, Amelia. You're as good as any of the other knights. ¶ ⟨000C⟩ Do you mean that? Whew... ¶ To be honest, I have been practicing even harder lately. ¶ But it was all worth it to hear you say that. Thanks. ¶ ⟨0009⟩ Really? No, thank you. I like your outfit, too. ¶ ⟨000C⟩ Huh? ¶ Oh, I get it. ¶ ⟨0002⟩ You're teasing me again, aren't you, Ewan? ¶ What was it, again? Making things fun? ¶ ⟨0009⟩ Ha ha ha. No, that's not at all what I was doing. ¶ ⟨000C⟩ Hmm... I'm not sure I should believe you. ¶ ⟨0009⟩ Ha ha ha. ¶ Princess Eirika has a similar outfit. Is that a popular style? ¶ ⟨000C⟩ Um...I don't know. ¶ But it's easy to move in, so... ¶ ⟨0009⟩ I see. I think it's cute. Especially that stain right there. ¶ ⟨000C⟩ Oh... Ewan, you're such a twit! ¶ ⟨0009⟩ Ha ha ha.
