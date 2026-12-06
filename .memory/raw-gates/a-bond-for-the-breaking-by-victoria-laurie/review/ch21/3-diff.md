# ch21 对账（R3）

参照：`text/ch21_chapter_21.txt` 与 `review/ch21/1-suread.json`（9 条事实 / 9 条关系 / 8 个数字）。

## 漏（素读有、md 无）

- **阻断**：Ursula 的**空盒**与 Dovey 的**视频证据**。R1 事实 4/5：Ursula 递上的盒子是空的，Falcon 倒过来晃；Dovey 随后播放 Gib 隐身拍下、剪辑过的视频，慢放 Falcon 抄起毒瓶倒进 Veda 饮料（`text/ch21:109–121`）。md 原稿从镜子直接跳到条件，谈判的真正筹码（视频）完全缺失。已新增块 6（空盒）与块 7（视频）。
- **提示**：两只盒子分开呈送（R1 事实 1）、在门厅等四十分钟（数字）、Elric 的谢礼金腕箍（词汇表）——md 未逐条落块。

## 编（md 有、原文无）

- 无。

## 错（两边都有但不一致）

- **阻断（块序）**：`structure.py order` 报“原句 7 在原文里位于原句 6 之前”。原文里“I may be no match…”（威胁）在 `text/ch21:139`，而“Remove the rings…”（条件）在 `:151`。已把威胁放回条件之前（新块 8/9）。
- **阻断（引语过短）**：原块 8 只引“No one will ever know, Falcon”，中文却讲 Veda 是 Falcon 的 binder——关键断言在引语之外。已把引语换成完整的 binder 段（`text/ch21:169`，新块 10）。
- 其余核对：三百名杀手、六分钟、两天前、七级镜子、两只盒子——均与原文一致。

## 结论

阻断 4（空盒/视频缺失、块序、引语过短），均已改；提示 1。修后 `chapter.sh` rc=0、`structure.py order` 0 缺陷。
