# 4-verdict.md · ch35《the siphon and the panic》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch35_chapter_35_komal.txt`｜受审：`ch35 the siphon and the panic.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 13/13（段 13，查无 0） |
| 对应 | 13/13 |
| 形态 | 13 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 8 条：相符 8 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 为 Dhampir 的生存权当众辩护 | `text/ch35` 原句 3–4；md 原句 3–4 | 相符 | 相符 |
| V2 | Irene 宣布她赢下挑战（辩论胜） | `text/ch35` 原句 5；md 原句 5 | 胜负方向正确 | 相符 |
| V3 | Augustin 当众拒绝执行 Conclave 法律，她替他说话 | `text/ch35` 原句 7；md 原句 7 | 立场方向正确 | 相符 |
| V4 | Dante：抽血器涂吸血鬼血也能用在 Upyr 身上 | `text/ch35` 原句 8；md 原句 8 | 技术条件与对象正确 | 相符 |
| V5 | Augustin 把 Dante 摔过舞池，Komal 恐慌发作 | `text/ch35` 原句 9–10；md 原句 9–10 | 施事为 Augustin 摔人，未反转 | 相符 |
| V6 | Mina/Maisie 推出：凶手可能储血、可能不是吸血鬼 | `text/ch35` 原句 12–13；md 原句 12–13 | 推定方向正确 | 相符 |

## 三、R4 逐块对应（13/13）

逐块核：原句 1 的「肤色面具」、原句 2 的果冻壮胆、原句 3 的「出生前后两截」、原句 4 的「历史被遮蔽/证据在哪」、原句 5 的 Irene 条件式认输、原句 6 的 Kael 威胁、原句 7 的「尽职公职人员」、原句 8 的抽血器原理、原句 9 的「谁扔的」、原句 10 的「知道也没用」、原句 11 的「占有欲在现实里恶心」、原句 12 的「等待也是线索」、原句 13 的「不一定是吸血鬼」，全部与中文理解/关键词/为什么对应。施事：Komal 辩护/套话/发作，Augustin 拒法/摔人，Dante 讲工艺，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “I shall declare her to have passed my challenge” 译「宣布她通过了我的挑战」，授予方是 Irene，未反转。
- “a siphon would work on an Upyr as well as any human” 译「抽血器用在 Upyr 身上和用在任何人身上一样管用」，对象与条件正确。
- “he’s torn from me … I turn to see who threw him” 译「他被人从我身边扯开……想看看是谁把他扔出去」，施事延迟揭示保留，未提前写成 Augustin。
- “the killer isn’t necessarily a vampire” 译「凶手不一定是吸血鬼」，可能性程度未夸大成「不是吸血鬼」。
