# ch04 对账（R3）

参照：`text/ch04_chapter_4.txt` 与 `review/ch04/1-suread.json`（8 条事实 / 10 条关系 / 10 个数字）。

## 漏（素读有、md 无）

- **提示**：Ursula 起初以为 Falcon 要她“travel all the way to Australia”去杀 Veda（R1 事实 1，`text/ch04:125–171`）。md 直接从“Veda 本周在宫廷”开始，未收这个误会。
- **提示**：Elric 清晨上门“all but order me”并要 Gib 出席（R1 事实 3/4）。md 导航提及，正文未展开。
- **提示**：Dex 抹黄油试图取下戒指（R1 事实 8）。md 只收“三人同盟”，未收这个动作。

## 编（md 有、原文无）

- **阻断**：块 8 中文把 **Boris 当成“卖家”**：“Esmé 说服卖家 Boris 更适合做伴”。原文 `Ezzy convinced the selling mystic that Boris would be the better companion`（`text/ch04:316`），而 Boris 是 **Finn 已经养着的成年 bearena**（`text/ch04:306–310`），不是卖家。已改为“说服卖家，说 Finn 的成年 bearena Boris 更适合给幼崽作伴”。

## 错（两边都有但不一致）

- **阻断（块序）**：`structure.py order` 报“原句 9（md:64）在原文里位于原句 8 之前”。原文 `Yep. The Falcon...` 在 `text/ch04:316`，而 `I stared at Dex’s earnest...` 在 `:382`。已把两块对调并重编号：现块 8 = Boris/Esmé，块 9 = 戒指附魔。

## 结论

阻断 2（Boris 角色错、块序倒置），均已改；提示 3（Australia 误会、Elric 上门、黄油试戒未收）。主转折（Ursula 拒绝暗杀 → 承诺咒 → Dex 戒指真相）完整。
