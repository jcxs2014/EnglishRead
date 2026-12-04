抽样章：ch01、ch05、ch10、ch14、ch19、ch23、ch28、ch32（32 章 × 1/4 = 8；首末必含；间隔 4/5 章等距）

# T1 自检 · The Vanished Sister

> 同会话自检（写作方自检），不构成「审查通过」。T3 深审未做（待用户发起）。

## 一、机器层终态

- `gate.sh` EXIT=0（0 条阻断型；⚠️/❓ 不阻塞）。
- `overview.py quotes`：金句 30/30、情感节点 18/18，合计 50/50 可核实；H1 三篇均与文件名语义一致。
- 逐章 `chapter.sh`：32/32 rc=0；最新批次后整书 gate 复跑仍 0。
- `check_vocab` FAIL 0（修过 5 处词头/例句：disgorge→disgorging、rectify→rectified、waylay→waylaid、porte cochere 例句、sizzle→sizzling）。

## 二、抽样章复核（8 章）

- ch01：1866、Penelope、公爵、两长子逼出"不婚承诺"、祖父葬礼后十四年、Cousin Gordon 遗孤方案，均回 `text/ch01_prologue.txt` 命中。
- ch05：High Burrow 建于 1561、Rebecca 丧夫十个月、Carstairs 两次拒授专利状、五点一刻从崖上归来，均命中。
- ch10：字条"you will never see me again"、Taunton 首班车、三道 What-if 时间线，均命中。
- ch14：三颗红痣/等边三角形、十日期限、七天过去，均命中。
- ch19：Miss Amadea Fairfax 登记、三拨客人、Church Stretton、指南核查员身份，均命中。
- ch23：Lady Vardon 在百慕大、Arbuthnot、Rutherford 生父信、Rebecca 身世"仍悬着"（见下修），均命中。
- ch28：Gables 近二十年、衬裙几何密码、Justina 中枪、Everett 逃跑被拦，均命中。
- ch32：阿托品自尽、解除限嗣、Livia 求婚、Penelope 早已知情，均命中。

## 三、发现与整改（2 处事实精度 + 1 处错字）

1. ch14 导航/总结/一句话："信在第七天消失" → "七天后"（原文 Seven days passed. The next morning...，是第八天早晨发现）。
2. ch23 一句话："Rebecca 那句 half siblings 也被证实" → "仍悬着：她被告知……但 Everett 否认"（本章只证实 Chester 的生父；Rebecca 身世到 ch31 才由 Mrs. Watson 确认）。
3. ch23 读者提示错字："Whytehill" → "Whitehill"。
（改后两章 chapter.sh 均 rc=0；均非阻断级，属事实精度修正。）

## 四、总览三篇人判

- 概述：6 段梗概 + 3 主题 + 7 人物段；逐条回 text 核对身份/亲属/死因/数字；"二十多年""十四年""三周""1855/1857"与 text 一致。
- 金句：30 条，全部取自已过门禁的章节块；`Counter` 去重后仍 30 条（无同句重复）；逐条 speaker/场景回本章正文核过。
- 情感节点：10 个节点、18 条引语；去重 18/18；节点顺序与主线时间线一致。

## 五、assertion_scan 六类预筛

- ①相对章号 37 行：全读。多为"下一章/上一章"的读者提示，落点与相邻章内容一致，未发现指错章。
- ②绝对断言 67 行：全读。未发现"唯一/第一次/最"类无据断言。
- ③年龄数字 220 行：全读。四十八/五十七、四十、二十五、二十三、十个月、三周等均回 text 命中。
- ⑥场景方位 16 行：全读。High Burrow/Villa Inglese/Warthorpe/St. John's Wood 方位与 text 一致。
- ④亲属身份：读前 20 行；⑤方向施受：读前 20 行。命中处均与本章原文一致。

## 六、结论与产物

- 阻断 0；事实精度修正 2、错字 1，均已改并复绿。
- 未触发 T2（<3 条阻断，且无同一成因跨 2 章）。
- 产物：本文件 / `t1-candidates.txt`（assertion_scan 原始输出，651 行）/ 台账一行（审查方＝自检）。
