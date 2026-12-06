# T1 自检 · beneath-the-hazel-tree-by-c-c-wood

抽样：ch01 / ch05 / ch10 / ch14 / ch19 / ch23 / ch27（27 章 → 按 1/4 取 7 章，首末必含、其余等距；抽样号先定后读）
机器层：gate EXIT=0（总览 58/58、inline 逐字 728、⑰ 193 块前缀齐、⑱ 0 阻断、㉒ 章号 +0）

## 缺陷与修复（位置 / 改前 / 改后 / 原文依据）

1. ch12 块序 | 原句 6「If you feel frightened…」在原句 7「I promise…not tonight」之前 | 互换并重编号 | text/ch12:210（I promise）在 216（If you feel frightened）之前
2. ch18 块序 | 原句 5（嫉妒/欣赏）在原句 6（Let us take care of you）之前 | 互换并重编号 | text/ch18:102（Ewan 句）在 105（Cael 内心句）之前
3. ch12 关键词 | clinging to his wrists（不在本块引语） | clinging to them | ch12 引语原文 "clinging to them"
4. ch17 关键词 | no one around（不在本块引语） | empty | ch17 引语原文 "The tables nearby were empty"
5. ch01 占位标注 | 「冷待补上」误命中「待补」 | 「冷淡补上」 | structure.py audit 报 ch01 第 28 行；原意「冷淡补上一半」
6. ch27 导航 | 「三色花环」 | 「花环」 | text/ch27 仅 "a flower garland"，无「三色」
7. 00_概述 走廊场景 | 写成「在舞会上…被两个继兄堵在走廊里」 | 拆为「舞会散场后，她在自家走廊里被 Ewan 捂住嘴拖进房间」 | text/ch11:73-76（家中走廊）
8. 00_概述 开头 | 「她唯一确定的未来，是继母死后被 Cael 赶出去」 | 改为两问句（会赶我走吗/能去哪儿） | text/ch01:93（Would Cael… have me removed?）
9. 00_概述 相撞 | 「他早已挑中她」 | 「他当场看中她，并安排了一场『相撞』」 | text/ch02:141（caught sight of her… made sure they literally walked right into each other）
10. 绝对化措辞收紧 | ch03「全书第一次写身体先于理智」/ch12「第一次完整协商」/ch21「第一次求人」/ch23「前面十四章」 | 分别改为「第一次写声音让身体起反应」/「最完整的一次」/「第一次用恳求的语气」/「前面二十几章」 | text/ch01:141（heat rushed，早期已有脸红）；ch07:232（Cael 已问 Will you let me）；ch08:132（Please place it here）
11. 00_情感节点 节点 2 | 「门外的 Cael 听着，指甲掐进掌心」 | 拆为「转身时掐掌；她走后回书房隔墙听哭」 | text/ch04:48（掐掌）与 54（书房听哭）非同一动作

## 已核未改（抽样章）

- ch01 二十四岁/生母四岁去世/父亲八年前去世/房子归继母/Cael 是大继兄：text/ch01:51,81,93 全部命中
- ch05 十天后/三夜流程/六年前节庆/再往前两年公主死于马车事故：text/ch05:84,102,108 命中
- ch10 锁门/她不会选/嫉妒的是「第一个」/两人都配不上：text/ch10:81,93,96,159 命中
- ch14 堆活动机/雇夜班护士/王子杀未婚妻（复数）/双面间谍：text/ch14:69,87,96,186 命中
- ch19 Ewan 首次说「I love you」：grep 全书仅 text/ch19:258（ch02 为对父母说）
- ch23 迷药/暗门/拒演恐惧/破门：text/ch23:75,84,190,199 命中
- ch27 母亲白裙/父母拱门/唯一外客新国王/Felicity 祝福：text/ch27:102,105,123,210 命中

## 候选行

assertion_scan.py 输出 460 行（①58/②140/③162/④62/⑤20/⑥4）；①②③⑥ 全量读，④⑤ 各抽 20 行，共 404 行；另 grep 复核「第一次/唯一/从未」全库 60+ 命中。README 不写「已通过审查」——本件为**同会话自检**。

T3 深审未做（待用户发起）。
