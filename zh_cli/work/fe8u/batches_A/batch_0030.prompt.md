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

#0b41 [10段] D ⟨00090010@01460009⟩ ...... ¶ ⟨000C0010@0148000C⟩ Heh heh heh... ¶ He believes that thing is his wife... Aren't people amusing? ¶ ⟨0009⟩ Urr... ¶ Why... This terrible... ¶ ⟨0002⟩ Uh! Urr...gaa... ¶ Ahh...urr... ¶ ⟨000C⟩ Oh my, your nasty illness rearing its ugly little head again? ¶ There's no need to worry. The pain will pass shortly... ¶ Leave everything to your humble servant, Riev. Heh heh heh...
#0b42 [6段] D ⟨000C0010@0102000C⟩ Orson... ¶ Why would you betray us? ¶ ⟨000C001100090010@01440009⟩ ...Princess Eirika. ¶ If anyone could understand my feelings, it might be you. ¶ For the one I love... I betrayed everything. ¶ My country, my lord and master... Everything...
#0b43 [5段] D ⟨00090010@01440009⟩ Prince Ephraim... You never did know when to quit. ¶ Renais is already lost. It's too late... ¶ ⟨00090011000C0010@0114000C⟩ Orson... You will move from that place. ¶ That is my father's seat. It is his throne... ¶ You've no right to sit there.
#0b44 [8段] D ⟨00090010@01440009⟩ Seth... So you've come, have you? ¶ ⟨00090011000C0010@0104000C⟩ Sir Orson. ¶ ⟨000C001100090010@01440009⟩ You're an impressive knight, Seth. ¶ You would sacrifice your life for king and country. ¶ Not even a moment's pause. ¶ It's a pitiful, unrewarding life, through and through. ¶ ⟨00090011000C0010@0104000C⟩ It is my charge. It is my hope. ¶ Sir Orson... Prepare yourself.
#0b45 [5段] D ⟨000C0010@0118000C⟩ Sir Orson! ¶ You betrayed your master, Prince Ephraim, to Grado. ¶ Have you forgotten what it means to be a knight?! ¶ ⟨000C001100090010@01440009⟩ Kyle... You know nothing... ¶ I am happy now.
#0b46 [5段] D ⟨000C0010@0116000C⟩ Sir Orson... ¶ Why did you have to betray us? ¶ Your departed wife is weeping in shame. ¶ ⟨000C001100090010@01440009⟩ You're wrong, Forde. ¶ My wife is happy. We are so very happy.
#0b48 [2段] D ⟨00090010@01440009⟩ Monica... ¶ ⟨0009⟩ @0080@001D
#0b49 [4段] D ⟨00090010@0114000C0010@0104000C⟩ Prince Ephraim, Princess Eirika. The castle has been secured. ¶ And... ¶ ⟨0009⟩ What is it? ¶ ⟨000C⟩ ...This way. This is the room Orson was holed up in.
#0b4a [20段] D ⟨000B0010@0114000D0010@0102000E0010@0101000E⟩ ...Darling... ¶ ⟨000B⟩ You, you're Orson's... ¶ ⟨000D⟩ ...... ¶ ⟨000E⟩ Darling. ¶ Darling. ¶ Darling...darling...darling...darling... ¶ ⟨000B⟩ ...What?! ¶ This...is horrible... ¶ ⟨000D⟩ ......Oh! ¶ ⟨000B⟩ This same magic was used to control Emperor Vigarde. ¶ She's already dead, and her corpse was used to... ¶ ⟨000D⟩ Who? Who could... ¶ ⟨000B⟩ You needn't look any longer, Eirika. Let's go outside. ¶ ⟨000E⟩ Darling. Darling...darling... ¶ ⟨000D0011000D0010@0104000D⟩ ...You can't say this thing is truly alive anymore. ¶ I'll... ¶ ⟨000B⟩ No... I'll do it. ¶ ...The two of them spent every day in here, did they? ¶ ⟨0002⟩ Orson was mad. ¶ But I think he was happy...
#0b4b [9段] D ⟨000A0010@011400080010@0102000A⟩ We've finally made it back. ¶ Yet... ¶ ⟨0008⟩ Mmm... ¶ We can repair the castle, and what was stolen, we can do without. ¶ But the wounds and suffering inflicted upon the people of Renais... ¶ ⟨000A⟩ It's too late to undo their pain. ¶ Once I become king, I must set our country right. ¶ I doubt the people will give me a warm reception, though. I did abandon them. ¶ All I can do is try to win back their trust, no matter how long it takes...
#0b4c [3段] D ⟨000A0010@011400080010@0102000C0010@0104000C⟩ Princess Eirika, Prince Ephraim. ¶ You should look outside. ¶ ⟨000A⟩ Outside?
#0b50 [8段] D ⟨000A0010@011400080010@0102000C0010@0104000A⟩ ...... ¶ ⟨000C⟩ ...They're not cheering for you. They cheer because Orson's misrule is at an end. ¶ They cheer the possibility of a better tomorrow, not the deeds we did today. ¶ But how will the hearts of the people move tomorrow and the next day? ¶ That is for you to decide. ¶ ⟨000A⟩ I will not let their hopes and dreams be shattered again. ¶ I will be king. Like my father before me, I will dedicate myself to their happiness. ¶ ⟨0008⟩ And I will do all I can to help, Ephraim.
#0b51 [8段] D ⟨000A0010@011400080010@0102000C0010@0104000C⟩ Prince Ephraim, Princess Eirika. ¶ Before Renais fell, King Fado entrusted me with this message: ¶ ⟨0002⟩ Raise the twins' bracelets in the hall of kings. ¶ The seal will be broken. The resting place of the Sacred Stone will be revealed... ¶ ⟨000A⟩ I understand. ¶ ⟨0008⟩ So we're supposed to raise our bracelets over our heads, right? ¶ ⟨000A⟩ Let's try it, Eirika. ¶ ⟨0008⟩ I'm ready, Ephraim.
#0b52 [6段] D ⟨00090010@0114000C0010@01020009⟩ This is the Stone of Renais... ¶ ⟨000C⟩ Yes. This is one of the five stones that defeated the Demon King. ¶ ⟨0009⟩ If Lyon had acquired our bracelets, the stone would have been destroyed by now. ¶ Together, we protected the only power that can help us stop Lyon's insanity. ¶ ⟨000C⟩ Yes. It's the only hope left to us. ¶ Hope for you and me, and the last true hope for peace...
#0b53 [5段] D ⟨00090010@0114000C0010@01020009⟩ Let's get back, Eirika. ¶ ⟨000C⟩ ...Huh? ¶ Brother, look! Our bracelets, they're... ¶ ⟨0009⟩ What is this? ¶ Are they reacting to the light of the stone?
