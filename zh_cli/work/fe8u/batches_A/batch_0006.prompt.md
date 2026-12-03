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

#09ab [5段] D ⟨00090010@0102000C0010@01040009⟩ Why should we stay in the woods? ¶ ⟨000C⟩ In combat, the trees provide cover against attacks. ¶ The trees and branches make it difficult for enemies to strike. ¶ ⟨0009⟩ Is that so? Fair enough. ¶ Let's stick to trees then.
#09ac [9段] D ⟨000C0010@0122000C⟩ Oh, my! ¶ Those travelers are besieged by the agents of evil! ¶ ⟨000A0010@0123000A⟩ Ha ha ha! Right you are, Lady L'Arachel! ¶ ⟨000C⟩ I cannot allow this to happen! Come! ¶ We must charge down these cliffs and rush to their aid! ¶ ⟨00080010@01240008⟩ We charge down these cliffs, and the only thing we'll be rushing to is death. ¶ How about we find us a nice, gentle path down, hm? ¶ ⟨000C⟩ Ah... Yes, well... Let us hurry nonetheless. ¶ I simply cannot abide those wicked beasts running amok!
#09ad [13段] D ⟨000C0010@011A00090010@0110000C⟩ Everything is all right now, Lute. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Lute? ¶ ⟨0009⟩ Your flesh shows no sign of putrefaction. ¶ It seems you're not a revenant. ¶ ⟨000C⟩ Well, I should hope not! ¶ ⟨0002⟩ However, I'm obliged to help the ones who aided me against those fiends. ¶ So I'm afraid I'll be leaving you and traveling with them for a while. ¶ What will you do, Lute? ¶ ⟨0009⟩ That's a good question. A very good question indeed. Hmm... ¶ It's decided. I'll join you, Artur. ¶ After all, who wouldn't appreciate the help of a mage such as myself? ¶ There's no one better than me.
#09ae [11段] D ⟨000C0010@0102000E0010@0110000E0080@000A0008⟩ ...... ¶ ⟨000C⟩ Yes? Who are you? What do you want? ¶ ⟨0008⟩ Your flesh shows no sign of putrefaction. ¶ It seems you're not a revenant. ¶ ⟨000C⟩ I most certainly am not. ¶ Are you from this village? It's still not safe to travel outside. ¶ ⟨0008⟩ I am not a villager. I am Lute. I'm a mage! Possibly the best, in fact. ¶ I've decided to join you and your crew in gratitude for your help here today. ¶ After all, who wouldn't appreciate the help of a mage such as myself? ¶ There's no one better than me. ¶ ⟨000C⟩ What an unusual girl...
#09af [21段] D ⟨000A0010@010400080010@0102000B0010@011A000D0010@0110001C000A⟩ We've killed all the monsters. ¶ Still, we'd best burn the bones to ash to be sure they don't return. ¶ ⟨0008⟩ I still can't believe what we've been fighting here... ¶ I'd thought those fiends nothing more than myth and legend. ¶ ⟨000A⟩ Those revenants are said to be the least of the dark creatures. ¶ And yet, the weakest of them could outmatch any normal man. ¶ We cannot take this enemy lightly. ¶ ⟨000D⟩ Oh, yes. There are much worse than those revenants and the entombed... ¶ Let's see, there's the bonewalkers, mauthe doogs, gargoyles, baels... ¶ Why, I'll bet you just about any creature of lore could be walking again. ¶ Yes, we're in for some trouble. Even my fabulous power may not be enough. ¶ ⟨000B⟩ O divine light, show me... Is this a sign of dark days to come? ¶ ⟨000D0011000B0011000A0011001D00080080@000B0009⟩ By all that's holy, what is happening? ¶ ⟨000C0010@0104000C⟩ Princess Eirika, perhaps it would be wise to return to Frelia and regroup. ¶ Pressing forward seems foolish in light of recent events. ¶ We cannot face both Grado's forces and more of those terrible things. ¶ ⟨0009⟩ Seth, I follow your point, and nothing would please me more than running for safety. ¶ But what of my brother? He and his men are trapped in the same situation we are. ¶ I know full well that I may be leading us into even greater danger, but... ¶ Please try to understand. ¶ ⟨000C⟩ I do, my princess, and I vow to see you through this safely.
#09b0 [16段] D ⟨00090010@0102000C0010@0104000C⟩ We've killed all the monsters. ¶ Still, we'd best burn the bones to ash to be sure they don't return. ¶ ⟨0009⟩ I still can't believe what we've been fighting here... ¶ I'd thought those fiends nothing more than myth and legend. ¶ ⟨000C⟩ Those revenants are said to be the least of the dark creatures. ¶ And yet the weakest of them could outmatch any normal man. ¶ We cannot take this enemy lightly. ¶ ⟨0009⟩ By all that's holy, what is happening? ¶ ⟨000C⟩ Princess Eirika, perhaps it would be wise to return to Frelia and regroup. ¶ Pressing forward seems foolish in light of recent events. ¶ We cannot face both Grado's forces and more of those terrible things. ¶ ⟨0009⟩ Seth, I follow your point, and nothing would please me more than running for safety. ¶ But what of my brother? He and his men are trapped in the same situation we are. ¶ I know full well that I may be leading us into even greater danger, but... ¶ Please try to understand. ¶ ⟨000C⟩ I do, my princess, and I vow to see you through this safely.
#09b1 [24段] D ⟨00090010@0102000F0010@0122000F0080@000D000B⟩ Aha! Foul creatures, beware! ¶ I, L'Arachel, bestow upon you the honor of banishment at my blessed hands! ¶ ⟨0009⟩ ...... ¶ ⟨000B⟩ Oh... Where are the monsters? ¶ ⟨0009⟩ Well, we just finished... ¶ ⟨000B⟩ Ah, glad tidings indeed! The heavens must be rejoicing! ¶ I am...a tad disappointed however. ¶ After all, I did rush all the way here to show you the splendor of my might. ¶ ⟨000D0010@0123000D⟩ Gwah ha ha! It's a real shame, innit, Lady L'Arachel?! ¶ ⟨000D0011000D0010@0124000D⟩ What's shameful is the way you drag us around the countryside. ¶ ⟨000D00110009⟩ Pardon me, but...who are you? ¶ ⟨000B⟩ Me? ¶ Since you ask, please allow me to introduce myself. ¶ It is I, the true light and glory of the sacred realm of Rausten... ¶ ⟨000D0010@0123000D⟩ Stop! Lady L'Arachel, you mustn't continue! ¶ You cannot reveal your true identity here! ¶ ⟨000B⟩ Oh, yes, you're right. Oh, I get so careless sometimes! ¶ Now, I must ride off in anonymity. Oh, how beautifully romantic! ¶ ⟨0009⟩ Uh... Right. ¶ ⟨000B⟩ Fare thee well, strangers. Perhaps our paths will cross again. ¶ Come, Dozla! Rennac! We ride! ¶ ⟨000B0011000D⟩ Gwah ha ha! Let's go, Rennac! ¶ ⟨000D0011000D0010@0124000D⟩ All right, all right. ¶ ⟨000D00110009⟩ ...What was that about?
#09b2 [10段] D ⟨000C0010@011A00090010@0110000C⟩ Lute, help has arrived. ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Lute? ¶ ⟨0009⟩ Your flesh shows no sign of putrefaction. ¶ It seems you're not a revenant. ¶ ⟨000C⟩ Well, I should hope not! ¶ I wanted you to know help has arrived. Please be patient a bit longer... ¶ ⟨0009⟩ No, no. I insist on joining you in combat. ¶ I've been reading up on these revenants. They are, quite simply, no match for me. ¶ I am superior after all.
#09b3 [13段] D ⟨000C0010@010200090010@0110000C⟩ Who are you? ¶ ⟨0009⟩ ...... ¶ ⟨000C⟩ Um... ¶ ⟨0009⟩ Your flesh shows no sign of putrefaction. ¶ It seems you're not a revenant. ¶ ⟨000C⟩ No, I'm not. ¶ Are you from around here? ¶ There are still monsters about, so you should stay in-- ¶ ⟨0009⟩ No, no. I insist on joining you in combat. ¶ My name is Lute. I'm a mage of superior wisdom and rare ability. ¶ I've been reading up on these revenants. They are, quite simply, no match for me. ¶ I am superior after all. ¶ ⟨000C⟩ What an odd girl...
#09b4 [8段] D ⟨000C0010@FFFF00090010@01100009⟩ ...... ¶ ⟨000C⟩ Hm? ¶ ⟨0009⟩ Your flesh shows no sign of putrefaction. ¶ It seems you're not a revenant. ¶ I've decided to join you in battle now. ¶ My name is Lute. I'm a mage of superior wisdom and rare ability. ¶ I've been reading up on these revenants. They are, quite simply, no match for me. ¶ I am superior after all.
#09b5 [4段] D ⟨00090010@FFFF000C0010@015B000C⟩ Do you see that old snag to the south of here? ¶ Bet it would make a handy bridge if you could knock it over. ¶ Take a weapon to it and give it a few good whacks. That should do it. ¶ Here, take this and give it a try. It ought to do the trick.
#09ba [3段] D ⟨00090010@012A0009⟩ Well, well. There's an arena in this town. ¶ Perfect. My pocket's feeling a bit light. ¶ ⟨00150009⟩ Say, is that a cleric? It is! And a gorgeous one at that.
#09bb [10段] D ⟨000A0010@0111000A0080@000D00090010@012A0009⟩ Something amiss, Sister? You look flustered. ¶ ⟨000B0080@000D000B⟩ Ahhh! ¶ ⟨000B0011000C0010@0111000C⟩ P-pardon me. ¶ ⟨0009⟩ No, pardon me! I never meant to startle you. ¶ May I offer my apologies... ¶ ⟨000C⟩ No, it's not necessary... It was my fault. ¶ Excuse me, I must be going... Good day to you. ¶ ⟨000C00110009⟩ ...And there she goes. ¶ Not my lucky day... She was quite the beauty, too. ¶ Ah, such is life. I think I've time still to visit the arena, though.
#09bc [17段] D ⟨00090010@0134000C0010@014B000C⟩ Captain Saar of the Serafew Border Guard. How fare you? ¶ I bring orders from His Majesty. ¶ Rumor has it that Princess Eirika of Renais is making her way to Grado. ¶ You are to find her and to place her in custody immediately. ¶ ⟨0009⟩ Yes, sir! ¶ ⟨000C⟩ One more thing... ¶ A traitor to the empire has fled Castle Grado. ¶ We've received reports she is hiding somewhere here in Serafew. ¶ I don't care if you have to tear this town apart. Find the turncoat. ¶ ⟨0009⟩ Yes, sir, General Glen! ¶ If she resists, do we have permission to execute her? ¶ ⟨000C⟩ ...Yes. Permission granted. ¶ ⟨0009⟩ Understood! Grado's will be done. ¶ The Grado Empire will repay the debt of betrayal with blood! ¶ ⟨000C⟩ ...His Majesty relies upon you, Captain. Be sure his trust is not misplaced. ¶ That is all. ¶ ⟨0009⟩ Yes, sir!
#09bd [7段] D ⟨00090010@0113000C0010@014B000C⟩ Such loyalty to the crown. ¶ If only I could hold such conviction in the righteousness of our emperor. ¶ ⟨0009⟩ Something troubling you, Brother? ¶ ⟨000C⟩ No... Pay no mind to me. ¶ Come, Cormag. Let's go. ¶ From here, we ride northeast, back to the fort. ¶ ⟨0009⟩ Very well.
