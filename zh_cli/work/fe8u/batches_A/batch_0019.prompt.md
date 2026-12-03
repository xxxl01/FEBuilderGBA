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

#0a84 [12段] D ⟨00090010@016B000C0010@01240009⟩ To arms, mercenaries. We're under attack! ¶ You there! Ready your weapons! ¶ ⟨000C⟩ What?!? No, no, no. That was never part of the deal. ¶ The only fight I'm here for is with the locks of the treasure chamber. ¶ ⟨0009⟩ Hah... Don't get so excited. ¶ I doubt you mercenaries will see any action at all once we soldiers've finished. ¶ ⟨00090011000C⟩ Yeah, great. You go do that. ¶ Whew... With all these soldiers around, I shouldn't have to lift a finger. ¶ I'll just sit here and wait for them to win the day. Then, I collect my pay! ¶ No more being ordered around by that selfish princess and her moronic bodyguard. ¶ This is the life. Lady Luck loves me. ¶ ⟨0002⟩ But something doesn't feel right...
#0a85 [10段] D ⟨00090010@013C000D0010@0146000B0010@0143000B⟩ Hey, Carlyle! ¶ Impressive work you've done here. My compliments. ¶ ⟨0009⟩ ...I gave you everything I promised. I opened the hall to your forces. ¶ ⟨000B⟩ Yes. The palace is mine. ¶ My palace... ¶ Oh, how I do like the sound of that. ¶ ⟨0009⟩ Do whatever you want with the royal treasury. ¶ The only treasure I wish to leave here with is the queen of my heart. ¶ ⟨000B⟩ Oh, yeah, about your queen... ¶ There's been a change of plans.
#0a86 [19段] D ⟨000B0010@015600090010@013C000C0010@0143001C000B⟩ Ah! ¶ ⟨000C⟩ Don't move, Carlyle. ¶ You twitch, and the queen dies. ¶ ⟨0009⟩ Blackheart! What is the meaning of this? ¶ ⟨000C⟩ Calm down. You'll get her back as soon as I'm done with her. ¶ Jehanna's Sacred Stone is around here somewhere. ¶ I've got to find it and destroy it. ¶ I need this woman to guide me to its hiding place. ¶ ⟨0009⟩ Do not lay a hand on my queen! ¶ ⟨000C⟩ Don't get so incensed. I'm not going to harm her. ¶ I'm not like that freak Valter. I'm kind to women. ¶ But if you make a wrong move, you'll lose your prize. Understood? ¶ ⟨0009⟩ Yes... ¶ ⟨000C⟩ There are some annoying pests outside who think to win back the hall. ¶ I want you to take care of them. Lose, and the queen will never be yours. ¶ ⟨0009⟩ ...... ¶ If my queen comes to any harm in your care... ¶ ⟨000C⟩ Yes, of course. I know all about the might of your sword arm. ¶ As long as the Sacred Stone is destroyed, you'll get all you ask for.
#0a87 [8段] D ⟨00090010@0143000C0010@0146000C⟩ ...... ¶ ⟨0009⟩ Greetings, Prince. Let's get going. ¶ ⟨000C⟩ Caellach... You will put an end to this. ¶ Destroying the Sacred Stones is... ¶ ⟨0002⟩ Ugh...ack... ¶ ⟨0009⟩ What's this? Are you still ill? You know, you're not very princely. ¶ C'mon. Follow me. ¶ ⟨000C⟩ Caellach...
#0a88 [5段] D ⟨00090010@013C0009⟩ You... Could it be? ¶ ⟨00090011000C0010@012A000C⟩ Carlyle. How did this happen? ¶ You taught me how to wield a blade. You of all people... ¶ ⟨000C001100090010@013C0009⟩ You've returned. But now... ¶ It's too late. It's far too late...
#0a89 [1段] D ⟨00090010@013C0009⟩ I...I just wanted the two of us...
#0a8a [2段] D ⟨00090010@013C0009⟩ Queen Ismaire... ¶ ⟨0005⟩ I'm--
#0a8b [24段] D ⟨00090010@0156000C0010@0143000C⟩ This is as good a place as any. ¶ All right, Your Majesty. Hand over the Sacred Stone. ¶ ⟨00090080@000A0008⟩ ...I know nothing of the Sacred Stone's keeping place. ¶ ⟨000C⟩ Don't waste my time. My partner here sees everything. ¶ When the rebellion began, you went straight to the palace altar. ¶ You had hoped to prevent us from smashing the Sacred Stone. ¶ But you have the Stone of Jehanna with you right now, don't you? ¶ ⟨0008⟩ ...... ¶ ⟨000C0080@000D000B⟩ Hand it over. Cooperate, and I'll let you live. ¶ ⟨0008⟩ ...I cannot. ¶ ⟨000B⟩ Oh, give it up, will you? I've no time for games. ¶ If you resist, I'll just kill you and take it anyway. ¶ ⟨000D0010@0146000D⟩ H-hold! ¶ You mustn't harm her, Caellach... ¶ ⟨000B⟩ Shut up, Prince. My orders come from higher than you. ¶ You're not going to start disobeying his word, are you? ¶ ⟨000D⟩ ...... ¶ ⟨000B⟩ Last chance. ¶ Give me your Sacred Stone. ¶ ⟨0008⟩ ...I cannot. ¶ ⟨000B⟩ Ha ha! A queen to the end. ¶ I like you. You've got guts. ¶ ⟨0002⟩ Good-bye. ¶ ⟨000D⟩ Ah!
#0a8c [2段] D ⟨000C0010@0143000C⟩ And here's the Sacred Stone. ¶ That makes two for me. I'm on a roll now.
#0a8d [14段] D ⟨000E0010@0156000D0010@0146000B0010@0143000B⟩ And another Sacred Stone has been destroyed. ¶ Grado, Frelia, and now Jehanna... ¶ Only two stones remain. ¶ ⟨000E⟩ Uuh...ahh... ¶ ⟨000D0080@000C000A⟩ Ah... What should I do? ¶ C-Caellach... You must help her. ¶ ⟨000B⟩ Leave her. ¶ Let her last breath be a harsh and ragged rasp. She's not long for this world. ¶ Why, if you really wanted to help her, you'd deliver the final blow yourself! ¶ ⟨0015000A0011000A0010@0146000A⟩ N-no. I couldn't. ¶ ⟨000B⟩ ...What a joke. ¶ I have a little work to wrap up in the hall before we leave. ¶ You should hit the road pretty soon, too, Prince. ¶ ⟨000B0011000A⟩ ......
#0a8e [4段] D ⟨00090010@0102000D0010@010F000B0010@01220009⟩ I wonder where Queen Ismaire is. ¶ ⟨000D⟩ I heard she was in the throne room, but there's no sign of her. ¶ And there's no Sacred Stone, either. ¶ ⟨000B⟩ We must search quickly.
#0a8f [28段] D ⟨00080010@0102000B0010@0146000B⟩ Ah... ¶ ⟨0008⟩ Lyon! ¶ ⟨000B⟩ Eirika... ¶ ⟨000B0080@000E00080080@000B0009⟩ Wait, Lyon! Don't run away! ¶ My brother and I have been so worried about you... ¶ We know more than anyone the gentleness of your spirit. ¶ Your father is deranged, isn't he? That's why Grado invaded Renais, right? ¶ Tell me, Lyon... Please... Tell me what has happened. ¶ ⟨000C⟩ I'm sorry, Eirika. ¶ I've wanted to see you and Ephraim for so long now... ¶ I wanted to see you so that I could apologize. ¶ The invasion of Renais... I couldn't stop it. ¶ I'm sorry, but I still cannot talk to you. Not yet... ¶ ⟨0009⟩ You... You have a reason, don't you? ¶ ⟨000C⟩ Mm... ¶ I can't talk about it now, but... ¶ I promise I will tell you everything someday. ¶ ⟨0009⟩ I see... I believe you, Lyon. ¶ ⟨0002⟩ I must tell you, I'm a little relieved. ¶ I was afraid you'd changed as much as your poor father has. I'm so glad. ¶ ⟨000C⟩ Me, too, Eirika... ¶ No, you have changed. ¶ You're even more beautiful than you were before. ¶ ⟨0009⟩ L-Lyon... ¶ ⟨000C⟩ I'm sorry, I have to go. But please remember this. ¶ This war started because I was too weak to stop it, but... ¶ I'll always be your friend. ¶ ⟨000C00110009⟩ Lyon...
#0a90 [3段] D ⟨00090010@0102000C0010@0122000C⟩ Eirika, what are you doing? It seems Queen Ismaire has been found. ¶ This way! ¶ ⟨0009⟩ Y-yes. Coming!
#0a91 [51段] D ⟨000E0010@010200080010@010F000D0010@0104000B0010@0157001C0008⟩ Queen Ismaire... ¶ Is she... ¶ ⟨000D⟩ We're too late. ¶ Her injuries are... She will not last much longer. ¶ ⟨0080@0004000B⟩ ...Jo...Joshua... ¶ ⟨0002⟩ ...Joshua... ¶ ⟨000E0080@000C000A⟩ Queen Ismaire! ¶ ⟨000B⟩ @0080@001E ¶ ⟨000B⟩ Oh, Joshua... Where is...that boy... ¶ ⟨000A⟩ Queen Ismaire... ¶ ⟨000B⟩ Please forgive me, Joshua... ¶ I was a foolish mother... ¶ I was so intent on being queen that I spared no time to be your mother. ¶ ⟨0002⟩ But I loved you nonetheless... Please understand... ¶ ⟨000A001100080011001D000A0010@012A00080010@0102001C000A⟩ ...... ¶ I know, Mother. ¶ ⟨0008⟩ Joshua... ¶ ⟨000B⟩ Joshua... ¶ It really is you... Joshua...my son... ¶ ⟨000B⟩ @0080@001D ¶ ⟨000B⟩ @0080@001E ¶ ⟨000A⟩ I'm sorry, Mother. I should never have left you. I've no excuse... ¶ I wanted to see the world as a man, not as a prince. I wanted to be worthy. ¶ I planned on returning to your side afterward... ¶ I was so foolish. If I'd been here, I could have-- ¶ ⟨000B⟩ No, it's fine. You're here now... ¶ Listen to me, Joshua. ¶ ⟨0002⟩ The Stone of Jehanna has... been destroyed. ¶ The one who tempted Carlyle is responsible... ¶ ⟨000A⟩ What? ¶ Who was it? ¶ ⟨000B⟩ ...Carried a dark stone... ¶ It is...the origin of all this... ¶ It should not exist... ¶ ⟨0002⟩ Joshua...you must... ¶ Our country...our people... ¶ ⟨000A⟩ I understand, Mother. ¶ ⟨000B⟩ Thank you...Joshua... ¶ I have something... Something I must give you... ¶ ⟨000A⟩ This is... ¶ ⟨000B⟩ It's one of the Sacred Twin relics, unique to House Jehanna... ¶ He who would rule our land must possess it... ¶ I've watched over it since your father passed away. ¶ I kept it safe and waited for this day to come... ¶ ⟨000A⟩ Mother... ¶ I have it now. ¶ I understand its meaning... ¶ ⟨000B⟩ Joshua... ¶ My...dear, sweet child... ¶ ⟨000B⟩ @0080@001D ¶ ⟨000B0011000A⟩ Mother...
#0a92 [25段] D ⟨000A0010@010F00080010@0102000B0010@012A000D0010@0122001C000B⟩ It's been more than ten years. ¶ ⟨0002⟩ I'd grown tired of the formality of palace life, so I...just left. ¶ I wrote a farewell and left the palace, taking nothing with me. ¶ I felt I could never understand the people while I stayed sequestered in a castle. ¶ I abandoned my identity and roamed the continent, working where I could. ¶ I wanted only to be worthy of becoming king. I knew one day I would return. ¶ ⟨0002⟩ Gods, I was so foolish! I was such a child, I see it now. ¶ Was I simply rebelling against my mother? Punishing her for tending to her duties? ¶ ⟨0008⟩ ...... ¶ ⟨000B⟩ I was a fool, yes, but I learned much over these ten years. ¶ I have learned about the hearts of our people, how they need to be governed. ¶ I have learned how our country needs to change and to grow. ¶ I have learned much, but I've lost much more. Mother... ¶ ⟨0008⟩ Prince Joshua... ¶ ⟨000B⟩ I made a promise. I want to continue what she began. ¶ I will help defeat Grado. I will defend Jehanna and her allies. ¶ ...I know it doesn't sound like me, but... ¶ ⟨000A⟩ On behalf of Frelia, I came to Jehanna with a letter to the throne. ¶ I give it to you. ¶ Prince Joshua of Jehanna... Let us fight together. ¶ ⟨000D⟩ Renais, Frelia, Rausten, and Jehanna. ¶ Four nations...united! ¶ ⟨0008⟩ Yes, I suppose that's true. And my brother is with us as well. ¶ And if it were possible... ¶ ⟨0002⟩ Lyon... I wish you could be here with us, too.
