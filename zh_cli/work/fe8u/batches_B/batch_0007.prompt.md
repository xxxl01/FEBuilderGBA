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

#0c92 [18段] D ⟨00090010@0105000C0010@010E000C⟩ Sir Gilliam. ¶ ⟨0009⟩ Well, if it isn't Garcia... ¶ ⟨000C⟩ Your armor suits you. Must have taken a lot of training to fight in it, eh? ¶ And it probably takes a lot of strength to wear, too. ¶ ⟨0009⟩ I don't want to brag, but... ¶ None of Frelia's knights can match me for strength. ¶ ⟨000C⟩ Oh, is that so? You know, in my day, they said I was without equal. ¶ Hm... What do you say, Garcia? Let's arm-wrestle! ¶ ⟨0009⟩ You mean...right now? ¶ ⟨000C⟩ Oh, why not! It won't take more than a minute. ¶ ⟨0009⟩ ... Very well. I accept your challenge. ¶ ⟨000C⟩ Excellent! I'd expect no less from a true knight! Let's go. ¶ ⟨000C0080@000D0009⟩ All right... ¶ ⟨00090080@000C000B⟩ Hah! ¶ ⟨000A⟩ Ng! ¶ ⟨000B0011000A00110007000600090010@0105000C0010@010E0009⟩ ...You beat me. Well, I've got to hand it to you, Garcia. ¶ ⟨000C⟩ Ha ha! Don't feel bad. You almost had me for a minute there. ¶ I'm impressed!
#0c93 [28段] D ⟨00090010@0105000C0010@010E000C⟩ Sir Gilliam. ¶ ⟨0009⟩ Yes, Garcia? ¶ ⟨000C⟩ About that match the other day... ¶ ⟨0009⟩ What, you mean when we arm-wrestled? That was a GREAT match. ¶ ⟨000C⟩ Yes, well... I've been thinking. ¶ Now, if I remember it correctly, I was using my sword arm... ¶ But you're left-handed, aren't you? You were using your off hand. ¶ ⟨0009⟩ Huh? ¶ Oh, well... I didn't want to say anything, but... ¶ ⟨000C⟩ I knew it! ¶ All right! We have to have a rematch using our OTHER hands! ¶ ⟨0009⟩ Garcia, are you-- ¶ Fine, fine. I accept your challenge. ¶ ⟨000C⟩ Let's try this again! ¶ ⟨000C0080@000D0009⟩ Yes... ¶ ⟨00090080@000C000B⟩ Hah! ¶ ⟨000A⟩ Hmmmmm...! ¶ ⟨000B0011000A00110007000600090010@0105000C0010@010E000C⟩ Hm... See, this time, you beat me. ¶ ⟨0009⟩ True, but it WAS your off hand this time, and it was still close. ¶ Garcia, you really are amazing. ¶ ⟨000C⟩ Ha ha ha! ¶ You know, I feel good about this. I lost, but...I feel good. ¶ With a great knight like you at our side, we've nothing to fear. ¶ ⟨0009⟩ Don't be silly, Garcia. You're an amazing fighter. ¶ With you in our midst, our forces are invincible! ¶ ⟨000C⟩ Ha! ¶ Let us fight together, then, and watch our enemies fall like leaves! ¶ ⟨0009⟩ Gladly!
#0c94 [24段] D ⟨00090010@010E000C0010@0105000C⟩ Garcia... ¶ ⟨0009⟩ ! ¶ ⟨0005⟩ Oh, Gilliam... ¶ ⟨000C⟩ Sorry to bother you. You just seem to have something on your mind. ¶ ⟨0009⟩ I do. I was... I was just thinking about my son, Ross. ¶ ⟨000C⟩ Ah, Ross. He's a good lad. ¶ ⟨0009⟩ It's...a wonderful feeling to have a son, Gilliam. ¶ I was so happy to learn I had a boy who could follow in my footsteps. ¶ ⟨0002⟩ Do you have children? ¶ ⟨000C⟩ Oh, no... You know what the life of a soldier is like. ¶ ⟨0009⟩ Aye, I remember it well. But I still found a wife. Don't you have anyone? ¶ ⟨000C⟩ I-- Well, to be honest... ¶ There is someone I've had my eye on, but what do soldiers know of love? ¶ I don't know how to win a woman's heart. ¶ ⟨0009⟩ Ha ha ha ha ha! ¶ Oh, don't take it too hard. These are tough times for romance. ¶ As time passes, the world will change. No, WE will change it. ¶ Wait for your time. When the world changes, people change. Soldiers change. Just wait. ¶ ⟨000C⟩ ...You're right. ¶ When this war ends, I'll be ready to face a different type of battle. ¶ ⟨0009⟩ Yes. ¶ And when you do wed, you must be sure to invite me and my boy. ¶ It will be a great celebration. ¶ ⟨000C⟩ Yes, of course, my friend.
#0c95 [25段] D ⟨00090010@0105000C0010@012B000C⟩ Gilliam, long time, no see. ¶ ⟨0009⟩ Syrene. ¶ ...It's been a while. You look great. ¶ ⟨000C⟩ Likewise, Gilliam... ¶ ... ...Heh. ¶ ⟨0009⟩ What is it, Syrene? Is there something on my face? ¶ ⟨000C⟩ Oh, it's nothing. Don't worry about it. ¶ You're still one of the best-looking men in Frelia's army. ¶ ⟨0009⟩ You know I hate it when you tease me. ¶ What is that smile about? You're making me very nervous. ¶ ⟨000C⟩ You were with me on my first mission as one of Frelia's pegasus knight elite. ¶ Do you remember? ¶ ⟨0009⟩ Was I really? I hardly remember. ¶ I have a tough time picturing the famous Syrene as a green recruit. ¶ That really was a long time ago. ¶ ⟨000C⟩ Oh, really? What do you mean by that? ¶ ⟨0009⟩ Oh, nothing. Nothing. ¶ Just that you've always been one of Frelia's finest warriors. ¶ ⟨000C⟩ Gilliam... ¶ This mission matters more to me than that first mission did. ¶ ⟨0009⟩ I understand. Much more hangs in the balance if we fail. ¶ ⟨000C⟩ We won't fail. I won't allow it! ¶ ⟨0009⟩ Don't be a hero. ¶ ⟨000C⟩ Thanks, Gilliam. ¶ I'm grateful that you're here with me.
#0c96 [26段] D ⟨00090010@012B000C0010@01050009⟩ Gilliam, how are you doing? ¶ ⟨000C⟩ Everything's fine for now, but-- ¶ Syrene? ¶ ⟨0005⟩ You look pale. Are you feeling unwell? ¶ ⟨0009⟩ I'm fine, Gilliam. Don't worry about me. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ ... ¶ ⟨000C⟩ ...Syrene. ¶ People come to you when they need advice, right? ¶ ⟨0009⟩ They do, yes. Why do you ask? ¶ Don't tell me you need some advice from me. ¶ ⟨000C⟩ Yeah. Can we talk? ¶ ⟨0009⟩ Oh...well... Of course. ¶ ⟨000C⟩ People come to talk to me, too. Must be...the wisdom of age or something. ¶ But I don't know what to say. What do you do if you have no advice to give? ¶ ⟨0009⟩ That happens all the time. But I've learned something... ¶ People feel better as soon as they let it out. They just want you to listen. ¶ We're fighting a war. It's only natural that people get scared and need comfort. ¶ ⟨000C⟩ Do you...get scared? ¶ ⟨0009⟩ ...Gilliam. ¶ Is this all just an attempt to probe me for my problems? ¶ ⟨000C⟩ Oh, er, don't be-- ¶ ⟨0009⟩ Don't worry. ¶ If I ever have any problems, I'll be sure to come to you. ¶ ⟨000C⟩ ...I'm always here. ¶ ⟨0009⟩ Thanks, Gilliam.
#0c97 [28段] D ⟨00090010@012B000C0010@01050009⟩ Gilliam! I'll be right there! ¶ ⟨000C⟩ Syrene! Don't be a hero! ¶ ⟨0009⟩ ...Gilliam, you're always telling me to be careful... ¶ You know full well I watch over everyone. It's what I do. ¶ But you... You're the one who always watches over me. ¶ ⟨000C⟩ Syrene... ¶ ⟨0009⟩ You know why I stay close to you? Just to hear you say that. ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Gilliam... ¶ ⟨000C⟩ Is that...all you want to hear me say? ¶ ⟨0009⟩ What do you--? ¶ ⟨000C⟩ Syrene... ¶ ⟨0005⟩ When this war is over... ¶ ... ¶ ⟨0005⟩ ... ¶ ... ¶ ⟨0005⟩ Let's get married. ¶ ⟨0009⟩ ...Gilliam! ¶ ⟨000C⟩ Don't answer now. ¶ When this war is over... When we get back to Frelia... ¶ Wait until then, will you? Wait until then to tell me. ¶ ⟨0009⟩ Gilliam... ¶ You needn't wait that long. You already know my answer. ¶ ...But if that is what you want, Gilliam, then yes! ¶ ...I will wait until the war is over before I give my answer! ¶ Gilliam... Good luck. ¶ ⟨000C⟩ Syrene... ¶ ⟨0005⟩ Good luck to you.
#0c98 [11段] D ⟨00090010@0107000C0010@01050009⟩ Gilliam, did you hear something? ¶ ⟨000C⟩ No, Moulder. I didn't hear a thing. ¶ ⟨0009⟩ Was it just in my head? Hm. That can't be good. ¶ ⟨000C⟩ Moulder, you've been working yourself too hard. You should rest. ¶ ⟨0009⟩ No, I'm not tired in the slightest. I'm fine. ¶ I cannot believe you don't hear it! Is something wrong with your ears? ¶ ⟨000C⟩ Moulder, please. ¶ I know I've seen many battles, but I'm younger than you are. ¶ My hearing is fine. ¶ ⟨0009⟩ Then why can't you hear it? I'm starting to worry about that noise. ¶ ⟨000C⟩ Your ears are playing tricks on you.
#0c99 [23段] D ⟨00090010@0107000C0010@01050009⟩ There it was again! That sound I told you about. Gilliam, did you hear it? ¶ ⟨000C⟩ Oh, not again. No, Moulder. I don't hear anything. ¶ ⟨0009⟩ Is it really just me? Am I the only one who can hear it? ¶ ⟨000C⟩ Maybe you should describe the sound to me. ¶ Is it a dull noise? A chirp? If it's louder, I should be able to hear it. ¶ ⟨0009⟩ No, it's nothing like that. It's soft...a melody of some sort. ¶ ⟨000C⟩ A melody? Are you saying someone is playing music during a battle? ¶ What kind of music? What sort of instrument is it? ¶ ⟨0009⟩ I can't explain it. It's so...heavenly. ¶ ⟨000C⟩ Heavenly? ¶ ⟨0005⟩ You don't suppose it's some sort of...sign, do you? ¶ ⟨0009⟩ Gilliam, I would be happy if you didn't say such things. ¶ ⟨000C⟩ Oh, sorry. But, Moulder... ¶ You're the one dedicated to spiritual matters. I wouldn't be surprised if-- ¶ ⟨0009⟩ I said enough of that, Gilliam. I must be imagining things. That's all. ¶ ⟨000C⟩ A melody only you can hear. Sounds mysterious to me. ¶ ⟨0009⟩ I agree. Especially because I can't explain the cause. I must say, I'm worried. ¶ Gilliam... If something were to... happen, well... I'm counting on you. ¶ ⟨000C⟩ Moulder, we've been friends for a decade and a half. I'll protect you. ¶ Besides...it's my duty as a Knight of Frelia. ¶ ⟨0009⟩ I know I can count on you, Gilliam. I know that better than any man. ¶ You have my gratitude. ¶ ⟨000C⟩ Of course, Moulder.
#0c9a [29段] D ⟨00090010@0107000C0010@0105000C⟩ How are your ears today, Moulder? Can you still hear that melody? ¶ ⟨0009⟩ No, I haven't heard it for a while. I guess it was a hallucination after all. ¶ ⟨000C⟩ Regardless of the cause, I'm glad that you don't hear it anymore. ¶ ⟨0009⟩ I'm relieved, too, but...I also miss it somewhat. ¶ The melody was haunting me, and I finally remember what it was. ¶ ⟨000C⟩ And? What was the song? ¶ ⟨0009⟩ That was the music played  at King Hayden's coronation. ¶ ⟨000C⟩ Frelia's coronation hymn. ¶ ⟨0002⟩ Ah, I remember it well... ¶ It is a strong song, and Frelia's knightly choir performed it well. ¶ ⟨0009⟩ I was the one who carried the crown to the throne. ¶ I was so nervous that I might drop it! ¶ ⟨000C⟩ I remember that you were the one to bear that regal burden. ¶ I was a mere recruit, stuck in the back with the other whelps. ¶ You know, I remember now... Your hands shook like you were frozen! ¶ ⟨0009⟩ Yes, and then someone shouted, in a loud voice, Get ahold of yourself, man! ¶ The crown slipped, and I fumbled to catch it! I was so embarrassed. ¶ ⟨000C⟩ I'm so sorry. I was young. ¶ You know, I felt so bad that I have spent years making it up to you. ¶ I acted before I thought. I'm sorry for all the embarrassment I caused. ¶ ⟨0009⟩ That's right! I believe I met you the very next day. ¶ ⟨0002⟩ Aha! I've figured it out! ¶ ⟨000C⟩ Figured what out? ¶ ⟨0009⟩ That melody--I could only hear it when I was with you. That means... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ It was a sign. A sign from above that we must both return to the basics. ¶ ⟨000C⟩ Return to the basics? What does-- Ah. Of course. ¶ ⟨0009⟩ Yes. We must remember who we were and what drove us to join this cause. ¶ ⟨000C⟩ I believe you are right...
#0c9b [29段] D ⟨00090010@0105000C0010@010A000C⟩ Gilliam... ¶ ⟨0006⟩ Gilliam! Sir Gilliam! ¶ ⟨0009⟩ Be quiet, Neimi! Someone will hear you! ¶ ⟨000C⟩ Oh...I'm sorry. ¶ I just wanted to tell you there's a scratch on the left side of your armor. ¶ ⟨0009⟩ Oh, that's nothing. My armor's covered in scratches. ¶ This one, I got defending Border Mulan in a siege years back. ¶ And this one goes back to my very first fight as a knighted soldier. ¶ Each of these is a story. Each one is a mark of pride. ¶ ⟨000C⟩ Yes, but I'm worried about this one near the glide clip. ¶ I can repair it. Just...don't go anywhere! ¶ ⟨0009⟩ Neimi, don't go off by yourself! We're in the middle of battle! ¶ One false step, and our strategy could be ruined--you might create an opening! ¶ You put not only yourself but all of us in peril when you do that! ¶ ⟨000C⟩ @0080@001E ¶ ⟨000C⟩ Oh! I didn't mean to-- ¶ ⟨000C⟩ @0080@001D ¶ ⟨000C⟩ ...Sniff... ¶ ⟨0009⟩ Don't cry, Neimi. Save your energy for fighting. ¶ ⟨000C⟩ @0080@001C ¶ ⟨000C⟩ Y-yes, sir! I'm... I'm sorry. ¶ ⟨0009⟩ Listen. This is my armor. I take good care of it myself. ¶ Don't worry about other people's armor. Worry about yourself. ¶ Understood? ¶ ⟨000C⟩ ...Yes, you're right. ¶ I'm so sorry... Sorry for...for messing around. ¶ ⟨0009⟩ I...do appreciate your concern. ¶ If you see something, bring it to my attention, and I'll fix it. ¶ ⟨000C⟩ I will! Thank you, Sir Gilliam!
#0c9c [26段] D ⟨00090010@010A000C0010@0105000C⟩ Neimi. You seem to be adjusting to the rigors of combat well. ¶ You're a skilled archer after all. ¶ ⟨0009⟩ Oh...I'm so glad to hear you say that! I was so sad after we talked last. ¶ I didn't know what to do, but then, I decided to focus on my archery. ¶ ⟨000C⟩ That's the spirit, Neimi. So, have you been training by yourself? ¶ I never mastered archery. I'm sorry I can't help you train. ¶ ⟨0009⟩ No, no... Thank you, but I've been thinking about this a lot. ¶ First, I need to sharpen my vision so I can target more easily. ¶ ⟨000C⟩ Sharpen your vision? ¶ Good eyesight seems essential in a good archer, but... ¶ How can you improve your vision? I don't understand. ¶ ⟨0009⟩ My grandfather taught me to stare into the distance and concentrate. ¶ My grandfather taught me everything I know about the bow. ¶ My grandfather was-- He was a great archer. ¶ One time, a snake was attacking a bird  nest on a tree in a mountain far away. ¶ He aimed at the snake and shot it down. ¶ ⟨000C⟩ Incredible. He was able to pick out and hit a snake from that distance? ¶ Your grandfather must have been a great archer. ¶ ⟨0009⟩ Yes, he was. And that's why I've been staring into the distance. ¶ I've been training constantly on the field, and my vision has improved. ¶ See that tree in the distance? I can spot the bugs crawling on its leaves. ¶ ⟨000C⟩ I'll be impressed when you can hit each of those bugs from here. ¶ ⟨0009⟩ But...that would be cruel! ¶ ⟨000C⟩ There's no need to shoot bugs. You only need to shoot our enemies... ¶ ...using your keen eyes and the skills your grandfather gave you. ¶ ⟨0009⟩ Don't you worry! You can count on me!
#0c9d [29段] D ⟨00090010@0105000C0010@010A0009⟩ Neimi, I wanted to ask about your vision-training regimen. ¶ ⟨000C⟩ Ah, where I stare into the distance and concentrate? ¶ ⟨0009⟩ Yes. I've been trying it out myself, but... ¶ I've had some problems. ¶ ⟨000C⟩ Problems? What do you mean? ¶ ⟨0009⟩ Whenever I'm training, people start to avoid me. ¶ It's not just that. Even animals run away from me when I'm at it. ¶ ⟨000C⟩ And you're just... You're just staring into the distance? ¶ ⟨0009⟩ Yes. Standing perfectly still, staring into the distance. ¶ ⟨000C⟩ Maybe it's...because you look scary... ¶ I used to get that a lot. ¶ Cormag said I was frightening him. He thought I was angry at him. ¶ ⟨0009⟩ I look...scary? Hm... ¶ I have refined my stare to intimidate my foes in battle. You may have a point. ¶ No wonder people get scared when they see me glowering into the distance. ¶ You know, I might almost consider it a compliment of my knightly prowess! ¶ ⟨000C⟩ I have an idea... Perhaps if you smile, it might not be so scary. ¶ ⟨0009⟩ ...Like this? ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ It's still scary, isn't it? ¶ ⟨000C⟩ Uh... Maybe it's because you're crossing your arms. ¶ How about...holding some flowers instead? That might help. ¶ ⟨0009⟩ You want me to stare into the distance... smiling...and holding flowers? ¶ ⟨000C⟩ I think that would look good... ¶ ⟨0009⟩ You're just being nice, Neimi. ¶ Your keen vision is a gift, and your training may improve it... ¶ But I know I can never imitate it. It's yours and yours alone. ¶ I place much faith in your sharp eyes and your steady hand. ¶ ⟨000C⟩ Th-thank you, Gilliam! I won't let you down!
#0c9e [28段] D ⟨00090010@0107000C0010@01080009⟩ Vanessa, how are you holding up? ¶ ⟨000C⟩ Father Moulder. ¶ We are struggling, but I'll pull through somehow. ¶ Say, Father Moulder... ¶ ⟨0009⟩ You want to know about Prince Innes, don't you? He's doing well. ¶ I was worried for a moment, but he'll be fine. ¶ ⟨000C⟩ Oh! ¶ ⟨0005⟩ I, uh... Thank you. ... ¶ How did you know? ¶ ⟨0009⟩ Well... ¶ You see, as a priest, I've met people from all walks of life. ¶ Some of them--like you--well, I can read them like an open book. ¶ ⟨000C⟩ You...can read my mind? That's so...embarrassing. ¶ ⟨0009⟩ No, no. It's not like that. I just mean you are a pure, straightforward girl. ¶ That's a compliment worthy of a knight. ¶ ⟨000C⟩ Do you think so? Thank you, Father. ¶ ⟨0009⟩ Hm. Say, would you like to hear a story from the prince's youth? ¶ ⟨000C⟩ I'd like that, Father. Very much! ¶ ⟨0009⟩ Hm... ¶ ⟨0006⟩ Oh my! ¶ You know, I think we'd better take care of our enemies, first. ¶ ⟨000C⟩ Look out! ¶ ⟨0005⟩ Over there! ¶ Stay here, Father. I'll take care of this. ¶ ⟨0009⟩ Yes, I think that would be best. ¶ ⟨000C⟩ Tell me your story another time, though. I'd like to hear it. ¶ ⟨0009⟩ I'd be delighted. Another time, then. ¶ ⟨000C⟩ Yes, Father!
#0c9f [58段] D ⟨00090010@0107000C0010@01080009⟩ Well, do you have time for that story I promised? ¶ ⟨000C⟩ Certainly, Father. ¶ ⟨0009⟩ It was over ten years ago, when the prince was just a child. ¶ There was a ceremony at the castle, with a trick archer of sorts. ¶ ⟨000C⟩ A trick archer? ¶ ⟨0009⟩ Yes. He was a very famous and undeniably skilled archer from abroad. ¶ He was to shoot a tiny target that had been placed in the distance. ¶ However, in the middle of the show, someone stopped him from shooting. ¶ ⟨000C⟩ Oh, no... It wasn't-- ¶ ⟨0009⟩ Yes, it was young Prince Innes. ¶ He said, That's not far enough! Move the target back farther! ¶ Then, he insisted on trying himself. ¶ ⟨000C⟩ That's so like him! ¶ ⟨0009⟩ Isn't it? King Hayden tried to stop him, but... ¶ Well, you know how he is. He doesn't listen to anyone. ¶ And so, it became a contest between our prince and this foreign archer. ¶ ⟨000C⟩ So, what happened? ¶ ⟨0009⟩ First, they established the ground rules. ¶ Each person was to shoot at the target. If both arrows hit, they increased the range. ¶ They simply continued to move the target back until one person missed the mark. ¶ ⟨000C⟩ Sounds simple enough. ¶ ⟨0009⟩ Ah, but the two were evenly matched. Every shot was a perfect bull's-eye. ¶ The crowd cheered, and the target moved ever farther back... ¶ But then it came to the turning point. The foreign archer said, ¶ This is no test. Let's move the target back more. ¶ It seemed like bravado, but the archer actually had a clever tactic in mind. ¶ ⟨000C⟩ Clever? How so? ¶ ⟨0009⟩ They had been shooting for some time, and the archer's arms had grown weary. ¶ Precision archery is far more taxing than the battlefield, you see. ¶ So even though he was a skilled archer, he was at the limits of his endurance. ¶ He was still hitting the mark accurately, but his arm was quivering more and more. ¶ Everyone knew that the prince was on the verge of victory. ¶ ⟨000C⟩ I don't understand. They were shooting at the same target, shot for shot, right? ¶ Why would moving the target make any difference? ¶ ⟨0009⟩ Yes, they were still shooting at the same target. ¶ However, the archer suggested that they move the target much farther away... ¶ Much farther than any child Innes's age could hope to loose an arrow to. ¶ ⟨000C⟩ Oh, that IS clever! ¶ ⟨0009⟩ Even the archer, with his trained arms, was firing at his maximum range. ¶ In fact, he almost missed the target! ¶ Then, it was the prince's turn. ¶ ⟨000C⟩ And...? ¶ ⟨0009⟩ It was clearly too far away for the young prince to hit the target. ¶ But His Highness was undeterred. He drew his string and fired up into the sky. ¶ The arrow did not merely hit the target. No, it was a perfect bull's-eye! ¶ You see, the prince arced his shot to extend his range beyond its limits. ¶ To hit a target this way requires incredible skill, but the prince did it. ¶ And then he turned to the archer and said, Shall we move the target back farther? ¶ The archer looked so crestfallen. He admitted defeat, and it was settled. ¶ ⟨000C⟩ That's amazing... ¶ ⟨0009⟩ That it is. ¶ ⟨000C⟩ Thank you very much, Father Moulder! That's incredible! ¶ I'm even more-- ¶ ⟨0009⟩ More...what? ¶ ⟨000C⟩ Oh... No, nothing. ¶ ⟨0009⟩ I'm glad you liked the story. ¶ Keep up the good work, Vanessa. ¶ ⟨000C⟩ Yes, sir!
#0ca0 [32段] D ⟨00090010@0107000C0010@01080009⟩ I'm glad to see you well, Vanessa. You do your fellow pegasus knights proud. ¶ We are blessed to have you fighting at our side. ¶ ⟨000C⟩ You credit us warriors too much, Father. Without healers, we would all be lost. ¶ Nothing I say can tell you how much I value your presence here. ¶ ⟨0009⟩ We are all doing our part in this war. ¶ No need to thank me. ¶ ⟨000C⟩ I'm serious! ¶ Without your help, we would never survive these skirmishes! ¶ ⟨0009⟩ I'm gratified by that. Thank you. ¶ ⟨000C⟩ Father... Thank you again for the other day. ¶ ⟨0009⟩ Hmm? ¶ ⟨0005⟩ Oh, you mean that story? ¶ ⟨000C⟩ Yes. ¶ ⟨0009⟩ Ah... ¶ You know, you remind me of myself, twenty years back. ¶ ⟨000C⟩ Huh? ¶ ⟨0009⟩ Oh, never mind... ... ¶ Good luck to you, Vanessa. ¶ I don't know where this will lead, but I'm sure the prince knows your feelings. ¶ ⟨000C⟩ Father Moulder, I only aspire to be worthy of his greatness. ¶ I expect nothing in return. ¶ ⟨0009⟩ Are you sure? ¶ ⟨000C⟩ ... ¶ ⟨0009⟩ Well, do what you think is best for you. ¶ We all carry many burdens... To country, family, duty, honor... ¶ However, we are all ultimately free to embrace or reject those burdens. ¶ If you find yourself in need of spiritual guidance, speak to me. ¶ ⟨000C⟩ Father Moulder, you're so kind. ¶ Thank you. I'm so grateful to have you on the field with me. ¶ ⟨0009⟩ Vanessa, we fight for the greater good. ¶ We fight for our country, for our friends, and...for ourselves. ¶ ⟨000C⟩ You're right, Father. In so many things.
