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

#0beb [1段] D ⟨00090010@01240009⟩ Come on... You can't be serious!
#0bec [1段] D ⟨00090010@01250009⟩ We must be steel blades with which to pierce the enemy.
#0bed [1段] D ⟨00090010@01260009⟩ I'll do what I can.
#0bee [2段] D ⟨00090010@01290009⟩ That's the heart of the darkness I've studied? ¶ ⟨0005⟩ It can't be...
#0bef [1段] D ⟨00090010@012B0009⟩ I will show you the honor and valor of the Frelian Pegasus Knights.
#0bf1 [13段] D ⟨00090010@0102000C0010@01220009⟩ There! ¶ ⟨000C⟩ We did it. The Demon King's soul has been bound once more. ¶ But, Eirika, it's not over yet. ¶ The Demon King's soul rages against its prison. ¶ We must return it to its proper place--and quickly. ¶ But first, we must defeat the Demon King's soulless body! ¶ ⟨00090080@000C000A⟩ That thing? ¶ ⟨000C⟩ Uh-huh... The real battle's just beginning. ¶ Our ancestors paid dearly for their victory. A mountain of corpses... ¶ It's written the Demon King was surrounded by the dead before he finally fell. ¶ ⟨00080010@01040008⟩ We're all prepared to do what must be done. ¶ ⟨000A⟩ I have no desire to make any more heartbreaking sacrifices. ¶ I promised we would all return safely, and return safely we shall!
#0bf2 [13段] D ⟨00090010@0114000C0010@01220009⟩ Did we do it? ¶ ⟨000C⟩ Yes, we did it. The Demon King's soul has been bound once more. ¶ But, Ephraim, it's not over yet. ¶ The Demon King's soul rages against its prison. ¶ We must return it to its proper place--and quickly. ¶ But first, we must defeat the Demon King's soulless body! ¶ ⟨00090080@000C000A⟩ That thing? ¶ ⟨000C⟩ Uh-huh... The real battle's just beginning. ¶ Our ancestors paid dearly for their victory. A mountain of corpses... ¶ It's written the Demon King was surrounded by the dead before he finally fell. ¶ ⟨00080010@01040008⟩ We are all prepared to do what must be done. ¶ ⟨000A⟩ No... I'll do it. ¶ I have no intention of seeing anyone else die!
#0bf3 [1段] D ⟨000C0010@0102000C⟩ Lyon... Lend me strength!
#0bf4 [2段] D ⟨000C0010@0114000C⟩ Demon King... ¶ I'm going to kill you!
#0bf5 [12段] D ⟨000A0010@011400080010@0102000B0010@010F000D0010@0122001C0008⟩ That's it. It's over, isn't it? ¶ ⟨000D⟩ Yes. Evil has been imprisoned, locked away. ¶ The legends of old have been mirrored in our actions today. ¶ ⟨000B⟩ No, we've done far more than the legends ever told. ¶ We've destroyed the Demon King's body. He can never come back. ¶ ⟨0008⟩ That's right. And we have you all to thank for it. ¶ ⟨000A⟩ And another thing... ¶ In that ancient battle, it took the might of the five heroes to do what we did. ¶ We did not have their extraordinary power to draw upon. ¶ ⟨0008⟩ No, we didn't. We conquered darkness and restored peace to the land, thanks to you. ¶ It was because you never gave in, you never stopped fighting. None of you, not once. ¶ Thank you...
#0bf6 [11段] D ⟨00080010@0108000A0010@012C000D0010@010F000B0010@012B001C0008⟩ This means we've accomplished our mission! ¶ I must relay the good news to King Hayden at once. ¶ ⟨000A⟩ Yes. I'm sure Father will be most pleased. ¶ Brother! This means peace will be restored, doesn't it? ¶ Shall I fly back to Frelia and let him know? ¶ ⟨000D⟩ There's no need to rush. ¶ I'm sure he knows. After all, we were together, and that ensured our victory. ¶ ⟨000B⟩ Of course, Prince Innes... ¶ ⟨00080011000A0011000D0011000B001100090010@0107000C0010@01050009⟩ Hmmm... Looks like we're on the outside looking in, eh? ¶ Even so, the fighting's over. And that's something to be happy about. ¶ ⟨000C⟩ Exactly.
#0bf7 [15段] D ⟨000A0010@011B00080010@011C000C0010@011E001C000A⟩ Well that took some doing, but we finally finished the job. ¶ ⟨0008⟩ We certainly earned our pay... Please tell me we're going to enjoy it. ¶ ⟨000C⟩ Let's go home, Chief. ¶ ⟨000A⟩ Let's see now... Shall we head back to Jehanna? ¶ I guess we could stop in at the guild and get our next contract, eh? ¶ ⟨0008⟩ But the queen's gone... ¶ I wonder what Jehanna will do now. ¶ ⟨000A⟩ I'm sure it'll all work out. ¶ After all's said and done, it's our home. ¶ C'mon. It's time for Gerik's band to ride. ¶ ⟨000C⟩ Let's go. ¶ ⟨000A001100080011000C0011000C0010@012A000C⟩ ...... ¶ ⟨0002⟩ ...Hm... Heads. ¶ Looks like I should be getting back as well. ¶ Homecoming time...
#0bf8 [8段] D ⟨00080010@0111000A0010@01190008⟩ It's over, isn't it? ¶ The demon that drove Grado to madness is dead and gone. ¶ ⟨000A⟩ I-I can't believe that I was part of this whole thing... ¶ ⟨00080011000A001100080010@0113000A0010@0125000C0010@01290008⟩ The war is over. But so much remains to be done. ¶ Our country lost this war. The road ahead will be long and hard. ¶ ⟨000A⟩ That's true. And yet... It's a road we must travel. ¶ That's the burden survivors must shoulder. ¶ ⟨000C⟩ Yes. And we must fulfill the dreams of Emperor Vigarde and Prince Lyon.
#0bf9 [11段] D ⟨00090010@0122000D0010@0123000B0010@0124001C0009⟩ Dozla, Rennac. We've done it. ¶ ⟨000D⟩ Gwaa ha ha! And a job well done it was, Princess L'Arachel. ¶ ⟨000B⟩ Whew... It's finally over. ¶ So it's about time for me to... ¶ ⟨0009⟩ Hold it! I gave you no orders to leave! ¶ I am the princess of Rausten, lest you forget. ¶ I have many missions yet to fulfill. ¶ Come, Dozla, Rennac. It's time to go! ¶ ⟨00090011000D⟩ Gwaa ha ha! Wait up! ¶ Let's move, Rennac! ¶ ⟨000D0011000B⟩ ...Sigh.
#0bfa [9段] D ⟨000A0010@012000080010@0126000F0010@0121001C0008⟩ ...... ¶ ⟨000A⟩ ...... ¶ ⟨0008⟩ The darkness... It's gone. ¶ ⟨000A⟩ Yes. That's the end. ¶ ⟨0008⟩ I guess so... ¶ ⟨000A⟩ Let's return home, Lady Myrrh. ¶ Our friends and family will be worrying about us... ¶ ⟨000A001100080011000F0080@000E000C⟩ What? Hey, Teacher! ¶ Where are you going? Wait up. I'm coming with you.
