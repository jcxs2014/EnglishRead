抽样章（先定后读）：ch01, ch06, ch11, ch16, ch20, ch24（6/24，1/4；首末必含；等距覆盖开端/据点闯入/社区初遇/失踪后关系裂缝/暴力高潮/尾声）
# T1 自检结论 — dead-batteries-by-kate-maupin

- 日期：2026-12-26
- 审查方：自检（同会话，写作/收口 agent）
- 档位：T1（默认）
- 范围：`notes/books/novels/dead-batteries-by-kate-maupin/`（24 章 + 3 篇总览）

## 机器层（先跑）
- `bash scripts/gate.sh "notes/books/novels/dead-batteries-by-kate-maupin"` → EXIT=0，`══ 正门结论：0 条阻断型（⚠️/❓ 不阻塞；退出码 0）══`。提示仅：⑫ anchor 松散关键词 7（ch22 only），⑳ 引语偏长 ch23 2 块/ch24 1 块（不阻塞），㉑ 总览轻量体检 0 阻断 0 提示。
- `python3 scripts/structure.py order "notes/books/novels/dead-batteries-by-kate-maupin"` → `=== 章内块序：24 个 md / 161 块，顺序或编号缺陷 0 章 ／ 不可判定 5 章 ===`（不可判定：ch02,ch06,ch09,ch20,ch24；5/24=20.8%，**>20%，不得宣称“块序已全核”**；已人工抽查不可判定章引语首句在 text 中顺序未见倒置，且无缺陷章）。
- `python3 scripts/overview.py lint ...` → `总览轻量体检：3 篇 · 阻断 0 · 提示 0`。
- `python3 scripts/overview.py quotes ... <epub>` → `53/53 可核实（100%）；完全干净文件 3/3；已核覆盖 3/3 篇`。
- `python3 scripts/overview.py full ... <epub>` → `A 整串：命中 62 ｜ 🔶 拼接 0 ｜ ⚪ 省略号图式 0 ｜ ❌ 查无 0`；章节标签对 62；覆盖 24/24 章（含本次补入 ch05 引语后无未覆盖章）。
- `python3 scripts/assertion_scan.py "notes/books/novels/dead-batteries-by-kate-maupin"` → 候选：①相对章号 15 行，②绝对断言 17 行，③年龄/数字 26 行，④⑤⑥ 无命中（已保存 `.memory/raw-gates/dead-batteries-by-kate-maupin/review/t1-candidates.txt`）。

## 人判（T1）
- 总览三篇全篇人判：`00_概述.md` / `00_情感节点.md` / `00_金句精选.md` 逐段核对情节归属与引语来源；修复 2 处非逐字引语（ch06 “upstairs windows...”→实际 text “upstairs window.”；ch13 “reward for his answer that I reward him”→实际 “reciprocation, my stomach churns”），修复 6 处段内拼接引语（改为 text 中可连续命中的原句），补入 ch05 覆盖引语消除覆盖缺口，清理金句说明行内英文引语提示。修复后 quotes/full/lint 全绿。
- 抽样章人判（先读 text 核心事实，再对照 md 导航/总结/关键块）：
  - ch01 prologue：仅一句 “The End.”，md 对应准确。
  - ch06 chapter three：Bird 逼近 Davis、Davis 认出“朋友”、May 亮枪逼退、May 说出名字并离开图书馆；md 事实与施事一致，关键词落在引语中。
  - ch11 chapter eight：旅馆遇 Holly/Vihaan/Aaysha，Davis 叫“Bird”、晚餐邀请、Beacon/孩子已没了/Aaysha 烧伤与失声；md 归属正确。
  - ch16 chapter thirteen：Aaysha 失踪、Bird 决定去找、路上对前夜尴尬沉默；md 未见断言/施事错误。
  - ch20 chapter seventeen：Davis 失踪后在校车旁找到、Vihaan 中枪死亡、Aaysha 被锁校车后座、Holly 持枪逼近；md 关键事实与原文一致。
  - ch24 chapter twenty one：春季 Bird/Scott 回归、带来 Beacon 消息与 Martin 欠人情的说法、May 划界但允许谨慎希望；md 与原文一致。
- 六类预筛结论：①相对章号 15 行均为导航/上下章链接语境，核对无错指；②绝对断言 17 行中“第一次/唯一/从未/最先”等为可接受叙述强调或与文本一致（如 ch06 第一次明确说出诊断/名字、ch04 第一次具体出现名字年龄、ch07 仅一段清楚频道重复口号等），未发现事实性反转；③数字/年龄/计数 26 行抽核与原文一致（十八个月/两条规则/三岁/两次/几个月/九月八号十五个月/十二个第十三个/六十英里/一小时/一两个人/七年等）。④⑤⑥ 无命中。

## 发现与处置
- 阻断：0（修复后）。
- 本次收口修复（均已落盘并复验）：总览 2 处非逐字引语 + 6 处拼接引语 + 1 处覆盖缺口（补 ch05）+ 金句行内英文引语提示清理。
- 非阻断遗留：⑫ ch22 松散关键词 7（门禁提示，不阻塞）；⑳ ch23 2 块、ch24 1 块引语偏长（>100 词提示，不阻塞）；`structure.py order` 有 5 章不可判定（>20%，已如实记录，不宣称全核）。

## 结论
- T1 自检完成：机器层 0 阻断；总览三篇全篇人判通过；抽样 6/24 章人判未发现阻断；assertion_scan 候选已核查，无阻断项。
- 不升级 T2（合并阻断 <3，且无同一成因类在 >=2 章各出 >=1 条阻断）。
- T3 深审未做（待用户发起）。
