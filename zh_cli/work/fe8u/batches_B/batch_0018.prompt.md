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

## 待翻译条目（共 4 条）

#0d47 [64段] D ⟨00090010@0119000C0010@0125000C⟩ Amelia. ¶ ⟨0009⟩ General Duessel. ¶ ⟨000C⟩ It seems like you've grown quite comfortable with the spear. ¶ ⟨0009⟩ Yes, sir! I have, sir. Thank you. ¶ ⟨000C⟩ You did well to choose the spear as your weapon. It suits your height well. ¶ It also extends your reach and enables you to strike with force. ¶ More force, even, than a sword could bring to bear in a battle. ¶ All weapons have their own unique characteristics. ¶ You're familiar with the idea that some weapons are strong against others? ¶ ⟨0009⟩ Isn't that what they call... the weapon triangle? ¶ ⟨000C⟩ Yes, it is. And from the looks of things, your affinity for the spear is quite good. ¶ If you continue to practice, you should continue to improve and grow stronger. ¶ ⟨0009⟩ Really? ¶ ⟨0005⟩ Ah, that makes me happy. ¶ ⟨000C⟩ Mm. To begin with, the spear is quite a deep weapon... ¶ Yet the attacks comprise three surprisingly simple movements. ¶ Right step, left step, and thrust. ¶ ⟨0009⟩ Right step, left step, and thrust... I'm following you. ¶ ⟨000C⟩ Excellent. But listen, Amelia. ¶ ⟨00090080@000B0009⟩ Y-yes? ¶ ⟨000C⟩ Because they are so simple, they are easy to learn but tough to perfect. ¶ They are the strongest and most pure of techniques. ¶ When you practice them, practice perfecting each gesture. ¶ And remember, the spear is a subtle and powerful weapon. ¶ ⟨0009⟩ Yes, sir! ¶ ⟨000C⟩ Now it goes without saying that other weapons have their good points, too. ¶ Swords are easy-to-use, all-purpose weapons, and axes possess devastating strength. ¶ You should learn to use each weapon type. ¶ If you can master them all, you'll be an unstoppable force. ¶ That is, of course, if you can overcome your own natural affinities. ¶ To begin with, you should work on mastering one weapon type. ¶ Then you can gradually change weapons until you can use them all. ¶ That's what I have done, you understand. ¶ That's called being multi-proficient. ¶ ⟨0002⟩ I'd like to tell you more about different weapons, but that lecture must wait. ¶ ⟨0009⟩ ...Wow... ¶ General Duessel, you know so much about weapons, don't you? ¶ I didn't even realize how caught up I'd become. All right! ¶ ⟨00090080@000B000C⟩ What is it? Where are you rushing off to? ¶ ⟨0009⟩ I want to practice the things you've told me about. ¶ The basics--right, left, thrust. Right? ¶ ⟨000C⟩ Mm, that's correct. But... ¶ I'm happy to see you so enthused, but do you have any reason to rush so? ¶ ⟨0009⟩ Um, well... ¶ There's someone--one of the Knights of Renais--to whom I do not want to lose. ¶ ⟨000C⟩ Ah. ¶ ⟨0009⟩ It's not that we're going to fight, or that I want to defeat him or anything... ¶ It's just that we're kind of keeping track of the other's progress, and... ¶ It's just a thing we do. ¶ ⟨000C⟩ I see. I think that should prove to be a good source of motivation then. ¶ Get to it. ¶ ⟨0009⟩ Yes, sir! ¶ Oh...I think I'll, um, go and practice over there... ¶ I'd be nervous in front of you, so I'm going to practice on my own. ¶ I'll be back to show you later. ¶ ⟨000C⟩ All right. Understood. ¶ ⟨0009⟩ Great! See you later! ¶ ⟨000900110006000C⟩ Ha ha... Such energy. I feel energized just being around her. ¶ She's just a girl now, but someday she'll be a woman of grace and beauty. ¶ ...Oh, that face...where have I... ...... ¶ ⟨0002⟩ !! ¶ ⟨0005⟩ Wait...could it be? ¶ Yes! I remember now! That's definitely it. ¶ Amelia! Amelia! Where could she--
#0d48 [77段] D ⟨00090010@0119000C0010@0125000C0080@000E000C⟩ Amelia! There you are. ¶ ⟨0009⟩ Oh, General Duessel. ¶ ⟨000C⟩ I've been looking for you. And now I've found you. ¶ ⟨0009⟩ Um, wh-what's happened? I've never seen you in such a rush. ¶ ⟨000C⟩ There's something I'd like to ask-- No, something I'd like to tell you. ¶ ⟨0009⟩ Er, all right. What is it? ¶ ⟨000C⟩ I remembered. ¶ I told you that I thought I'd seen your face before, didn't I? ¶ ⟨0009⟩ Uh, yes. ¶ ⟨000C⟩ Well, I remembered. ¶ ⟨0009⟩ Oh, is that it? ¶ Please don't keep me waiting, tell me. ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ Amelia. What is your mother's name? ¶ ⟨0009⟩ ! ¶ ⟨0005⟩ ...... ¶ ...My mother... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ My mother's name is... Melina... ¶ ⟨000C⟩ And what happened to her? ¶ ⟨0009⟩ When I was just a child, she was stolen away by bandits. ¶ My father had already passed away, so I was totally...sniff... ¶ ⟨0009⟩ @0080@001D ¶ ⟨0009⟩ I'm sorry... ...... ¶ ⟨0009⟩ @0080@001E ¶ ⟨0009⟩ I was left... all on my own... ¶ ...... ¶ ⟨0009⟩ @0080@001D ¶ ⟨000C⟩ ...... ¶ ⟨0005⟩ I was right... ¶ You can rest easy, Amelia. Your mother is alive and well. ¶ ⟨0009⟩ @0080@001C ¶ ⟨0009⟩ What!? ¶ ⟨000C⟩ It happened a few years back. ¶ I was leading a patrol near the Grado border. ¶ We unexpectedly rode up on a group of bandits, and a battle ensued. ¶ When we had taken care of the bandits, we rescued a lone female captive. ¶ We figured she had been taken from some village, but she was in shock. ¶ In fact, her distress was so great, she had forgotten much about herself. ¶ Her body was in such a weakened state that she could barely walk. ¶ We felt such pity for her that we took her to a peaceful village we knew of. ¶ There, we set up a home for her where she could recover and live quietly. ¶ Some years later, she was restored to her former vitality. ¶ Slowly, she began to recall the lost memories of her past. ¶ Only recently did she remember that she had once had a daughter. ¶ I took time off from my duties and visited the village where she had lived. ¶ But the villagers told me her daughter had left the village some time ago. ¶ With no clues as to the girl's whereabouts, I'd almost given up hope of finding her. ¶ And then, in the strangest of places... ¶ ⟨00090080@000C000A⟩ I-it can't be! Th-that woman... What is her name? ¶ ⟨000C⟩ Her name is Melina... ¶ ⟨0006⟩ Amelia, she's your mother. ¶ ⟨000A⟩ What!? ¶ ⟨0006⟩ Are you... Are you sure? ¶ ⟨000C⟩ Yes, I am. I see Melina's face reflected in your own. ¶ There's no mistake. ¶ ⟨0005⟩ Isn't it wonderful, Amelia? ¶ ⟨000A⟩ @0080@001E ¶ ⟨000A⟩ My...mother... ¶ ⟨000A⟩ @0080@001D ¶ ⟨000A0080@000C000A⟩ Sniff... Thank you... Thank you... ¶ ⟨000C⟩ Mm... ¶ ⟨000A0080@000C000A⟩ Sniff...aaa... ¶ ⟨000A0080@000C000A0080@000C000A⟩ Aaa...waaaaaaa!! ¶ ⟨000C⟩ ...Amelia... ¶ ⟨000A0080@000C000A⟩ Waa... Thank...you... ¶ ⟨0002⟩ Waaa... ¶ ⟨0004⟩ Thank... ¶ ⟨0005⟩ you... ¶ ⟨0006⟩ Sniff...... ¶ ⟨000C⟩ @0080@001E ¶ ⟨000C⟩ I, uh, I'm so happy for you, Amelia... ¶ Sniff... Oh, no. ¶ ⟨0002000C⟩ @0080@001D ¶ ⟨000C⟩ Old age must have loosened these dry, old tear ducts... ¶ Sniff...sniff...
#0d49 [18段] D ⟨00090010@0125000C0010@01290009⟩ Don't tell me you've joined up here as well, have you? ¶ ⟨000C⟩ ...General Duessel. ¶ Prince Lyon no longer holds the capital. ¶ My reason for remaining is gone... ¶ ⟨0009⟩ Knoll, I have something I would ask you. ¶ What exactly happened to His Majesty and Prince Lyon? ¶ ⟨000C⟩ ...... ¶ Do you have the courage to hear that answer? ¶ I think perhaps that it will not be an answer you want to hear. ¶ ⟨0009⟩ What does that mean? ¶ ⟨000C⟩ Are you familiar with a certain foreign anecdote of comedic nature? ¶ It involves two starving men and a single loaf of bread. ¶ If they break the loaf in two, both men will die of starvation... ¶ ⟨0009⟩ Knoll, I'm not asking for a riddle. Let's not waste any more time here. ¶ I'm ready to hear the truth. Nothing you tell me could surprise me. ¶ ⟨000C⟩ If that is your wish, General Duessel... I will speak frankly. ¶ This is something that Prince Lyon does not know. ¶ Something that no one should know.
#0d4b [33段] D ⟨00090010@0125000C0010@0129000C⟩ ...... ¶ ⟨0009⟩ Knoll. ¶ ⟨000C⟩ Is that you, General Duessel? ¶ ⟨0009⟩ You're tired, aren't you? Worn to the bone. ¶ I understand how you feel, but on the battlefield, this only invites death. ¶ ⟨000C⟩ You are probably right... ¶ And yet that might be best. ¶ ⟨0009⟩ What are you planning to do from here on? ¶ ⟨000C⟩ I do not know... ¶ I have lost my way. ¶ Perhaps I should have been executed in the capital. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ I once studied dark magic alongside Prince Lyon. ¶ He was such a gentle soul. You could see it--he was too kind to survive. ¶ Prince Lyon dreamt of finding happiness for all of Grado's citizens. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ And now, Prince Lyon is no more. ¶ I have lost everything. ¶ ⟨0009⟩ I have also lost everything. ¶ And we have both lost our ways. ¶ We are dead men who have stayed too long away from our graves. ¶ But remember, Knoll... ¶ You cannot see the future, but you can look back at your past. ¶ Look and learn. And remember. ¶ What gave your life meaning, and what has taken meaning from you now? ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ If you still hold the convictions that guided you in Grado, you can start anew. ¶ That... That is what I must do. ¶ We may be diminished by our shame, but we are not dead yet, my friend. ¶ ⟨000C⟩ General Duessel... ¶ I am not as strong as you. ¶ Still, I believe you are right. I, too, shall search for a new path. ¶ ⟨0002⟩ A path that guides me to realizing the dreams Prince Lyon once held so dear.
