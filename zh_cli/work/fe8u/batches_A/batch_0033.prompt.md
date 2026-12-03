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

#0b7c [5段] D ⟨00080010@016F0008⟩ This way! ¶ The enemy went into the recesses of this valley. ¶ ⟨00080011000A0010@011400080010@0102001C0008⟩ Brother. Do you smell something? ¶ ⟨000A⟩ Smell? ¶ ⟨0008⟩ Yes. An unpleasant odor, like sulphur. It's emanating from this valley.
#0b7d [5段] D ⟨000A0010@0114000A⟩ Are those...eggs? ¶ ⟨00080010@01260008⟩ Gorgon eggs... There are so many... ¶ ⟨0008001100080010@0102001C0008⟩ Brother! The eggs! They've started to hatch! ¶ ⟨000A⟩ No... He's led us into a trap! ¶ Watch out! Everyone, steer clear of those eggs!
#0b7f [3段] D ⟨000A0010@010200080010@0114001C000A⟩ Wait! ¶ ⟨0008⟩ Hold, Eirika! Don't go anywhere alone! ¶ ⟨000A⟩ Lyon's back there! I won't abandon him!
#0b80 [5段] D ⟨00090010@0102000F0010@01460009⟩ Lyon! Lyoooon! ¶ ⟨000F⟩ Ei...Eirika... ¶ ⟨0009⟩ Lyon? ¶ Where are you? ¶ ⟨000F⟩ I'm...here.
#0b81 [27段] D ⟨00090010@0102000C0010@01460009⟩ Lyon... ¶ Hold on. I'll save you! ¶ ⟨000C⟩ Forgive me...Eirika... ¶ It's over...for me... ¶ The Demon King has devoured my soul... ¶ I'm mad...and I'm going... to die... ¶ ⟨0009⟩ Lyon... ¶ What should I do? How can I help you? ¶ Tell me! I'll do anything, but you have to tell me! ¶ ⟨000C⟩ ...The Sacred Stone... ¶ Give me...the stone... ¶ ⟨0009⟩ What? ¶ ⟨000C⟩ My body...is being ravaged by the Demon King. ¶ If it continues unchecked, nothing can save me. ¶ But if I had the power of a Sacred Stone... ¶ I could save...my soul... ¶ ⟨0009⟩ Lyon... ¶ ⟨000C⟩ Please...Eirika... ¶ I don't want to die yet... ¶ I want to live...with you... ¶ If I had the Sacred Stone... I could...heal myself... ¶ Please... ¶ ⟨0009⟩ Could the Sacred Stone really do that? Could it heal you? ¶ ⟨000C⟩ Yes... ¶ Please...Eirika... ¶ ⟨0009⟩ I...trust you, Lyon. ¶ I have a stone right here.
#0b82 [27段] D ⟨00090010@0102000C0010@014A000C⟩ ...... ¶ Ah... It's true... A Sacred Stone... ¶ ⟨00020080@0004⟩ Ha ha...... Heh heh heh... ¶ An abominable Sacred Stone... Here in my grasp. ¶ ⟨0009⟩ What? Lyon? ¶ No... You're-- ¶ ⟨0080@0004⟩ @0080@0025 ¶ ⟨000C⟩ Ha ha...heh heh heh. ¶ ⟨0002⟩ How disappointing for you. ¶ This body is mine now. ¶ Nothing remains of your dear boy's soul. ¶ @0080@0025 ¶ ⟨0009⟩ You only pretended to be Lyon... You deceived me. ¶ Return him! Return Lyon now! ¶ @0080@0025 ¶ ⟨000C⟩ I'm afraid there's no hope of that. ¶ You see, I've devoured him. Bite by bite, slowly. How I savored it. ¶ Nothing remains but this suit of flesh I wear. There is nothing to heal. ¶ Not even the power of a Sacred Stone can craft something from nothing. ¶ He cannot be saved. ¶ @0080@0025 ¶ ⟨0009⟩ That...can't... ¶ @0080@0025 ¶ ⟨000C⟩ Ha ha... Bwah ha ha ha! ¶ I love how humans look when they're drowning in despair. ¶ Now is the time to be done with this stone. ¶ @0080@0025
#0b83 [8段] D ⟨000E0010@0114000C0010@014A000E⟩ Eirika! ¶ @0080@0025 ¶ ⟨000C⟩ Oh...caught up, have you? ¶ Hmm, I've changed my mind. ¶ I'll leave the girl alive. Take her. ¶ There are memories of you in this flesh I wear. ¶ And I hunger to see your face bear more suffering and pain. ¶ @0080@0025
#0b84 [14段] D ⟨000C0010@010200090010@0114000C⟩ @0080@001E ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Eirika! ¶ Wake up! Do you know who I am? ¶ ⟨000C0080@000D000B⟩ Brother... ¶ Lyon? Lyon's... ¶ ⟨0009⟩ Eirika... ¶ I know. Don't speak. ¶ ⟨000B⟩ I...I... ¶ Lyon is... He's really... ¶ ⟨0009⟩ Let's go back. ¶ L'Arachel will be worried. ¶ Eirika... ¶ You can weep now. As much as you need. Weep for me, as well...
#0b85 [24段] D ⟨00090010@0114000C0010@014A0009⟩ Hold! ¶ Demon King! ¶ @0080@0025 ¶ ⟨000C⟩ Hmph... You again? ¶ @0080@0025 ¶ ⟨0009⟩ ...I've one thing to ask before I slay you. ¶ Where is Lyon now? ¶ When I kill you... will Lyon return? ¶ @0080@0025 ¶ ⟨000C⟩ Heh heh... How little you understand. ¶ Lyon is no longer part of your world. He cannot be restored. ¶ I have devoured every last delicious scrap of his small soul. ¶ @0080@0025 ¶ ⟨0009⟩ You monster!!! ¶ @0080@0025 ¶ ⟨000C⟩ Why does this upset you? ¶ What does it matter what happens to that weakling now? ¶ He was a sickly cretin whose trivial dreams were nothing but hopeless-- ¶ @0080@0025 ¶ ⟨0009⟩ SHUT UP! ¶ He was my friend. ¶ We'll always be friends. I made a promise to him. ¶ ⟨0002⟩ You stole Lyon's soul and corrupted his dreams! ¶ I'll crush the life out of you.
#0b86 [5段] D ⟨00090010@011400090080@000B0009⟩ Gwaa...ah... ¶ What?! My body--! ¶ ⟨000C0010@014A⟩ @0080@0025 ¶ ⟨000C⟩ Don't resist. Soon you will be unable to move at all... ¶ @0080@0025
#0b87 [5段] D ⟨000C0010@014A00090010@0114000C0080@000C⟩ @0080@0025 ¶ ⟨000A⟩ So you had the Stone of Renais with you after all. ¶ If you'll just give me a moment to destroy it... ¶ @0080@0025 ¶ ⟨00090080@000B0009⟩ Stop...urgh!
#0b88 [98段] D ⟨00090010@0114000C0010@014A⟩ @0080@0025 ¶ ⟨000C⟩ And that's the end of your Sacred Stone... ¶ Now then, Prince Ephraim. Are you prepared? ¶ @0080@0025 ¶ ⟨0009⟩ Curse you... ¶ Do it!!! Finish me! ¶ With my dying breath, I'll cut you to ribbons. ¶ @0080@0025 ¶ ⟨000C⟩ ...... ¶ @0080@0025 ¶ ⟨0009⟩ What are you waiting for?! Are you frightened? ¶ @0080@0025 ¶ ⟨000C⟩ ...Tell me, Prince Ephraim of Renais. ¶ Why do you fight on? Do you think you accomplish your sad desire? ¶ Can you restore your homeland from the grave? Overthrow evil? ¶ Or protect your sister? ¶ @0080@0025 ¶ ⟨0009⟩ You won't kill me. I'll do all these things, fiend... ¶ All these things and more. ¶ For my friend Lyon... I will avenge his soul. ¶ I won't let his gentle image be defiled... ¶ ⟨000C0011000C0010@01460080@0004000C⟩ ...... ¶ ⟨0002⟩ I guess it's true... ¶ You haven't changed, Ephraim. ¶ ⟨0009⟩ Huh? ¶ ⟨0002⟩ What's-- ¶ ⟨0002⟩ What did you say? ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ What's going on? ¶ You're the Demon King... You're the ancient evil... ¶ You told me you'd devoured Lyon's soul, that nothing remained. ¶ So why did you... How do you know about me? ¶ ⟨0002⟩ It's not... ¶ Could it be...you... ¶ ⟨000C⟩ ...... ¶ ⟨0009⟩ Is that you...Lyon? ¶ ⟨0080@0004000C⟩ Uh-huh... ¶ That's right. ¶ It's me, Lyon, Prince of Grado. I'm not the Demon King. ¶ Sorry, Ephraim. ¶ That whole thing about the Demon King eating my soul and me dying? ¶ That was all a lie. ¶ ⟨0009⟩ Wha-- ¶ Why?! Why would you say such a thing?! ¶ ⟨000C⟩ Listen, Ephraim. ¶ I've always loved you. ¶ I've always hated you. ¶ I've always looked up to you. I wanted to be just like you. ¶ Then one day I realized... ¶ Someone like me could never become someone like you. ¶ You and Eirika are...overpowering. You blinded me with your radiance. ¶ How could I live in your shadows and not seethe with jealousy? ¶ ⟨0009⟩ Lyon... ¶ ⟨000C⟩ Before I ever touched the Dark Stone... ¶ I had a vision. A vision of the future of Magvel. ¶ I saw myself standing with two roads stretched out before me. ¶ One led to the Demon King, devouring both my body and soul. ¶ The other showed me the power to fight the Demon King's dominion. ¶ And I, well... ¶ ⟨0015000C0080@000E000C⟩ ...Gaa...urgh. ¶ ⟨0009⟩ Lyon! ¶ ⟨000C⟩ Then I acquired the Dark Stone. ¶ The Demon King began to eat my soul and corrupt my flesh. ¶ I almost vanished beneath the Demon King's mantle. ¶ Then I remembered you... My mind blazed into wakefulness. ¶ All at once, my mind shouted out, I will not be devoured! ¶ Just as I was about to lose myself to the Demon King, ¶ I was able to drive him back. ¶ The Demon King's desires are simple--foul, but uncomplicated. ¶ He wants nothing but the destruction, conquest, and subjugation of man. ¶ Those shallow desires are nothing to the dreams of the human heart. ¶ ⟨0002⟩ And of the two roads I had seen, I chose the latter. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ But I didn't want to appear before you here in the role of Lyon. ¶ Lyon, the piteous victim... The Demon King, the fiendish villain... ¶ It was all an act--high drama for you all, to suit this grand occasion. ¶ ⟨0002⟩ That's right, Ephraim. ¶ I'm the Demon King... The Demon King is me. ¶ ⟨0009⟩ You lie... ¶ It can't be. It's not possible. ¶ Lyon was... My friend was kind and caring... ¶ He was a good person... ¶ But you... You are not that person! ¶ ⟨000C⟩ Ephraim... ¶ ⟨0009⟩ You... You're the Demon King. Lyon is gone, and you are a liar! ¶ You're trying to trick me. You're trying to confuse me! ¶ ⟨0002⟩ I'm right, aren't I?! Tell me I'm right, Lyon! TELL ME! ¶ ⟨000C0080@000F000D⟩ I'm sorry, Ephraim. ¶ ⟨0002⟩ Ephraim, listen to me. ¶ Ten days from now... When the moon is swallowed by shadow... ¶ In Darkling Woods, I will perform a ceremony... ¶ Through this ceremony, I will gain immense power. ¶ Power to change not only Grado, but the entire world. ¶ ⟨0009⟩ Change...the world? ¶ ⟨000D⟩ But after that... I cannot save myself. ¶ I'll become the Demon King of old and try to destroy all of mankind. ¶ Ephraim. If you want to stop this, you must come to Darkling Woods. ¶ I want you to come. I need you to stop me. You must promise.
#0b89 [17段] D ⟨000C0010@0114000C⟩ @0080@001D ¶ ⟨000C⟩ ...Lyon... ¶ I... ¶ ⟨0080@0004000E0010@010200090010@0102000C⟩ @0080@001E ¶ ⟨0009⟩ Brother! ¶ Are you... You look ill. ¶ ⟨000C⟩ ...Is that you, Eirika? ¶ Don't worry. It's nothing. ¶ ⟨0009⟩ B-but...you're so pale. ¶ What happened? ¶ ⟨000C⟩ ...Eirika. ¶ ⟨0009⟩ Y-yes? ¶ ⟨000C⟩ Lyon is... ¶ Lyon's my friend. ¶ Forever and always. ¶ ⟨0009⟩ Brother... ¶ Let's get out of here. L'Arachel and the others are worried.
#0b8a [9段] D ⟨000A0010@012200080010@0104000B0010@0114000D0010@0102001C0008⟩ ...It appears the enemy fled over this cliff. ¶ ⟨000D⟩ I see no way we can pursue him now... ¶ ⟨000B⟩ So he got away, is that it? ¶ ⟨000A⟩ There's no cause to be discouraged. ¶ Beyond these mountains lie the heart of Darkling Woods. ¶ Before we enter, we must head north to Rausten. ¶ After all, we still need the Sacred Stone of Rausten. ¶ As long as even one stone remains, all hope is not lost. ¶ Come on. We cannot give in to despair when victory draws so near!
#0b8b [8段] D ⟨000C0010@0122000C⟩ Home at last. ¶ My dear, sweet palace. ¶ ⟨0015000C⟩ Uncle, I've returned. ¶ ⟨00090010@01530009⟩ Oh, L'Arachel! It's good to see you safe! ¶ ⟨000C⟩ Of course I'm safe, Uncle. ¶ Evil can never defeat the forces of righteousness! ¶ ⟨0009⟩ Ha! You're exactly right, my dear! ¶ Now tell me, who are our guests?
