# ch19 R3 对账 / R4 逐块

- 语料：`text/ch19_chapter_16_roger_thatt.txt`（11,485 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）；`structure.py order` 0 缺陷

## R3 三张单子

### 漏（素读有、md 无）
- [阻断·已修] R1 fact 5/6/7（广场集会：Stricknene 与 Stuffed Shirts、Wexler/Barton 观察、Lydia 谈文化战争、Jolly Hilly 与 Gregory Chance 辩论、一万多人烛火游行、20p Freddo）在第二章后半占重要篇幅，原 md 8 块精读无一引用（仅导航/一句话总结提到），属关键场景缺失。已在原句 7 与旧原句 8 之间新增原句 8（Hilly 称 Baconians “正派”但承认“动武倾向”、Authorship Question 交换、万人烛火游行），旧原句 8 顺延为原句 9（块数 8→9）。
- [提示·不修] R1 fact 5 的 Stricknene/Stuffed Shirts 与 Wexler/Barton 观察、R1 fact 6 的 Lydia 文化战争发言仍未单独成块，现由导航概括；取舍。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] 导航「把 **fears** 定在」中英混杂，改为「把恐惧定在」。

## R4 逐块（9 块，含新增）

- Q1–Q7 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 Flashback alarm bells / trajectory out of my hands / narrative unravelling（text/ch19 开头）一致。
- Q4 给 Landen 编 hit-and-run 冷案（text/ch19 3216 附近）一致。
- Q5 freeze-frame、拇指等长、眉毛古怪（text/ch19 Q5 段）一致。
- Q6 Lola Vavoom multi-storey car park 考题（text/ch19 4571 附近）一致。
- Q7 枝叶避让、椅漆剥落 untreated wood（text/ch19 Q7 段）一致。
- Q8（新增）Hilly 原文引语逐字，中文对应；Q9 原句 8 结尾 Freddo 20p 与 No one was laughing now 一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch19 md>"` → rc=0
- `python3 scripts/structure.py order "<book>"` → 410 块 0 缺陷
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch19 片段全命中
