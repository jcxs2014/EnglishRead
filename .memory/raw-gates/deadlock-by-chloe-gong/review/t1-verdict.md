# T1 自检 · deadlock-by-chloe-gong

审查方：自检（Opencode-Mac）
日期：2026-12-26
范围：总览三篇全篇人判 + 分级抽样（>40章，按 1/5）+ assertion_scan 六类预筛

## 抽样
- 章数：58（text 58 件，ch45/ch56 为短件放过）
- 抽样章（12 章，含首末，等距）：ch01, ch06, ch11, ch16, ch21, ch26, ch31, ch36, ch41, ch46, ch51, ch58
- 依据：每章核对 `production/chNN-suread.json` 锚点存在性 + 章内关键事实与原文锚点一致（Miz/Hailey/Teryn 身份错位、Kieren 行动、Moore Federation Address、Eirale 结尾）+ spot-check grep。

## 总览三篇
- 00_概述.md / 00_情感节点.md / 00_金句精选.md：逐条核对所引原句均来自对应 text/ 原文（已 grep 验证关键引语：ch02 任务句、ch07 橡树句、ch25 Project Hailey、ch44 reset 句、ch46 Baby O’s、ch49 No inaction、ch55 导弹句、ch57 PRESIDENT BY SUCCESSION、ch58 Eirale 句等）。

## 机器/脚本
- `bash scripts/gate.sh "notes/books/novels/deadlock-by-chloe-gong"` → EXIT=0（0 阻断型；文本层无 ❌）
- `python3 scripts/structure.py order "notes/books/novels/deadlock-by-chloe-gong"` → 0 顺序/编号缺陷，2 章不可判定（<20%）
- `python3 scripts/assertion_scan.py "notes/books/novels/deadlock-by-chloe-gong"` → 181 行候选 / 47 文件（提示型候选，未见阻断性事实错）

## 发现与处置
- 阻断：0（抽样未见引语错位/人名错指/数字错引导致事实反转；gate 0）
- 提示：assertion_scan 候选保留于 t1-candidates.txt 供后续 T2/T3 抽查；ch06/ch25 有 order 不可判定 2 处（非缺陷）
- 修复：本轮已修复 5 处关键词不在引语内（ch12/ch21/ch31/ch38/ch40）、1 处中文层夹杂（ch54）、2 处词表例句不命中（ch48/ch54）、6 处块序（ch27/ch29/ch30/ch34/ch38/ch58）并复跑 gate=0。

## 结论
- T1 结论：**通过（无阻断）**。未触发 T2（<3 阻断且无同成因>=2章）。
- T3：未做（待用户发起）。
