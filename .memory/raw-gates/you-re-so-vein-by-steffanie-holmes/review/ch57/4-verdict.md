# 4-verdict.md · ch57《we can be a family》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch57_chapter_57_komal.txt`｜受审：`ch57 we can be a family.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 5/5（段 5，查无 0；「And we can be a family.」为短引语，人工 grep 命中） |
| 对应 | 5/5 |
| 形态 | 5 块（本章 1,500+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 5 条：相符 4 / 提示 0 / 阻断 0 / 跳过 1（R1 误读） |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 醒来牙疼、饥饿，连喝血 | `text/ch57` 原句 1 与中段；md 原句 1 | 相符 | 相符 |
| V2 | Hannah 拥抱父亲时石地开花 | `text/ch57` 中段；md 概括 | 相符 | 相符 |
| V3 | 祭司同意 Hannah 活下去、须由高阶祭司监视 | `text/ch57:39`；md 概括 | 条件正确，未指名 Dante | 相符 |
| V4 | 「她不是怪物」与「我们可以成为一家人」 | `text/ch57` 原句 4–5；md 原句 4–5 | 相符 | 相符 |
| V5 | R1 称 Dante 请缨监护 | `text/ch57` 全文无 “volunteer/请缨” 句 | R1 凭推断添加；md 未写，正确 | 跳过（R1 误读） |

## 三、R4 逐块对应（5/5）

逐块核：原句 1 的三重体感、原句 2 的摸獠牙、原句 3 的祭司工序、原句 4 的「存在/不是怪物」、原句 5 的「we can be a family」，全部与中文理解/关键词/为什么对应。施事：Komal 醒来/喝血/抱孩子，Hannah 花开/报喜，Dante 宣布裁决，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- 原文只写 “monitored closely by a high-ranking priest”，没有 Dante 自告奋勇；md 未写 Dante 监护，**T1 的修正成立**，不得回改。
- “They acknowledge that she exists and that she is no monster” 译「他们承认她存在，也承认她不是怪物」，两个 that 从句均保留。
- “And we can be a family” 译「而我们可以成为一家人」，we 包含 Komal 自己。
- “I’m not locked in a cell anymore” 译「我不再被关在牢房里了」，说话人是 Hannah。
