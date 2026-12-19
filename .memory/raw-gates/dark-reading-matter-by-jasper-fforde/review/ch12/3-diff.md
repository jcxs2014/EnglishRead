# ch12 R3 对账 / R4 逐块

- 语料：`text/ch12_chapter_8_norman_johnson.txt`（9,397 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 2/4/5/7/8 中 Jonesy 姓名 Bronwen Jones、Schtumpershrek 全称、Zhark 系列被 Muses 追溯绝版（half an hour）、Jurisfiction 被 defunded、894 号 Danvers、后备箱救出 Lucy、Stig 定性 Chimera 等只在导航/一句话总结概括；7 块精读取舍未展开。主线（Danvers 拦车→Jonesy 救→Minotaur 碎肉→规则变更→变回文字）已覆盖。

### 编（md 有、原文无）
- 无。Q1「题记引用 Commander Bradshaw 的书」→ text/ch12 开头署名 `—Commander Bradshaw, My Life in Jurisfiction and How to Stalk a Hippo`，成立。

### 错（两边都有但不一致）
- 无。
  - Q1「似曾相识」→ text/ch12 `I’m getting a heavy sense of déjà vu`，nav 用「似曾相识」成立。
  - Q5「£9 a Lb 精瘦肉末」→ text/ch12 对应句逐字一致。

## R4 逐块（7 块）

- Q1–Q7 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 Danvers 从驾驶座飞出、穿门撞墙（text/ch12 2 块）一致。
- Q3 Welsh accent / Follow me if you want to live（text/ch12）一致。
- Q4 Minotaur 风衣软呢帽 / 后颈 read their way in（text/ch12）一致。
- Q5 Jonesy 十英尺开火、肉铺价签比喻（text/ch12）一致。
- Q6 Fixed Narrative Defeat Destiny / play for keeps（text/ch12）一致。
- Q7 Spike 低声问、牛头人缓慢变回文字（text/ch12）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch12 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch12 片段全命中
