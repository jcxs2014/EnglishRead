# ch34 · R3 对账（漏 / 编 / 错）

- 对账基准：`1-suread.json`（独立子代理素读，只读 text/ch34，8 条事实）＋ 本章 md（`ch34 their eyes met.md`）＋ `text/ch34_chapter_34_nicole.txt`
- 逐字底稿：`2-machine.json`（R2 第二实现，verdict=ok；4 块 / 4 片段 / segment_miss=0 / struct_bad=0）

## 单子一：漏（素读有、md 无）

| R1 事实 | 判定 | 落点 |
|---|---|---|
| 1 抵达 Dotty’s | 非漏 | 导航 |
| 2 Serene 打趣没有直男 | 非漏 | 导航 |
| 3 珠宝商太太被 tai-tais 抵制 | 非漏 | 导航 |
| 4 “你是谁”女子、区域主管管两国 | 非漏 | 导航 |
| 5 整形医生被起诉 | 非漏 | 导航 |
| 6 Candy Fong 入场 | 非漏 | 导航 + 原句 2 |
| 7 丈夫偷 Birkin 给情妇、离婚 | 非漏 | 导航 |
| 8 镜像女人 | 非漏 | 原句 3、4 |

## 单子二：编（md 有、原文无）

| md 位置 | 断言 | 判定 | 依据 |
|---|---|---|---|
| 原句 4 分析 | 「连续的短句模拟眩晕的节奏」 | 非编 | text/ch34:88 “Nicole felt dizzy… Not similar. Exactly.” 的文体解读 |

## 单子三：错（两边都有但不一致）

| 位置 | md 写法 | 原文 | 判定 |
|---|---|---|---|
| 原句 4 分析 | 「他抬头」（指代错，应为她） | text/ch34:88 “The woman looked up at that precise moment.” | 阻断（施事/指代错）→ 已修为「她抬头」 |

## 本章结论

- 漏：0 条阻断
- 编：0 条
- 错：1 条阻断（已修）
- 本章阻断合计：**1**（已修）；提示 0 条
