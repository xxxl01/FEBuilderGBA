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

#0a44 [5段] D ⟨00090010@015A000C0010@FFFF0009⟩ You know we have no king in the Republic of Carcino. ¶ We're governed instead by a council of elders. ¶ It's a lot better than any stuffy, old monarchy, I can tell you that. ¶ You see, anyone can be a leader in Carcino if he's old enough. ¶ Of course, maybe that's why the country's in such a mess right now.
#0a45 [6段] D ⟨00090010@015D000C0010@FFFF0009⟩ I've heard that Prince Innes of Frelia is a fantastic tactician. ¶ Grado took Renais with no trouble, but Frelia still has yet to fall. ¶ They say it's because Prince Innes has spies reporting every move the empire makes. ¶ At the same time, all enemy spies in Frelia are exposed and executed swiftly. ¶ That means that none of Frelia's secrets are ever reported back to the empire. ¶ I've never met Prince Innes, but he doesn't sound like a man you'd want as an enemy.
#0a46 [30段] D ⟨000D0010@0121000D⟩ We're almost there! Come on! ¶ My teacher lives just up ahead. ¶ ⟨000E0010@0102000E0080@000C000A⟩ Slow down, Ewan. Let's stick together. ¶ ⟨00080010@010F001C0008⟩ ...This fog's getting thick. ¶ I don't expect any more surprise attacks, but that doesn't mean we-- ¶ ⟨000D⟩ Quit worrying, mister! ¶ You're gonna get left behind. ¶ ⟨0008⟩ ...Don't speak to me, boy. I don't tolerate insolence. ¶ ⟨000A⟩ Innes, he's only a child. There's no reason to be so rude. ¶ He is helping us after all. ¶ ⟨000D0080@000F000D⟩ That's right. Without me, you'd never get where you're going. ¶ So come on already! ¶ ⟨000D00110008⟩ Stop. ¶ Don't take another step. ¶ ⟨000D0010@0121000D⟩ Huh? ¶ That's gonna make it awfully hard to get where we need to go. ¶ ⟨0008⟩ ...What do you know about that fort? ¶ It looks like it's been abandoned for some time. Is anyone using it? ¶ ⟨000D⟩ Nope. It's really run-down. Nobody ever goes there. ¶ It's been empty for ages. I've been inside, so I know. ¶ ⟨0008⟩ Is that right? Then what's that sound, and where is it coming from? ¶ ⟨0080@0004000D⟩ Huh? What sound? ¶ Hey, you're right... I do hear a weird noise. ¶ You could hear that? Neat! You've got really good hearing. ¶ I wonder what it is... ¶ ⟨0080@0004000A⟩ There it is again. Prince, is this... ¶ ⟨0008⟩ Eirika. ¶ ⟨000A⟩ Yes? ¶ ⟨0008⟩ Get your troops ready. Tell them to prepare for battle... ¶ We've been spotted. Monsters are coming.
#0a47 [6段] D ⟨000C0010@012100090010@011C0009⟩ Ewan, it's dangerous here. Get behind me. ¶ ⟨000C⟩ No way. I'm gonna fight, too. ¶ ⟨0009⟩ No. You're too young. You're not ready for this. ¶ Are you going to do as I say or not? ¶ I don't know what I would do if you were to get injured. ¶ ⟨000C⟩ Oh...OK.
#0a48 [8段] D ⟨000C0010@012100090010@010F0009⟩ Get out of the way, boy. ¶ You're no use in battle. ¶ ⟨000C⟩ No way. I'm gonna fight, too. ¶ ⟨0009⟩ We don't need your help. You'll just be in the way. ¶ You can get yourself killed when you're older. ¶ ⟨000C⟩ Fine! I'll do what you say. ¶ ⟨0009⟩ You'd better do it quickly. ¶ Those beasts won't take it easy on you because you're young.
#0a49 [17段] D ⟨000C0010@012300090010@01220009⟩ What spacious chambers. ¶ Hm... A bit musty, but I like it. ¶ I've decided. We'll bed here for the night. ¶ I do wonder where Rennac disappeared to, though. ¶ I told him not to wander off, but... ¶ ⟨000C⟩ Hmph! ¶ Lady L'Arachel, this could be trouble. ¶ ⟨0009⟩ What is it, Dozla? ¶ ⟨000C⟩ Look there! Through that break in the fog... ¶ Looks like we've got some nasty creatures running 'bout this place. ¶ ⟨0009⟩ ...I can't see a thing. ¶ But this can be nothing but good fortune shining down on us again. ¶ Losing our way in the mountains and running into these abominations? ¶ There can be no doubt: we were brought here to destroy these foul things! ¶ Come, Dozla! We fight! ¶ ⟨000C0080@000E000C⟩ Gwah ha ha! ¶ My heart cries out for battle!
#0a4a [17段] D ⟨000C0010@012200080010@0104000A0010@0102000A⟩ Thank you, L'Arachel. ¶ ⟨000C⟩ Please, speak nothing of it. ¶ It is heaven's dictate that I come here to cleanse this charming place of monsters. ¶ What's important is-- ¶ Oh my! I just realized I have not yet had the honor of your name. ¶ ⟨000A⟩ Oh, you're right. ¶ How strange... We've met so often now that I had assumed you already... ¶ Please forgive my lack of manners. My name is Eirika. ¶ ⟨0008⟩ Milady... ¶ ⟨000A⟩ It's all right, Seth. She's clearly not our enemy. ¶ ⟨000C⟩ Eirika... ¶ Aha! So you must be Princess Eirika of Renais! ¶ It is simply an honor to meet you. ¶ And how strange that we should meet again in this place. ¶ You must be lost as well. This continent is so confusing. ¶ ⟨000A⟩ Um, yes. Actually, we're not lost at all. ¶ You see...
#0a4b [17段] D ⟨000C0010@012200080010@0104000A0010@0102000A⟩ Are you all right? L'Arachel? ¶ ⟨000C⟩ Uhnn... Can't believe it... ¶ Those foul wretches got the better of me. It must be part of heaven's plan... ¶ Oh! Something just struck me! ¶ I just realized I have not yet had the honor of your name. ¶ ⟨000A⟩ Oh, you're right. ¶ How strange... We've met so often now that I had assumed you already... ¶ Please forgive my lack of manners. My name is Eirika. ¶ ⟨0008⟩ Milady... ¶ ⟨000A⟩ It's all right, Seth. She's clearly not our enemy. ¶ ⟨000C⟩ Eirika... ¶ Aha! So you must be Princess Eirika of Renais! ¶ It is simply an honor to meet you. ¶ And how strange that we should meet again in this place. ¶ You must be lost as well. This continent is so confusing. ¶ ⟨000A⟩ Um, yes. Actually, we're not lost at all. ¶ You see...
#0a4c [13段] D ⟨000C0010@012200080010@0104000A0010@0102000C⟩ Is that so! ¶ Well, clearly, I must be allowed to accompany you. ¶ ⟨000A⟩ You want to travel with us? ¶ I appreciate your offer, but our journey is far too perilous. ¶ I do not wish to pull you into this madness. ¶ ⟨000C⟩ No, no, no. ¶ ⟨0015000C⟩ @0080@001D ¶ ⟨0006000C⟩ @0080@001C ¶ ⟨000C⟩ There can be no doubt that we were sent here to aid you. ¶ It is all part of the grand design. ¶ I, L'Arachel, shall play my role and fulfill my divine duties. This I swear! ¶ ⟨0008⟩ Are you sure this is wise, Princess? ¶ ⟨000A⟩ Don't worry, Seth.
#0a4d [8段] D ⟨00080011000A001100090010@0123000C⟩ ...Well, that's that, Dozla. ¶ You and I are now traveling with Eirika and her companions. ¶ ⟨0009⟩ Gwah ha ha! I understand. ¶ For you, Lady L'Arachel, I would do absolutely anything! ¶ I would run to the ends of this world and dive into a sea of evil! ¶ ⟨000C⟩ How very like you, my dear, dedicated Dozla! So noble! ¶ Come! We're off! ¶ ⟨0009⟩ Gwah ha ha!
#0a4e [38段] D ⟨000A0010@0121000A⟩ Teeeaaaacher... Hellooooooo... ¶ ⟨0002⟩ That's strange. He's not here. ¶ Must be out wandering again. ¶ ⟨00080010@0102001C0008⟩ He's out? ¶ That poses a problem. Do you know when he'll return? ¶ ⟨000A⟩ Hmmm... I don't know. ¶ He often goes out and looks for people in need. ¶ ⟨000F0010@0120000F⟩ ...I believe I told you it would be best to stay away. ¶ ⟨000F0080@000F000D⟩ I've been charged with a mission and must depart again soon. ¶ ⟨000A⟩ Ah! Teacher! ¶ ⟨000A0011000B0010@012100080080@000B0009⟩ Y-you... ¶ We've met before, haven't we? ¶ You were looking for someone... ¶ ⟨000D⟩ ...Oh, yes. ¶ And now we meet again. ¶ ⟨000B⟩ These people say they want to go through Caer Pelyn. ¶ I could guide them myself, but I thought it might be better if you went, too. ¶ That's why I brought them here. ¶ What do you say? Will you guide them? ¶ ⟨000D⟩ ...... ¶ ⟨00090080@000C000A⟩ Would you, please? ¶ ⟨000D⟩ ...Very well. I'm heading there now. ¶ If you need to go to Caer Pelyn, you're free to follow me. ¶ ⟨000A⟩ You don't mind? ¶ ⟨000D⟩ We have little interest in the outside world, but we do not refuse travelers. ¶ ⟨0002⟩ I should warn you: the road is not easy, and you look very weary. ¶ You should rest a night before attempting the mountains. ¶ ⟨00080010@010F0008⟩ We do need rest, it's true. ¶ We are all exhausted from our encounter with those creatures. ¶ We must give our men time to heal, or they'll be useless in an emergency. ¶ ⟨000B⟩ It's settled then. I'll go on ahead and let the elder know we're coming. ¶ See? Even when there's no fighting to be done, I'm still useful! ¶ ⟨000B0080@0010000A⟩ No, wait! ¶ ...He's gone. I wonder if he'll be all right. ¶ ⟨0008⟩ Idiotic boy. ¶ I understand his need to be helpful, but... ¶ ⟨000D⟩ Ewan knows this land well. You needn't worry about him. ¶ We'll depart at sunrise. I suggest you all get some rest.
#0a4f [45段] D ⟨00090010@0102000C0010@014B000C⟩ Princess Eirika of Renais. Hold. ¶ ⟨0009⟩ Who? ¶ You... You're General Glen of Grado. ¶ We met once in the capital, didn't we? ¶ You were very kind to me. ¶ However, if you're here now, I have to assume this means... ¶ ⟨000C⟩ Yes, it does. I wish our reunion could come under different circumstances. ¶ Eirika, I must tell you, I come here on the direct orders of the emperor. ¶ I'm to bring to justice the rebel army leader who's been terrorizing Carcino. ¶ It's you, Eirika. They say you've been murdering innocents. ¶ ⟨0009⟩ What? ¶ Wait! What do you mean? I... ¶ ⟨000C⟩ ...If you have something to say, I would hear it. ¶ I know all too well that Grado has robbed you of your homeland, but even so... ¶ I do not believe revenge could drive a woman like you to such depths. ¶ ⟨0015000C⟩ And yet...here you are in Carcino with a small army under your command. ¶ And the emperor tells us that you massacred everyone in Port Kiris. ¶ ⟨0009⟩ That... That's a lie! ¶ I could never... ¶ ⟨000C⟩ Go on. ¶ ⟨00090080@000A000A0010@010F0080@0004000A⟩ ...This is ridiculous. Believe what you want. ¶ Could one of the legendary Imperial Three honestly be as stupid as this? ¶ ⟨000C⟩ ...What do you mean? ¶ ⟨000A⟩ Carcino betrayed Frelia and set a pack of mercenary dogs to kill me. ¶ And you paint Eirika a rebel instigator? It's an absurd farce. ¶ Your emperor commits horrors, and you believe Eirika is a criminal? ¶ ⟨000C⟩ ...What are you saying? ¶ ⟨000A⟩ You truly are blind, aren't you? ¶ You're one of the Imperial Three, and yet you can't see your emperor's plan? ¶ ⟨0008⟩ That's enough, Prince Innes. There's no need to provoke him. ¶ General Glen, we've told you what we know to be true, what we've seen firsthand. ¶ We don't want to fight you... ¶ But if you push us, we will drive you back to Grado with your tail between your legs. ¶ ⟨000C⟩ ...I see. ¶ You...are more observant than you know. I am ignorant of the emperor's designs. ¶ General Duessel and I both questioned the wisdom of this war. ¶ ⟨0002⟩ And if you really are innocent of the crimes attributed to you... ¶ Why would His Majesty lie to us? I must know the answer. ¶ ⟨0008⟩ So, you...believe us? ¶ ⟨000C⟩ The Princess Eirika I met long ago was kind and merciful in spirit. ¶ You've faced relentless hardship, and yet that selfsame spirit remains true. ¶ ⟨0002⟩ ...Let's put our fight aside for now. ¶ I will learn the truth. Then I will once again perform the duties of my office. ¶ If you have lied to me today, I will hound you to the very grave itself. ¶ ⟨0008⟩ Very well...
#0a50 [24段] D ⟨00090010@014B000C0010@0142000C⟩ Glen. Where do you think you're going? ¶ ⟨0009⟩ Valter... ¶ ⟨000C⟩ Tsk, tsk. What am I to make of this? ¶ Those little birds I saw flitting away into the mountains looked vaguely familiar. ¶ What do you suppose would happen if it were known you let Eirika escape? ¶ ⟨0009⟩ Do as you will. ¶ I'm returning to the capital. I have questions for the emperor. ¶ Clear the path, Valter. ¶ ⟨000C⟩ Hold on now. No reason to rush off, is there? ¶ After all, this is where you're going to die. See? ¶ ⟨0009⟩ ...What are you babbling about? ¶ ⟨000C⟩ Heh heh... ¶ We were a grand trio--the Imperial Three: you, Duessel, and me. ¶ But my place among you was stolen, and I was exiled from Grado. ¶ ⟨0009⟩ You slaughtered people who had no intention of fighting. ¶ The emperor's punishment was just and warranted. ¶ ⟨000C⟩ Heh heh...heh heh heh... ¶ After my fall from glory, only desire kept me alive. Desire for revenge. ¶ My hatred burned so fierce that I was only barely able to keep my sanity. ¶ That hatred keeps me warm still today. Oh, how it burns... ¶ ⟨0009⟩ ...... ¶ ⟨0080@0004000C⟩ Hear me, Glen, wyvern general of the Imperial Three. ¶ I live for battle. I crave it. I have no need for peace. ¶ That is why you must die.
#0a51 [4段] D ⟨000C0010@014B000C⟩ Cur! You're mad! ¶ ⟨000C001100090010@01420009⟩ A battle between generals... Sends the spirit soaring, eh? ¶ Come, Glen! Entertain me! Ha ha ha ha ha ha! ¶ ⟨00090011000C0010@014B000C⟩ Urrgh...
#0a52 [1段] D ⟨000C0010@0142000C⟩ Go. The small fish are yours.
