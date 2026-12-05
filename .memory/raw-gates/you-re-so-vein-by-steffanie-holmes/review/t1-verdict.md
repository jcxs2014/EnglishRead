# T1 自检 · you-re-so-vein-by-steffanie-holmes

**抽样章（读之前写定，非读完再挑）：ch00、ch05、ch10、ch15、ch20、ch25、ch30、ch36、ch41、ch46、ch51、ch56、ch61** ——62 章 → >40 章档 = 1/5 → 61/12≈5.1，等距落位 0-5-10-15-20-25-30-36-41-46-51-56-61；首章 ch00 与末章 ch61 必含。

## 1. 抽样章素读清单复验（suread 重跑，--check）
13/13 章 rc=0，锚点全命中：ch00 8 · ch05 8 · ch10 9 · ch15 8 · ch20 8 · ch25 8 · ch30 7 · ch36 8 · ch41 8 · ch46 8 · ch51 8 · ch56 8 · ch61 8。抽 2–3 条事实回源（ch25 Isabelle 产房、ch41 Angeline 记载、ch51 藤蔓断落、ch56 Irene 许可信）均与 text/ 逐字一致。

## 2. 总览三篇全篇人判
- 概述 19 引 / 金句 27 条 / 节点 26 引：overview quotes 71/71 ✅、labels 75/75 ✅、full 查无 0、H1 三篇语义对齐、lint 0/0。
- 中文叙述断言逐条回 text/ 核过：Komal 32 岁/RAF（ch50）、Papa=Chirag 癌症复发（ch00）、Augustin 代理市长（ch01）、Hannah=Dante×Isabelle 生女、Augustin 养父（ch47）、Kael 杀 John/Dulcina/Isabelle（ch48/55）、Kael 被旋翼斩首（ch48）、取消资格=居民数据（ch45/46）、Reggie 当选（ch59）、八周搜救（ch60）。修正 3 处：ch59 求婚地「母亲留下的林地」→「村界属于他的林地」（ch59 原文：地是 Komal 母亲替他找的）；概述删「Winston 刺猬随 Reggie 当选」（ch60 只写 Rob 松鼠）；Hannah 弧光删「婚礼筹备会跑来跑去」（无支撑）。
- 金句修正 3 处绝对断言：㉑「第一次说出口」→「说得最完整的一次」（ch37 已有近表白）；㉔「第一次被直说」→「在这里被一句话说白」；㉕「第一次把自己算进家」→「一次具体想象」；⑯上下文「他母亲的花园」→「小屋后的林间花园」（ch42 花园由 Augustin/Hannah 打理，非 Dulcina 的宫廷花园）。

## 3. assertion_scan 六类人读（t1-candidates.txt 637 行）
- ① 相对章号 14 行全读：均为「上一章/下一章」指认，回被指章核对成立。
- ② 绝对断言 78 行全读：「第一次」类多为章内评析；修正 3 处越权（金句㉑/㉔/㉕，见上）。
- ③ 年龄数字 296 行全读：见下「可数断言」12 条，全部当场数词修正。
- ⑥ 场景方位 18 行全读：ch28「血缘」=凶手与 Conclave 来人共血，原文支持；无方位错。
- ④ 亲属身份 146 行全读（T2）：Isabelle=「妹妹」有 ch38/ch47 原文（sister）支持；Hannah 生父 Dante、养父 Augustin 一致。
- ⑤ 方向施受 76 行全读（T2）：未发现施受颠倒。

## 4. 查出并修正的阻断型（12 条可数/无据 + 3 条绝对断言 + 3 条总览）
1. ch47 导航「二十年的账」→「旧账」｜原文无任何 20 年数字（Augustin 150 岁，旧怨远不止 20 年）。
2. ch48「只有九个词」→「只有七个词」｜"Kael’s head falls neatly from his shoulders."（7 词）。
3. ch51「只有六个词」→「只有七个词」｜"Augustin drops into the churning waters below."（7 词）。
4. ch44「判断句只有三个词」→「两个词」｜"She’s Dhampir."（2 词）。
5. ch44「后两句各五六个词」→「分别三个和五个词」｜"This changes everything."(3) / "I’ve made a terrible mistake."(5)。
6. ch12「最后三个词」→「最后几个词」｜stiff、awkward、quietly delighted 共 4 词。
7. ch14「末句只有三个词」→「又短又干脆」｜"No, I’m not marrying him."（5 词）。
8. ch40「十二个词」→「两句话里」｜"Where I come from, magic isn’t hope. It’s a weapon."（10 词）。
9. ch47「第二句只有三个词」→「最后两个短句各只有两个词」｜"Isabelle’s child. My child."（各 2 词）。
10. ch59「最后五个词」→「最后三个词」｜"We convinced them."（3 词）。
11. ch59 导航「三个人同时说 Yes」→「Komal 与 Hannah 一起说」｜原文 we 指母女二人。
12. ch41「三个词独立成句」→「两个词」｜"To run."（2 词）；ch09「四个词」→「五个词」｜"all three of them died"（5 词）；ch21「五个词」→「三个词」｜"Or anything else."（3 词）。
13. ch57 导航「由高阶祭司监护——他自告奋勇」/「由他监护」→「由一位高阶祭司监护」｜原文只说 monitored by a high-ranking priest，无自告奋勇。
14. 总览 3 处事实/绝对断言（见 §2）。

**缺陷密度：抽样 13 章内阻断 2 条（0.15，ch41/ch51 词数）；全量扫描（③④⑤ 全读）共查出并修正 17 条 ⇒ 触发 T2 并完成。修后 chapter.sh/gate.sh/overview 四检全复绿。**

## 5. 读过的候选行
①14 + ②78 + ③296 + ⑥18（T1 全读）；④146 + ⑤76（T2 全读）；合计 628 行 / 64 文件（重扫后 637 行）。总览三篇 3 文件全篇人读。
