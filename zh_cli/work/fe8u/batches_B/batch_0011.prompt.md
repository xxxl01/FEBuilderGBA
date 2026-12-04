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

#0cd3 [37段] D ⟨00090010@010C000C0010@01180009⟩ Kyle, I have some useful news! ¶ ⟨000C⟩ Finally. What is it? ¶ ⟨0009⟩ Heh heh heh... Well, it's a secret about you. ¶ ⟨000C⟩ A secret about me? What is it? ¶ ⟨0009⟩ You have a girlfriend! Her name is Meriella! ¶ You send letters to her all the time, don't you! ¶ ⟨000C⟩ Oh, that. I've been meaning to tell you about her. ¶ ⟨0009⟩ I'm so glad to hear that, Kyle. Let me  know if you need to talk to someone. ¶ Long-distance relationships can be hard. ¶ I can't believe it!  Stuffy old Kyle is in love! ¶ ⟨000C⟩ In love? Me? I think you're confused. ¶ Meriella is not my girlfriend. She is one of my teammates. ¶ ⟨0009⟩ Workplace romance, is it? Say no more. I understand. ¶ ⟨000C⟩ Just shut up and listen to me. ¶ Meriella is the alias we use for Renais knights on undercover missions. ¶ ⟨0009⟩ Alias? Like a secret code? ¶ ⟨000C⟩ Precisely. ¶ We send mail addressed to Meriella, which  only the Renais knights know. ¶ The contents are always the same: ¶ We let them know that Prince Ephraim and  Princess Eirika are safe. ¶ It's all written in secret code. That's the letter I was sending. ¶ ⟨0009⟩ Even though we're in the middle of a war, does it really have to be so complicated? ¶ ⟨000C⟩ Yes. Better to be safe than sorry. ¶ ⟨0009⟩ I see. ¶ Well, would you like me to deliver that letter? ¶ ⟨000C⟩ No. Every single soldier is important in this war. ¶ We need you here. ¶ ⟨0009⟩ Really? You value my service? Neat! ¶ ⟨000C⟩ Um... Yes. ¶ Although you do bring me some pointless  tidbits, you have also been a big help. ¶ ⟨0009⟩ Great! This is so encouraging! ¶ Until recently, I thought I'd never have any real connection with the knights. ¶ But it's different now. ¶ Now, I consider everyone involved in this  war, especially the knights like you, ¶ to be my friends. I will always fight for my friends! ¶ ⟨000C⟩ Thank you, Colm. ¶ Civilians and knights... Together, we'll restore peace in Renais.
#0cd4 [23段] D ⟨00090010@0119000C0010@010A000C⟩ Whoa... That's beautiful! Your armor, I mean. It's so shiny. ¶ ⟨0009⟩ Th-thanks. Ah... Er... ¶ ⟨000C⟩ I'm Neimi. ¶ ⟨0009⟩ Oh, my name is Amelia. Nice to meet you, miss. ¶ ⟨000C⟩ Miss? Oh, no. I'm just Neimi. It's nice to meet you, too. ¶ ⟨0009⟩ All right, Neimi it is. ¶ ⟨000C⟩ Anyway, your armor really is lovely. ¶ That color reminds me of the michew berries that grow in my hometown. ¶ ⟨0009⟩ Oh, I've had michew berries before! ¶ They're really shiny, and they're sweet and a little tart when you eat them. ¶ I just love them in pies... ¶ ⟨000C⟩ Oh, I know! I didn't think they grew anywhere else. They're so yummy! ¶ ⟨0009⟩ Tell you what: if we come across any in the field, let's stop and pick them. ¶ ⟨000C⟩ That sounds like a good idea. ¶ ⟨0009⟩ Maybe we can use some of the supplies to bake some michew pies for everyone. ¶ One bite, and they'll forget all about their exhaustion. ¶ ⟨000C⟩ I agree. I'll keep my eyes peeled, and if I see any, I'll pick some for you. ¶ ⟨00090080@000B0009⟩ Ha ha! That's great! Now we've got something to look forward to, hm? ¶ ⟨0002⟩ Oh, we'd better get back to the battle. ¶ ⟨000C⟩ Aw... All right, Amelia. But let's talk some more again. ¶ ⟨0009⟩ Oh, you bet! ¶ I'm really glad I met you, Neimi. ¶ ⟨000C⟩ Me too, Amelia.
#0cd5 [38段] D ⟨00090010@010A000C0010@01190009⟩ Amelia, can I ask you a question? Why did you become a soldier? ¶ ⟨000C⟩ Hm? Well... It's... I wanted...to become strong. ¶ ⟨0009⟩ Strong? What do you mean? ¶ ⟨000C⟩ All my life, I've felt helpless, like I needed someone to defend me. ¶ I didn't want to feel like that anymore. ¶ But what about you, Neimi? What are you fighting for? ¶ ⟨0009⟩ I'm not really sure how I wound up getting involved in this whole war. ¶ It just...sorta turned out that way, you know? ¶ ⟨000C⟩ It doesn't matter how you wound up here. Your skill with the bow is amazing, Neimi. ¶ I'm not sure how to put this, but... ¶ You seem more battle ready than most of the trained soldiers I've met. ¶ ⟨0009⟩ Hmm mm mm... Thanks. My grandpa taught me everything I know. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ We used to go hunting together when I was little... ¶ Oh! That reminds me! ¶ I used to have a pet fox, a little kit I found out hunting one day. ¶ ⟨000C⟩ Wow! A fox kit? ¶ I've never seen one before. Was it cute? ¶ ⟨0009⟩ He was adorable! So small, and he had such soft and fluffy fur. ¶ It was so cute watching him try to run his fastest on those short little legs. ¶ ⟨000C⟩ Tee hee. ¶ ⟨0009⟩ What about you? Did you ever have any pets? ¶ ⟨000C⟩ Me? Well, I don't-- Oh! ¶ I did! I used to have a little pet bird. ¶ ⟨0009⟩ Oh, what kind? ¶ ⟨000C⟩ Hm. Well, she had beautiful feathers, I remember that. ¶ They were all blue and yellow and orange. She used to sing to me. ¶ ⟨0009⟩ She was a songbird? That sounds nice. ¶ ⟨000C⟩ It was. Whenever I felt lonely, she would sing her song to cheer me up. ¶ I let her go when I left my village and joined Grado's army. ¶ ⟨0009⟩ That's so sad... ¶ I think I'd like to get another pet when this war is all over. ¶ ⟨000C⟩ Really? ¶ ⟨0009⟩ Definitely. You should get one, too. Once this war is over, I mean. ¶ When everything is at peace again, we should each get a pet. ¶ ⟨000C0080@000E000C⟩ That sounds great! And then we can have our pets visit one another. ¶ ⟨0009⟩ I'd like that. ¶ ⟨000C⟩ Me, too.
#0cd6 [41段] D ⟨00090010@0119000C0010@010A0009⟩ I just noticed something, Neimi. ¶ There are a lot of female soldiers traveling with us, aren't there? ¶ ⟨000C⟩ You know, you're right! ¶ ⟨0009⟩ It's nice to see. It wasn't like that in Grado's army. ¶ It makes me feel much more at ease. ¶ ⟨000C⟩ I was really nervous when I started up, but then I spoke more with the princess... ¶ ⟨0009⟩ I've started noticing that some of the women are getting...friendly with the men. ¶ I thought it was, you know, just the camaraderie of the field or whatever. ¶ But I'm starting to think that's not the case, if you know what I mean. ¶ I'm starting to think maybe it's something else entirely. ¶ ⟨000C⟩ Hee hee hee... So, um... Is there any boy you like? ¶ ⟨0009⟩ Hm? Why do you ask? Or...is it that you have someone YOU like? ¶ ⟨000C⟩ I do. ¶ He's someone who's always watched over me, stood by my side. ¶ He used to make me cry, but I...I love him. ¶ ⟨0009⟩ That's amazing! You know, I'm a little jealous of you... ¶ Have you told him how you feel? ¶ ⟨000C⟩ Uh-uh... ¶ ⟨0009⟩ Well, you have to tell him! I'm sure he likes you, too, Neimi. ¶ ⟨000C⟩ I will. Someday. ¶ ⟨0005⟩ Not today. But someday, I will. ¶ ⟨0009⟩ There you go. ¶ ⟨000C⟩ But you never answered my question! ¶ ⟨00090080@000B0009⟩ What, me? I...er... ¶ I honestly never really spoke to any of the men in Grado's army. ¶ ⟨000C⟩ But you're not in Grado's army anymore! What about now? ¶ ⟨0009⟩ Huh? Oh, er, well... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ I'm...not so sure... ¶ ⟨000C⟩ Ha! You do, don't you! ¶ ⟨0009⟩ Uh... Mm-hm... ¶ ⟨000C⟩ Don't worry. I'm sure he likes you, Amelia. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ Why do you say that? ¶ ⟨000C⟩ Well, you're so... You're so cute, and you're so nice. ¶ How could anyone NOT like you? ¶ ⟨0009⟩ Neimi... ¶ Thanks. That's really sweet of you. I'm happy to hear you say that! ¶ ⟨000C⟩ Be sure you tell him how you feel! ¶ ⟨0009⟩ You, too! I'm not the only one suffering here! ¶ ⟨000C⟩ Hee hee hee. All right. We're in this together!
#0cd7 [29段] D ⟨00090010@010A000C0010@011A0009⟩ Oh... Brother Artur... ¶ ⟨000C⟩ Yes? And you must be... ¶ ⟨0009⟩ I'm...Neimi. ¶ ⟨000C⟩ Ah, Neimi. I'm sorry that our introduction has been so delayed. ¶ And please, just call me Artur. Brother is too formal. ¶ ⟨0009⟩ Oh... ¶ All right, Artur it is. ¶ ⟨000C⟩ Very good. Ack! ¶ ⟨0009⟩ What is it? ¶ ⟨0005⟩ What's wrong? ¶ ⟨000C⟩ Oh, nothing. Sorry. ¶ But...that hand mirror hanging from your waist... ¶ ⟨0009⟩ Oh, this? It's a keepsake from my mother. ¶ I had it stolen from me once, so I've made this leather strap for it. ¶ I can tie it to my belt and take it with me everywhere now. ¶ ⟨000C⟩ It's... Excuse me, but may I look at it for a moment? ¶ ⟨0015000C0080@000D000B⟩ Hm... ¶ ⟨0007⟩ Yes, well, that is interesting. ¶ ⟨0002⟩ If my memory serves, this is quite a valuable mirror. ¶ It is a gift given only to clerics of the highest order. ¶ Few of these mirrors exist, and for you to have one means your mother... ¶ ⟨0009⟩ Yes, she was a cleric... When I was young, an illness... ¶ ⟨000B⟩ Say no more. I understand. ¶ But seeing you and the mirror she left you tells me something. ¶ Your mother was a good person, benevolent, faithful, and caring. ¶ And you are the product of her care, filled with the same light. ¶ ⟨0009⟩ Thank you... It makes me happy to hear that. ¶ ⟨000B⟩ I'm delighted to have met you. We shall have to speak again. ¶ ⟨0009⟩ I hope so, Artur! See you soon.
#0cd9 [56段] D ⟨00090010@010A000C0010@011A000C⟩ Neimi! ¶ ⟨0009⟩ Artur... ¶ ⟨000C⟩ Look, I found it! ¶ Here... ¶ ⟨0009⟩ Oh... ¶ ⟨000C⟩ I've been asking around since the last time we spoke. ¶ I found out that our convoy master had found a mirror lying on the ground. ¶ When I asked to see it, imagine my delight when I saw it was your mirror! ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ ...Sniff... I'm so... so happy! ¶ ⟨000C⟩ ... ¶ You know, when I was looking for your mirror, I was reminded... ¶ I had a similar experience when I was young. It's why I chose to be a monk. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ What happened? ¶ ⟨000C⟩ One day, when I was just a little boy, I had lost a toy, and I was crying. ¶ I lived near a monastery, and one of the monks saw me sitting there weeping. ¶ He spent his day trying to find out why I was so sad and to cheer me up. ¶ It was so trivial--that toy was nothing but a trinket, but to me, it had value. ¶ I later found out a friend of mine had taken it without asking, but... ¶ Anyway, I was very happy that someone had stopped to show so much concern. ¶ To everyone else, I was just a petty child weeping over a toy. ¶ To this monk, however, I was a sad and lost soul, crying out in need. ¶ He was so kind, and he spent so much of his day on a child's tears. ¶ I admired his attitude, even then. ¶ It was then that I realized that I could honor his deed by becoming a monk. ¶ ⟨0009⟩ And...that's why... ¶ ⟨000C⟩ Yes, that's why. ¶ Oh! Your mirror! ¶ ⟨0015000C0080@000D000B⟩ Here you go. ¶ ⟨0009⟩ Oh... ¶ ⟨001500090080@000C000A⟩ ... I'm...really happy... ¶ ⟨000B⟩ Ah. Just as I thought. ¶ ⟨000A⟩ What? ¶ ⟨000B⟩ Your smile is delightful. It's a vast improvement on those tears. ¶ The heavens themselves must have wanted to see that smile ¶ and conspired to help me find your mirror. ¶ ⟨000A⟩ Thank you, Artur... I'm so grateful. ¶ ⟨000B⟩ No, Neimi. ¶ I'm grateful to you. Talking to you makes me feel at peace. ¶ I feel like...some of the others make light of me from time to time. ¶ ⟨000A⟩ Oh, that's only... It's just because you're so honest and pure of heart. ¶ Someone I know...teases me a lot, too. All the time, he teases me. ¶ ⟨000B⟩ I see... I'm sorry to hear that. ¶ ⟨000A⟩ Well, it's not that he's all bad. He can be very kind, but... ¶ But you're kind, too, Artur. ¶ ⟨000B⟩ Thank you. ¶ You know, when you meet someone, that person reflects back at you ¶ like a mirror, revealing within them the emotions that you project. ¶ Angry people bring out the anger within others, just as sullen, hopeless people ¶ bring out nothing but the sorrow within all those to whom they speak. ¶ Do you know why so many people seem kind to you, Neimi? ¶ It is because you yourself are a kind person. You bring that out in others. ¶ ⟨000A⟩ Oh, Artur... That's so kind-- I mean... Er... Thank you. ¶ ⟨000B⟩ Please, Neimi, always hold that kindness close to your heart. ¶ ⟨000A⟩ I will...
#0cda [37段] D ⟨00090010@01100009⟩ Hm... I wonder if... ¶ ⟨0005⟩ Oh, I see... ¶ ⟨0006000C0010@011A000C⟩ What are you doing, Lute? ¶ ⟨0009⟩ Oh! ¶ I was just observing this chemida beetle. ¶ ⟨000C⟩ You haven't changed at all, have you, Lute? ¶ ⟨0009⟩ What do you mean? ¶ ⟨000C⟩ You spent most of your time sequestered in your room, studying your books. ¶ On the rare occasion you went outside, you were paralyzed with fascination. ¶ ⟨0009⟩ Of course! There are so many fascinating things to be learned from nature! ¶ There are a great many books out there, and I have read most of them, of course. ¶ But I've found that what is written can differ greatly from how things truly are. ¶ Take this chemida beetle, for example. ¶ I've been reading from The Glossary of Falibrian Entomology lately. ¶ According to the glossary, their wings fall off once they reach maturity. ¶ However, I have just found an adult beetle whose wings still work perfectly! ¶ Exceptions do exist to the rules my books outline. This is a rare specimen. ¶ I wonder, should we take it back with us? ¶ ⟨000C⟩ Sigh... ¶ I hope this isn't another of your pranks. ¶ ⟨0009⟩ My...pranks? ¶ ⟨000C⟩ Do you remember when I loaned you my copy of Lux Aeterna? ¶ You replaced my bookmark with the tail of a sedgel lizard. ¶ You scared ten years off my life, I swear it! ¶ ⟨0009⟩ Did I do that? ¶ ⟨000C⟩ And! Knowing full well that I have a...mild...fear of spiders, ¶ you caught a small army of them and unleashed them in my room! ¶ ⟨0009⟩ I thought that if I immersed you in the thing you feared, ¶ maybe you might be able to overcome your fear entirely! ¶ And I went to a lot of trouble trying to catch those spiders! ¶ ⟨000C⟩ ...Why would you do that? ¶ ⟨0009⟩ Well, I did get a bit of a kick out of the experience myself. ¶ Why? Did it bother you? ¶ ⟨000C⟩ YES! ¶ ⟨0005⟩ Oh, don't worry about it. ¶ At least you did it because you cared about me, right? ¶ I'll just accept it as the best gesture of kindness you can manage, Lute.
#0cdc [70段] D ⟨00090010@0110000C0010@011A000C⟩ Hello, Lute. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ What is it? You look like you have something on your mind. ¶ ⟨0009⟩ Oh. ¶ ⟨0005⟩ No. I was just thinking about monsters. ¶ ⟨000C⟩ Monsters? ¶ ⟨0009⟩ Yes. ¶ All these monsters are our enemies, I know, but...they're not all bad, are they? ¶ ⟨000C⟩ What are you talking about? ¶ ⟨0009⟩ They're kind of cute, don't you think? I mean, like those revenants, for example. ¶ ⟨000C⟩ It's fair to say I will never understand your tastes. ¶ Besides, I thought you enjoyed using them as, well, magic practice. ¶ ⟨0009⟩ Oh, I do. I do indeed. ¶ I use my magic to rip them to shreds...with love, of course. ¶ ⟨000C⟩ Your way of expressing love is somewhat frightening... ¶ ⟨0009⟩ Do you think so? Thank you. ¶ ⟨000C⟩ No... That wasn't a compliment. ¶ ... ¶ Should I, ah, expect you to attack me with magic, too? ¶ ⟨0009⟩ Hm? ¶ Why would I attack you with my magic? ¶ ⟨000C⟩ You don't get it? ¶ ⟨0009⟩ No. ¶ Your strange logic baffles even my brilliant, brilliant mind. ¶ That's why I'm curious. ¶ ⟨000C⟩ Really? You don't get it? ¶ ⟨0009⟩ No, I don't! ¶ ⟨000C⟩ You really don't? ¶ ⟨0009⟩ Stop that! ¶ ⟨000C⟩ I'm just giving you a hard time, Lute. ¶ All right. I'll just come straight out and say it. ¶ ⟨0009⟩ Finally! ¶ ⟨000C⟩ It's because I like you. ¶ ⟨00090080@000B0009⟩ What!? ¶ ⟨000C⟩ In fact, I love you, and I'm hoping perhaps that you love me. ¶ ⟨00090080@000B0009⟩ Oh! ¶ ⟨00090080@000B0009⟩ Oh!!! ¶ ⟨000C⟩ Now, do you understand? ¶ ⟨0009⟩ Er... ¶ ⟨0005⟩ Um... ¶ ⟨0005⟩ A-according to A Young Girl's Primer to Nazonian Magic, ¶ that most ancient tome long sought by, er, the terrible Demon King himself... ¶ it's not uncommon for a party to assign feelings of...er, love ¶ to the reanimated hordes they confront on the battlefield, ¶ and considering my incredible brain and the remarkable skills I-- ¶ ⟨000C⟩ Lute? ¶ ⟨0009⟩ Well, that is... What I mean is... ¶ ⟨000C⟩ What's wrong with you? I don't often see you lose your cool. ¶ ⟨0009⟩ Th-that's because... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ Well... ¶ My books don't tell me anything about how to deal with love! ¶ So... ¶ ⟨000C⟩ Heh... Heh heh heh... ¶ ⟨0006⟩ Ha ha ha ha!!! ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ I'm sorry. I'm a little out of my depth when it comes to love. ¶ ⟨000C⟩ No, you're not. Love needs no textbooks. ¶ Just be yourself, and listen to your feelings. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ Is...that all I need to do? ¶ ⟨000C⟩ I promise. ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ Er, excuse me... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ Well, er... ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ I'm glad...you're here. ¶ ⟨000C⟩ I am, too, Lute.
#0cdd [27段] D ⟨00090010@011C000F0010@011A0009⟩ Child, come here a moment. ¶ ⟨000F⟩ Child...? ¶ ⟨0005⟩ Are you talking to me? ¶ ⟨0009⟩ Yes, that's right. Come here for a moment. I won't bite. ¶ ⟨000F0080@000E000C⟩ How may I help you, my lady? ¶ ⟨0009⟩ Would you spin yourself around right there? ¶ ⟨000C⟩ ...What? Spin around? Like... Like this? ¶ ⟨00150004000C0080@000E00070009⟩ Hm... Not bad. Not bad at all. You have a graceful form. ¶ And you're quite beautiful. ¶ It'd be a waste to let you stay a simple clergyman. ¶ ⟨000C⟩ Beautiful? Me? Do you really think so? ¶ ⟨0009⟩ Yes, you have a lovely face. ¶ Say... Would you like to dance with me? I think you have the potential. ¶ I could use a partner. When this war ends, I think it should be you. ¶ ⟨000C⟩ I...don't know about that. Dancing probably isn't my thing. ¶ ⟨0009⟩ You never know until you try. ¶ Anyway, from what I can see, I think you've got what it takes. ¶ Trust me. There's no future in this church business. Be a dancer. ¶ ⟨000C⟩ I'm afraid I have to disagree. I feel this is my calling, you see. ¶ Er... If that's all you wanted, would you excuse me? ¶ ⟨0009⟩ Oh, oh. Yes, fine. Only... What's your name, child? ¶ ⟨000C⟩ I'm A-Artur. ¶ ⟨0009⟩ I'm Tethys. I'm a dancer. Don't forget. ¶ ⟨000C⟩ Hm? T-Tethys? ¶ ⟨0009⟩ That's right. I'll see you later, child. ¶ Think about what I told you about becoming a dancer, won't you? ¶ ⟨000C⟩ I really don't think it's for me...
#0cdf [51段] D ⟨00090010@011A000D0010@011C000D⟩ Well, look who's come to see me! I'm glad to see you showing some initiative. ¶ You must be practicing a lot, hm? Well, show me what you've got! ¶ ⟨0009⟩ Please! I have a name! I am not a child! My name is Artur! ¶ And...I really must protest about becoming a dancer. ¶ I have no interest in learning how to dance, do you understand? ¶ ⟨000D0080@000F000D⟩ I'm glad you're here, because I have something I wanted to tell you. ¶ ⟨0009⟩ Y-you do? ¶ ⟨000D⟩ I scrubbed my face with manon leaves, just like you said, but look... ¶ I got a rash, just like I thought I would. Look here, on my cheek. ¶ ⟨0009⟩ Uh... Maybe you scrubbed too hard? ¶ ⟨000D⟩ Well, here... Take a look. ¶ ⟨0009⟩ I'm not sure this is the right time. We're in the middle of a battle. ¶ ⟨000D⟩ We'll be fine. It'll only take a second. We'll be done in a flash. ¶ ⟨0009⟩ Fine, fine... But let's be quick. ¶ ⟨00090080@000D001C000D⟩ Come on, you're not looking right. Get closer. Closer... More. ¶ Look right around here... See? It's red, isn't it? ¶ ⟨000B⟩ ...A little, but...it's not that bad. ¶ ⟨0015000D0080@000E000B⟩ Whoa!! ¶ ⟨0015000B0080@000D000B0080@000C000A⟩ I-if you turn your head so suddenly like that...your face is... ¶ It's so close to my... ¶ ⟨000C⟩ Hm mm mm. You're blushing. Are you all right, child? ¶ ⟨000A⟩ I-I'm fine, but... Every time you're around, my heart... ¶ ⟨000C⟩ Starts thumping? ¶ ⟨000A⟩ Y-yes... ¶ ⟨000C⟩ To tell you the truth, you look just like my first love. ¶ ⟨000A⟩ Is... Is that so? ¶ ⟨000C⟩ But he moved, and I never saw him again. Oh, it brings back such memories... ¶ He and I couldn't have been much older than, say, ten. ¶ ⟨000A⟩ ...Are you telling me I look like a ten-year-old child? ¶ ⟨000C⟩ Yep. Those sparkling eyes are totally him. ¶ ⟨000A⟩ ... ¶ ⟨0005⟩ I see... ¶ I know someone who looks like you, too. ¶ ⟨000C⟩ Oh, really? Who would that be? ¶ ⟨000A⟩ ...My mother. ¶ She called me child when I was little, just like you do now. ¶ I used to like that then, but now that I'm older... ¶ ⟨000C⟩ ...Oh... ¶ ⟨0005⟩ A bit of a mama's boy, are you, Artur? ¶ ⟨000A⟩ Excuse me? ¶ ⟨0005⟩ Mama's boy? ¶ ⟨000C⟩ Tee-hee... ¶ Very well. I shall mother you. Call me mom, child. ¶ ⟨000A⟩ ... Er... I... I'm not sure about this. ¶ Besides, I used to call her mother, not mom, so... ¶ ⟨000C⟩ I'm only kidding. I just love teasing you. ¶ However, I am serious about you becoming a dancer. ¶ Your good looks and graceful movement tell me you have the talent... ¶ You would make a fine partner. Just think about it, will you? ¶ ⟨000A⟩ Oh, I forgot--that's what I wanted to talk to you about. I don't want to-- ¶ ⟨0015000C0011000A⟩ ...Er, excuse me. Tethys, would you wait up for me!?
#0ce0 [25段] D ⟨00090010@0113000C0010@011A000C0080@000D000B⟩ So this is a wyvern... ¶ ⟨0009⟩ Hey, what's going on here? Don't get too close now. ¶ It may look calm now, but it's got a dangerous side. Like me. ¶ ⟨000B0080@000D000B0080@000E000C⟩ S-sorry! Oh, the name is Artur. ¶ ⟨0009⟩ I'm Cormag. Nice to meet you. ¶ ⟨000C⟩ You, too, Sir Cormag. It's a pleasure. ¶ ⟨0009⟩ So... Interested in wyverns, are you? ¶ ⟨000C⟩ It's not so much interest as it is, well, fascination, if you will. ¶ The way how they fly in the sky at will... and their powerful limbs. ¶ I've seen them from a distance before, but I've never seen one up close... ¶ Do you think it would mind if I were to touch it? ¶ ⟨0009⟩ Nah, go right ahead. ¶ But wyverns can be proud. They won't warm up to anyone they think unworthy. ¶ Took me three years before this one would let me ride on his back. ¶ Oh, he hated me at first. Always snarling and snatching at me... ¶ I don't know how many times he threw me when I tried to ride him. ¶ ⟨000C⟩ R-really? Maybe I should keep my distance then. ¶ ⟨0009⟩ No, he seems to like you. ¶ ⟨000C⟩ How do you know? ¶ ⟨0009⟩ He hasn't tried to eat your face yet, for one thing. ¶ Maybe he can sense your, what'd you call it, fascination? ¶ Yeah, maybe it won't take too long for you two to be friends. ¶ ⟨000C⟩ Hm. Well then, it's very nice to meet you, Sir Cormag's Wyvern? ¶ ⟨0009⟩ His name's Genarog. Next time you're around, come say hi. ¶ ⟨000C⟩ Thanks. I will!
#0ce1 [25段] D ⟨00090010@011A000C0010@01130009⟩ Sir Cormag! ¶ ⟨000C⟩ If it isn't Artur. What's the rush? ¶ ⟨0009⟩ I've been thinking about how to become friends with Genarog. ¶ I was thinking perhaps he might like it if I gave him something. ¶ ⟨000C⟩ You want to give Genarog a gift? ¶ ⟨0009⟩ Yes. It's an amulet made of a star stone. ¶ According to legend, those who carry star stones are blessed from above. ¶ It's customary to wear them as amulets in Renais, and I thought... ¶ ⟨000C⟩ I see... But that's your amulet, isn't it? ¶ ⟨0009⟩ No need to worry for me, Sir Cormag. I pray every morning and every night. ¶ ⟨000C⟩ Well, if that's the case, then we'll take it. Look at that, Genarog! ¶ All right, Artur, I want you to place it in his saddlebag. ¶ ⟨0009⟩ I'm a little scared, but I'll give it a try! ¶ ⟨00090080@000C000A⟩ All right... The saddlebag... This one right here? ¶ ⟨0007⟩ There you go... ... ¶ Sir Cormag, look! Genarog licked my hand! ¶ ⟨000C⟩ Whoa, not bad... Not bad at all, Artur. ¶ I've never once seen him lick anyone's hand but mine. ¶ ⟨000A⟩ Really? ¶ ⟨000C⟩ Yeah, and it took him two years before he'd even do that! ¶ You and he seem to be getting along famously, as they say. ¶ ⟨000A⟩ That makes me happy, Sir Cormag. I'm glad he likes the amulet. ¶ ⟨000C⟩ I think he likes you more than he likes that amulet, honestly. ¶ ⟨000A⟩ Really, Sir Cormag? May I talk to him again? ¶ ⟨000C⟩ Sure, anytime. We're looking forward to it. Both of us.
#0ce2 [47段] D ⟨00090010@011A000C0010@0113000C⟩ I should apologize to you, Artur. ¶ ⟨0009⟩ What's wrong, Sir Cormag? Did something happen? ¶ ⟨000C⟩ The star-stone amulet that you so generously gave Genarog... ¶ It got shattered when an archer attacked us. ¶ It's not all bad, though. That stone stopped the arrow cold. ¶ Saved both me AND Genarog, it did. ¶ Had that amulet been not there, we wouldn't be here right now. ¶ ⟨0009⟩ That's unfortunate, but I'm glad the amulet worked! ¶ I'll have to make a prayer of thanks for the stone's protection. ¶ ⟨000C⟩ Well, we owe you, Artur. ¶ And it's not exactly a perfect trade, but... Here. ¶ ⟨0009⟩ What's this? ¶ ⟨001500090080@000C0006000A⟩ This... This looks like a wyvern stone! ¶ ⟨000C⟩ A wyvern stone? Are they rare? ¶ ⟨000A⟩ Yes, very! Where on earth did you... ¶ ⟨000C⟩ Genarog had it. ¶ I didn't have any idea what it was. ¶ I figured maybe you'd know something about it. ¶ And it looks like I was right, wasn't I? You know what it's worth? ¶ Well, like I said, it's yours. Keep it. ¶ ⟨000A⟩ A-are you sure!? ¶ ⟨000C⟩ Sure. You don't mind, now, do you, Genarog? ¶ ⟨000A⟩ Th-thank you... I mean it... ¶ Sir Cormag, Genarog... ¶ Wyvern stones are like dragonstones, only far more rare. Mages covet them. ¶ Having one focuses your powers, refines your magical control. ¶ But nobody knows where they come from or how to craft them. ¶ There are no more than a handful of wyvern stones in the world today. ¶ I never thought I'd even see one, much less hold one in my hands. ¶ ⟨000C⟩ So it's a big deal, eh? ¶ ⟨000A⟩ It most certainly is, Sir Cormag. Genarog... I can't thank you enough. ¶ You've made one of my dreams come true. ¶ ⟨000C⟩ I'm glad we were able to help you, Artur. ¶ ⟨000A⟩ I'll cherish this wyvern stone always. ¶ ⟨00150006000A⟩ ...By the way, Sir Cormag, ¶ do you have a dream? ¶ ⟨000C⟩ ...My dream. Hmph... ¶ ⟨0005⟩ My only dream right now is to undo the damage Grado has done. ¶ I want Grado to be a peaceful nation again, ruled by a gentle man. ¶ ⟨000A⟩ I'm sure you'll see your own dream realized, Sir Cormag. ¶ After all, we're all fighting to make that dream come true. ¶ You and Genarog have made my own dream a reality. ¶ And you know that I'll do what I can to make yours real, too. ¶ ⟨000C⟩ Genarog was right. You are a good lad, Artur. ¶ Tell you what. If we do restore peace, you must visit my homeland. ¶ And when you do, I think Genarog would like to take you flying. ¶ ⟨000A⟩ I'd love to, Sir Cormag. I look forward to visiting Grado in better times.
#0ce3 [35段] D ⟨00090010@012A000C0010@011A0009⟩ Hey, you there. ¶ ⟨000C⟩ Yes? ¶ ⟨0009⟩ You a monk or something? ¶ ⟨000C⟩ Yes. I came from Renais. My name is Artur. ¶ ⟨0009⟩ I'm Joshua. ¶ So, uh... You want to make me a bet? ¶ ⟨000C⟩ A bet? ¶ ⟨0009⟩ Sure! Call it in the air: heads or tails? ¶ ⟨000C⟩ ...? ¶ ⟨0009⟩ What's the matter? All you have to do is say heads or tails. So what's your call? ¶ ⟨000C⟩ I have no idea what this is about, but I'll say heads for now. ¶ ⟨0009⟩ Right, so I get tails. Here, we'll flip now. ¶ Annnnnnd... ¶ ⟨00090080@000B0009⟩ Right! Tails. I win. ¶ ⟨000C⟩ You win. Um... What do you win? ¶ ⟨0009⟩ Well, now, you have to do whatever I tell you. ¶ ⟨000C0080@000E000C⟩ What? Why do you say that? ¶ ⟨0009⟩ You lost, right? ¶ Since you lost, you've got to do what I tell you. ¶ So when this battle's over, I want you to train with me. ¶ ⟨000C⟩ Train? What are you talking about? ¶ Look, I only said heads because you pressed me to! ¶ I don't remember you saying anything about what we were betting on. ¶ ⟨0009⟩ You shouldn't worry so much about the tiny details! ¶ You'll waste your life, worrying so much! Now, about that training. ¶ ⟨0002⟩ I always have a tough time fighting against people who use magic. ¶ I think it's got something to do with getting the timing right... ¶ I don't really need to polish my technique too much. ¶ However, I've noticed that these battles just keep getting harder. ¶ So, I figured I should train with someone who can use a little magic! ¶ ⟨000C⟩ I commend your attitude, but I really can't help you... ¶ My evenings are pretty full as it is, so... ¶ ⟨0009⟩ Hey, now! A deal's a deal. I'll be waiting, so don't be late! ¶ ⟨000C⟩ Fine... ¶ ⟨0005⟩ But just for a little while!
#0ce4 [39段] D ⟨00090010@011A000C0010@012A000C⟩ Hey, Artur. ¶ I wanted to thank you for training. I learned a lot from it. ¶ I hope you're not too exhausted for today's training session. ¶ ⟨0009⟩ Well, actually... Could we not do this today? ¶ ⟨000C⟩ Hey, now. Show a little enthusiasm, why don't you? ¶ An attitude like that ain't gonna win you any battles! ¶ ⟨0009⟩ You may be right, but I just can't keep up with you. ¶ If you keep exhausting me in training, I'll be no good ¶ when the real fighting begins. ¶ I'm trying not to let it show, but I'm really worn out today. ¶ ⟨000C⟩ Then let's make a bet. If I win, you do what I tell you. ¶ ⟨0009⟩ Joshua, I'm quite drained, and we still have much fighting to do. ¶ You should just rest tonight. ¶ ⟨000C⟩ Don't worry about me, Artur. So, heads or tails? ¶ ⟨0009⟩ Fine... Heads. ¶ ⟨000C⟩ Great! You're heads, and I'm tails. Here we go! ¶ ⟨000C0080@000E000C⟩ Incredible! ¶ ⟨0005⟩ Tails! I win again! ¶ ⟨0009⟩ ... ¶ ⟨0005⟩ Could I see that coin? ¶ ⟨000C⟩ What for? Are you suggesting that I would actually cheat? ¶ ⟨0009⟩ ...No. Sorry. ¶ ⟨000C⟩ So it's a deal. I'll be waiting for you tonight. Don't forget! ¶ ⟨0009⟩ Fine... ¶ ⟨000C00110009⟩ ...... ¶ ⟨000C0010@012A000C⟩ ...You're hopeless. Don't look so tired. ¶ It gets me all worried, and I can't go back to the front being all worried. ¶ Listen, just take a day off. Get some rest, all right? ¶ ⟨0009⟩ But I lost the bet. ¶ ⟨000C⟩ The deal was, if I win, you do what I tell you. ¶ And what I'm telling you to do is take it easy. ¶ ⟨0009⟩ Joshua... I appreciate it. ¶ I've never done much fighting. I think I'm just worn out. ¶ It's exhausting, having to keep your guard up all the time. ¶ But your kindness has rejuvenated my frazzled nerves a little. ¶ ⟨000C⟩ Well, we're still fighting, so don't let your guard down. ¶ Stick close to me today, and I'll watch over you. ¶ But don't skip tomorrow's training! ¶ ⟨0009⟩ I'll be there.
