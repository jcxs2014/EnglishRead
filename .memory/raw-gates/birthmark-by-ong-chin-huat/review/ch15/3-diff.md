# ch15 · R3 对账（漏 / 编 / 错）

- 对账基准：`1-suread.json`（独立子代理素读，只读 text/ch15，7 条事实）＋ 本章 md（`ch15 only three thousand.md`）＋ `text/ch15_chapter_15_li_yen.txt`
- 逐字底稿：`2-machine.json`（R2 第二实现，verdict=ok；3 块 / 3 片段 / segment_miss=0 / struct_bad=0）

## 单子一：漏（素读有、md 无）

| R1 事实 | 判定 | 落点 |
|---|---|---|
| 1 坐 MRT 进城 | 非漏 | 导航 |
| 2 走进 M Store | 非漏 | 导航 |
| 3 “才 3,000” | 非漏 | 原句 2 |
| 4 换算成几个月卖菜钱 | 非漏 | 原句 2 |
| 5 买 Daiso 笔记本 | 非漏 | 导航 |
| 6 财富值得研究 | 非漏 | 导航 |
| 7 笔记本夹在腋下回家 | 非漏 | 原句 3 邻域 |

## 单子二：编（md 有、原文无）

| md 位置 | 断言 | 判定 | 依据 |
|---|---|---|---|
| 原句 1 分析 | 「laughter bouncing 说明快乐属于别人」 | 非编 | text/ch15:10 “their laughter bouncing lightly off marble floors.” |

## 单子三：错（两边都有但不一致）

| 位置 | md 写法 | 原文 | 判定 |
|---|---|---|---|
| — | — | — | 无 |

## 本章结论

- 漏：0 条阻断
- 编：0 条
- 错：0 条
- 本章阻断合计：**0**；提示 0 条
