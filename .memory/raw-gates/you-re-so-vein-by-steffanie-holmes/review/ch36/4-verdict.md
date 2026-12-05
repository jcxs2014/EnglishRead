# 4-verdict.md · ch36《a reason any reason》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch36_chapter_36_komal.txt`｜受审：`ch36 a reason any reason.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 8 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Beth 报喜：App/美容灵药火爆、选举稳了 | `text/ch36:14`；md 概括 | App 与选举判断相符 | 相符 |
| V2 | Augustin 夜闯，说代表在 Black Crag 等，为 Kael 的挑战 | `text/ch36` 原句 1 一带；md 概括 | 相符 | 相符 |
| V3 | Kael 条件：给出 Augustin 不该当市长的理由即支持修法 | `text/ch36` 原句 6；md 原句 6 | 交换方向正确 | 相符 |
| V4 | Komal 识破 Kael 已猜到 Hannah 的秘密，等她确认 | `text/ch36` 后段；md 概括 | 相符 | 相符 |
| V5 | 章末 Kael 逼问她有没有理由 | `text/ch36` 末段；md 概括 | 相符 | 相符 |

## 三、R4 逐块对应（8/8）

逐块核：原句 1 的「对手变恋人小说」、原句 2 的公事化道歉、原句 3 的 Hannah 扑抱、原句 4 的「替他谈判」、原句 5 的「湿衬衫与两簇火」、原句 6 的 Kael 条件、原句 7 的「有他把柄/收益算账」、原句 8 的「他知道我知道/省略号恐吓」，全部与中文理解/关键词/为什么对应。施事：Beth 报喜、Augustin 来叫门/提议假装、Kael 开价、Komal 识破，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “The app is a smash success! I’ve opened up bookings for beauty elixir treatments” 两条消息并存；md 写「应用大获成功」不是错，只是只取其一。
- “if you give me a reason … why Augustin should be disqualified” 译「给出任何理由让 Augustin 失去资格」，条件对象正确。
- “he knows that I know” 的中文「他知道我知道」保留双向知情，未简化成「他知道」。
- “Winnie and Alaric should be able to wed” 译「Winnie 与 Alaric 应当可以结婚」，两人关系正确。
