# 4-verdict.md · ch06《campaign posters and a village app》

审查方：T3 深审（本会话执行，用户指定）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch06_chapter_6_komal.txt`｜受审：`ch06 campaign posters and a village app.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 10/10（段 10，查无 0） |
| 对应 | 10/10（R4 逐块核，见下） |
| 形态 | 10 块（本书建议 7–12，硬限 2–15）；H1/导航 5 项/四子项齐全 |
| 断言 | 共核 8 条：相符 7 / 提示 1 / 阻断 1（已修） / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 三名受害者只交代两名，Alyra 与「凶手可能在庄园内部」的推断全章缺失 | `text/ch06:237` “Our third victim is Alyra, husked to death on Sanctus Estate…”；md 原句 6 止于 “Sanctus Estate.” | 漏关键线索；已新增原句 7 完整引用 | **阻断（已修）** |
| V2 | 海报的 Gazette 指控、选举「不到三周」未进 md | `text/ch06:180` 一带；md 导航未提 | 次要细节，未选入引语块，不影响章节成立 | 提示（不修） |
| V3 | 「三十二岁还没丈夫」 | `text/ch06` 母亲留言；md 情感弧线 | 数字相符 | 相符 |
| V4 | 7:15 到场 | `text/ch06:1` “quarter past seven”；md 原句 1 | 相符 | 相符 |

## 三、R4 逐块对应（10/10）

逐块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写 + 施事三问」：原句 1–10 全部对应；无施事颠倒、无跨章指认、无引语外事实。新增原句 7 的施事链：Mina 说 → Alyra 被杀 → 凶手可能住庄园/有权限 → 反例 John Astor 与 Celeste，均在本块引语内。

## 四、机器层

`chapter.sh --json`：rc=0，verdict ok；quote_long 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数 10 在建议区间。

## 五、已核实为正确

以下写法读起来像错、回原文核对后成立，**不得以「读着不对」为由改动**：

- 「Sorry, sorry」全大写与 `text/ch06:1` 的 “SORRY, SORRY” 一致；中文「七点一刻」对应 “quarter past seven”，非「七点十五」误译。
- 「used to work at Sanctus Estate」的 `used to`（过去）在中文「过去都在…干过活」中保留，未被改成现在时。
- 「three victims」的数目在原文与 md 均为 3；修复前的问题是第三名未展开，不是数目错。
- 「Thor’s hammer of jealousy」为原文比喻，中文「嫉妒这把雷神之锤」未改写喻体。
