# ch26 R3 对账 / R4 逐块

- 语料：`text/ch26_sunday_16th_february_2025_at_a_loose_end.txt`（71,731 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] 本章 15 块已达本书上限（2–15）。R1 fact 4 中 READ ALOUD 报 ISBN `978-1-64129-669-4` 的具体场景、3 月 21 日 Adler 打字机段落内容、停车场 Hades 索要手稿、Burger King 会面细节、Bobby Ewing 式结尾讨论等只在导航/总结概括，未单独成块；15 块覆盖主线（写作停滞/Mum/隧道自救/being read/WordEngine/品牌收购/Hades 现身/虚构化日记）。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - Q6 `Without them` 指 Readers → text/ch26 21036 附近原文前句 `“Readers. They’re the ones who really do all the magic.”`，分析补出「读者诠释文字…」属引号外前文，不算移花接木。
  - Q7 母亲 96 年人生/2023 年 10 月、每星期三走五年（text/ch26）一致。

## R4 逐块（15 块）

- Q1–Q15 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 writer dies twice / SofG III（text/ch26）一致。
- Q5 `abrupt non-continuation` / Ashley 蓝外星人（text/ch26）一致。
- Q9 2027/2054/2123 Mars 多声（text/ch26）一致。
- Q10 WordEngine3.2/third Shades of Grey（text/ch26）一致。
- Q12 Crimean War/Denmark/mammoths/dodos（text/ch26）一致。
- Q14 fictionalised rendition / version of your journals（text/ch26）一致。
- Q15 crazy ride / third most evil man / valueless slop（text/ch26）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch26 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch26 片段全命中
