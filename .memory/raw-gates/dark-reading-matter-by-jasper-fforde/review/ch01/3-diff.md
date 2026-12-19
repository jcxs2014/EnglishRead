# ch01 R3 对账 / R4 逐块

- 语料：`text/ch01_important_note_from_the_author.txt`（1,143 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的 7 条（作者身份、纸书排版优化、电子书转换、朗读段、打字机字体改粗体、作者附注、落款 2026 年 9 月）均由 4 个精读块或导航/总结覆盖。

### 编（md 有、原文无）
- 无。md 中的人名、书名、月份、规则均可在本章原文找到。

### 错（两边都有但不一致）
- 无。
  - 原句 3 读者视角提示称 "on the next page" 就是紧接其后的 "Novel kick" 页 → `text/ch02_novel_kick.txt:1` 证实。
  - 原句 4 落款 "2026 年 9 月" → `text/ch01_important_note_from_the_author.txt:31` `Jasper Fforde, September 2026`。

## R4 逐块（4 块）

- Q1：引语（自我介绍＋原为纸书排版设计）↔ 中文理解/关键词/为什么/提示一一对应；无施事反转。
- Q2：引语（ebookland 手段有限、增加解释段落）↔ 分析准确；`limited palette of ebookland` 逐字在原文。
- Q3：引语（朗读段与打字机字体改粗体）↔ 分析准确；`required` / `bold` 均在原文。
- Q4：引语（作者附注、署名）↔ 分析准确；`September 2026` 与 `text/ch01:31` 一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch01 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch01 片段全命中
