# 4-verdict.md · ch60《the historically inaccurate heritage festival day》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch60_chapter_60_komal.txt`｜受审：`ch60 the historically inaccurate heritage festival day.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 5/5（段 5，查无 0） |
| 对应 | 5/5 |
| 形态 | 5 块（本章 3,000+ 词，建议区间下限附近；硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Reggie 首次议会把议员换成动物 | `text/ch60` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | Komal 被降为助理、上司是松鼠 Rob | `text/ch60` 中段；md 概括 | 职位与上司正确 | 相符 |
| V3 | Mamma 推 Papa 的轮椅穿过摊位 | `text/ch60` 原句 2；md 原句 2 | 推轮椅的人是 Mamma | 相符 |
| V4 | Beth 为旧事道歉，Komal 说「怕失去就抓太紧」 | `text/ch60` 原句 3–4；md 原句 3–4 | 说话人与对象正确 | 相符 |
| V5 | 送往搜救课程、八周 | `text/ch60` 原句 5；md 原句 5 | 八周与目的地正确 | 相符 |
| V6 | 末句「又出了一桩谋杀」 | `text/ch60` 末段；md 概括 | 相符 | 相符 |

## 三、R4 逐块对应（5/5）

逐块核：原句 1 的换动物议员、原句 2 的 Mamma 推轮椅、原句 3 的「抓太紧」、原句 4 的「恐惧是没给出去的爱」、原句 5 的八周送行，全部与中文理解/关键词/为什么对应。施事：Reggie 换议员，Mamma 推 Papa，Beth 道歉，Augustin 送行，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Mamma wheels Papa in his chair” 译「Mamma 推着 Papa 的轮椅」，推的人是 Mamma，不是 Komal。
- “those eight long weeks” 译「那八周可长了」，数字与 long 的情绪词保留。
- “I’ve been demoted to assistant tourism chair, underneath the squirrel named Rob” 译「被降为副主席、上司是松鼠 Rob」，职位方向正确。
- “There’s been another murder” 译「又出了一桩谋杀」，未点名受害者（原文也未点名）。
