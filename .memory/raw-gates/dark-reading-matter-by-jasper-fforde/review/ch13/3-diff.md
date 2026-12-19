# ch13 R3 对账 / R4 逐块

- 语料：`text/ch13_chapter_9_the_wingco.txt`（21,836 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 2 的《麦克白》Burnham Wood 被烧、fact 5 的 Broad Hinton 垃圾场识别、fact 8 的 Doctor T. J. Eckleburg 段落尝试等细节只在导航/总结概括；主线（Cornball、文本异变、监控两帧、Wingco 崩塌与 Lancaster/DRM）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] 导航「在电视上大爆 Goliath 内幕」：原文只写 `the lunchtime news`（text/ch13 737 附近），未指明电视；已改为「在午间新闻里大爆」。
- [提示·已修] 导航「受托潜入 BookWorld 时却因…崩塌」易读成他已领命；原文是 Thursday 请求他潜入，他答 `Not on this mission` 并说要去 DRM（text/ch13 18307 前、Q7）；已改为「Thursday 请他潜入 BookWorld 时，他却因…崩塌」。

## R4 逐块（10 块）

- Q1–Q10 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q4 camera twelve、two low-resolution frames、striped blazer and boater（text/ch13 对应段）一致。
- Q5 Wingco 童年 8–16 空白、无心跳、自知虚构（text/ch13 10520 附近）一致。
- Q6 崩塌如稻草人抽杆、腿/手臂脱落、wet and mushy musty（text/ch13 12138 附近）一致。
- Q8 引擎/三十六年/Stevenage/Snuffy（text/ch13 16616 附近）一致；Q9 引言说话人为 Jammy（text/ch13 18307 附近 `she said`，上下文指 Jammy），归属正确。
- Q10 「Lost, literally, in a good book」双关还原准确。

## 机器层复跑
- `bash scripts/chapter.sh "<ch13 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch13 片段全命中
