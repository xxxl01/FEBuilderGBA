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

#09e4 [27段] D ⟨00090010@0148000C0010@01360009⟩ So, tell me... ¶ You have ascertained Eirika's whereabouts, have you not? ¶ ⟨000C⟩ I have. ¶ I sent some of our men to follow the princess as she fled Serafew. ¶ They tell me Eirika and her friends will be coming this way shortly. ¶ Our ambush is ready and waiting. There's no way they can escape. ¶ Like rats in a sack, as they say. Heh heh heh... ¶ ⟨0009⟩ Very good... Won't that wretched Valter be delighted. ¶ ⟨0002⟩ Now about this Princess Eirika... I hear she's quite a handful. ¶ They say her paladin withstood Valter's lance... ¶ Tell me, Novala, are you certain you can handle this assignment? ¶ ⟨000C⟩ Don't worry. Everything is under control. ¶ I've brought along a certain something from Renais. ¶ It will negate whatever futile resistance they offer. Ha ha ha... ¶ ⟨0009⟩ Heh heh heh... Pray it goes as you say. ¶ Very well. Do what you must. I must return to the capital. ¶ ⟨000C⟩ Will you not stay and see how Eirika looks in captivity? ¶ ⟨0009⟩ Unlike two other layabouts I know, I do not have such time to waste. ¶ I have much to do for our master. A mountain of tasks awaits me. ¶ My time is far too precious to waste on the likes of that royal whelp. ¶ Trifles such as these are best left in the hands of servants...such as you. ¶ ⟨000C⟩ Y-yes, of course... ¶ Then...travel well. ¶ ⟨001500090011000C⟩ Hmph... Freakish old man. ¶ You should have watched. You might have learned something. ¶ I will capture the princess, and I will replace you at our master's side. ¶ You will stew in regret, and I will enjoy every moment.
#09e5 [26段] D ⟨000A0010@0102000D0010@0136000D⟩ Ha ha ha... ¶ Princess Eirika of Renais! ¶ Accept your fate. You have nowhere to flee! ¶ ⟨0080@0004000A⟩ What?! Who are you? ¶ And where...where did you come from? ¶ ⟨000D⟩ You're as beautiful as I'd heard... And you're even wearing your bracelet. ¶ I suppose we should begin there. Would you surrender your lovely little trinket? ¶ ⟨00080010@01040008⟩ Ah! ¶ ⟨000A⟩ My bracelet... ¶ Why do you want it? ¶ ⟨000D⟩ His Majesty desires it. That's reason enough. ¶ Once I present it to him, he will make me a general, and I will be famous. ¶ Come, hand it over. Do it quickly, and I'll leave you alive. ¶ ⟨0008⟩ Princess Eirika, you will do no such thing. ¶ ⟨000A⟩ Of course not. ¶ ⟨000D⟩ Obedience will save you pain. ¶ You came all this way to aid Prince Ephraim, have you not? ¶ A fool's errand. Ephraim fell before the empire's might. ¶ As we speak he wastes away in a cell in Renvall, meekly awaiting his execution. ¶ ⟨000A⟩ My brother?! ¶ You lie! A pitiful worm like you could never defeat my brother! ¶ ⟨000D⟩ Bah. Protest all you like. It does not change the truth. ¶ Ephraim has lost, and it was Grado that defeated him! ¶ ⟨000A⟩ ...... ¶ ⟨000D⟩ You're not going to acquiesce, are you? Very well. ¶ Bring me the child.
#09e6 [9段] D ⟨000A0010@010200080010@0104000B0010@0163000D0010@0136000B⟩ H-help me... ¶ ⟨000A⟩ Ah! ¶ ⟨000D⟩ Look familiar? She's a citizen of your precious Renais. ¶ Now give me the bracelet! Do it, or the child dies! ¶ ⟨000A⟩ No, please... ¶ You win. But I must have your word the child will suffer no harm. ¶ ⟨0008⟩ Princess, wait. That bracelet-- ¶ ⟨000A⟩ It's not worth a child's life. ¶ Forgive me, Seth.
#09e7 [33段] D ⟨000A0010@010200080010@0104000B0010@0163000D0010@0136000D⟩ Yes...there can be no mistaking it! ¶ Next, your weapons. Take them off and hand them over. ¶ ⟨0008⟩ No. ¶ Surrendering our weapons would be tantamount to suicide. ¶ You demand too much of us. ¶ ⟨000D⟩ I see years of peace and idleness have not dulled the wits of all Renais's knights. ¶ Well then, my hostage has no more use to me, does she? Ah, such a waste. ¶ ⟨0002⟩ Wait a moment... I've just had a delicious idea. ¶ Have you heard of the giant spiders prowling about this region? ¶ They'd appreciate a nice, hot meal, wouldn't you agree? ¶ ⟨000A⟩ You can't-- ¶ ⟨000B⟩ Nooo! ¶ ⟨000B0011000D⟩ Ha ha! This will be a delight to watch! ¶ These fools will curse the day they were born to Renais! ¶ ⟨000A⟩ Why...why would you... ¶ ⟨0002⟩ How can you do such a thing? ¶ ⟨000D⟩ This is WAR! There are no rules here! In war, you can do anything! Anything! ¶ You curs of Renais have lost! Your idiotic ravings mean nothing... ¶ ⟨000A⟩ Enough. Hold your tongue. ¶ ⟨000D⟩ Wha...what?! ¶ ⟨000A⟩ I... ¶ We, the people of Renais, have long honored our allegiance with the Grado Empire. ¶ And you invaded without warning. You ravaged our land. You killed my father... ¶ Even then, I told myself I must not hate Grado or her people. ¶ If I gave in to my hate, the bond between our lands would be lost forever. ¶ I refused to hate. Instead, I lived for the day our nations would know peace again. ¶ ⟨0002⟩ But... ¶ If this is Grado's true face... ¶ If you could extinguish Renais without  pity, without remorse... ¶ ⟨0002⟩ If this is the case, then there is no room in my heart for forgiveness. ¶ ⟨000D⟩ Impudent girl! ¶ Do you expect your words to save your countrymen? They will not. ¶ Your beloved people will all die, as will you.
#09e8 [4段] D ⟨00090010@0136000B0010@0161000D0010@01630009⟩ Ha ha ha! ¶ If you must curse someone, curse your dear princess. ¶ ⟨000D⟩ Help, someone! ¶ ⟨0009⟩ Cry! Scream! HAHAHAHA!
#09e9 [3段] D ⟨00090010@015C000B0010@0161000D0010@0163000D⟩ Are we gonna get eaten? ¶ ⟨000B⟩ We're going to be fine. Someone will rescue us. ¶ ⟨0009⟩ ......
#09ea [6段] D ⟨00090010@01020009⟩ Let's move, Seth! We have to save that girl! ¶ ⟨000B0010@0104000B⟩ Peace, Your Highness. This is a trap. ¶ The whole area is covered in a thick fog. We're virtually blind. ¶ There are certain to be enemy soldiers poised to attack. ¶ ⟨0009⟩ I know, but we must hurry nevertheless. ¶ We cannot abandon those people while any hope remains.
#09eb [4段] D ⟨000D0010@010C000D⟩ Hey. It's times like these you need someone like me around to give a hand... ¶ People in my...profession...have sharp eyes. Far-off enemies? I'll spot 'em. Don't worry. ¶ ⟨0009⟩ Is that so? Well then, Colm, please... Lead the way! ¶ Let's get moving!
#09ec [3段] D ⟨000C0010@0163000C⟩ Eeek! S-s-spider... ¶ Nooooo! Go away! ¶ Please, somebody, help! HEEEEELLLLPPP!
#09ed [1段] D ⟨000C0010@0163000C⟩ N-noooooo!
#09ee [1段] D ⟨000C0010@0163000C⟩ Ah...
#09ef [2段] D ⟨00090010@01360009⟩ No! It can't be... They've made it this far?! ¶ ⟨0002⟩ Grrr... Must I do everything myself!?
#09f0 [1段] D ⟨00090010@01360009⟩ Aah... Is this...the end? No fame? No...glory--
#09f1 [8段] D ⟨000C0010@0163000A0010@0102000C⟩ ...... ¶ ⟨000A⟩ You're safe now. ¶ ⟨000C0080@000D000B⟩ Wa... Waaaaaaa! ¶ I was so scared... So very, very scared. ¶ ⟨00080010@01610008⟩ Thank you. ¶ You saved us both. ¶ If you would like, please take this... ¶ And thank you again.
#09f2 [45段] D ⟨000C0010@010200090010@01040009⟩ Your late father, King Fado... ¶ He ordered me to keep silent until the proper time arrived. ¶ However, with all that has happened, with Emperor Vigarde's actions... ¶ I feel it imperative that I tell you everything, Princess Eirika. ¶ Are you ready to hear the secret of the bracelet you wear? ¶ ⟨000C⟩ I am... ¶ ⟨0009⟩ As you know, Princess... ¶ Renais houses one of the legendary Sacred Stones. ¶ ⟨000C⟩ Of course. It's in the temple. It's supposed to be a ward against evil. ¶ ⟨0009⟩ Yes, the true stone is. But the stone in the temple is nothing but a forgery. ¶ The real Sacred Stone of Renais lies beneath the royal castle. ¶ Guarding it is a powerful seal, an infinitely complex lock of sorts. ¶ ⟨000C⟩ What? ¶ Is this true? ¶ ⟨0009⟩ Yes. King Fado confided in me himself. ¶ The Sacred Stones banished evil long ago and possess powers beyond our ken. ¶ The ancient kings of Renais felt it prudent to seal ours away. ¶ They feared its power could be misused. They thought to remove the temptation. ¶ The keys to break the seal were hidden, too... Forged into bracelets... ¶ ...The very ones that you and your brother, Prince Ephraim, wear. ¶ ⟨000C⟩ Our bracelets? ¶ How could Father keep this a secret from me for so long? ¶ ⟨0009⟩ They must know nothing of the bracelets. Tell them only if some great peril strikes. ¶ These were King Fado's exact orders. ¶ Prince Ephraim knows nothing of the bracelets' secret, either. ¶ The king told me this out of fear that something might happen to him. ¶ So that, when the time came, the two of you would learn the truth. ¶ ⟨000C⟩ The bracelets have such meaning... ¶ ⟨0009⟩ Yes. And we are the only living souls who know the secret of the Stone of Renais. ¶ At least, that's what I was given to believe. And yet... ¶ ⟨0080@0004000C⟩ Yet the Grado army has made it clear that they want me only for my bracelet. ¶ ⟨0009⟩ Yes, quite clear at that... ¶ I don't know how, but Emperor Vigarde must have learned the secret somehow. ¶ And now, his troops pursue the bracelet, and we are no closer to knowing his motives. ¶ ⟨000C⟩ He would use the bracelets to unlock the Sacred Stone and destroy it in secret... ¶ ⟨0009⟩ Perhaps. ¶ ⟨000C⟩ Which means that my brother... and his bracelet... ¶ ⟨0009⟩ If he's been captured, they may have the bracelet already, and he may be-- ¶ ⟨000C⟩ Ephraim... ¶ ⟨0009⟩ Princess, we must take Novala's words to be true. We must hurry to Prince Ephraim. ¶ The enemy soldiers who fled the battle will have reported our location by now. ¶ If the prince is being held prisoner at Renvall... ¶ I fear they might execute him once they learn of our approach. ¶ ⟨000C⟩ You're right. We've no time to waste. ¶ We must hurry to Renvall! Let's go rescue my brother!
