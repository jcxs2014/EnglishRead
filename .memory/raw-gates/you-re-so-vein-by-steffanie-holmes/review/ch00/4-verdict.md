# 4-verdict.md · ch00《argleton gazette and a defaced poster》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch00_front_matter_gazette_articles_and_poster.txt`｜受审：`ch00 argleton gazette and a defaced poster.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 2/2（段 2，查无 0） |
| 对应 | 2/2 |
| 形态 | 2 块（装置页，硬限 2–15） |
| 断言 | 共核 6 条：相符 6 / 提示 1 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Chirag Ahuja 因癌症复发退选，妻子 Diya 做主 | `text/ch00` 原句 1；md 原句 1 | 相符 | 相符 |
| V2 | Augustin 已任议员十年 | `text/ch00` 原句 2；md 原句 2 | 数字相符 | 相符 |
| V3 | 政纲：可依赖性/稳健财政/反对深夜巴士 | `text/ch00` 中段；md 概括 | 相符 | 相符 |
| V4 | 海报末行点名 Komal 别再动海报 | `text/ch00` 末段；md 概括 | 相符 | 相符 |
| V5 | 康乃馨品种未进 md | `text/ch00` 中段 | 细节 | 提示（不修） |

## 三、R4 逐块对应（2/2）

逐块核：原句 1 的退选声明（妻子做主）、原句 2 的十年议员与「毫无个性」，与中文理解/关键词/为什么一一对应；装置页无施事链。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “my wife, Diya, has decided” 译「我妻子 Diya 决定的」，决定者正确，未写成 Chirag 自己。
- “for the last ten years” 译「过去十年」，年数与原文一致。
- “utterly without personality dedicated to…” 原文无逗号，中文照译「毫无个性，致力于……」，未擅自补成两句。
- “Komal Ahuja, will you kindly STOP messing with my posters?” 译「Komal Ahuja，能不能别再乱动我的海报？」点名对象正确。
