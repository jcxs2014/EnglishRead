# 4-verdict.md · ch25《the truth about hannah》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch25_chapter_25_augustin.txt`｜受审：`ch25 the truth about hannah.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 8 条：相符 8 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Isabelle 是 Dusk Court 的 Thrall、癌症病人 | `text/ch25` 原句 3；md 原句 3 | 相符 | 相符 |
| V2 | 父母的计划：孕中初拥可让孩子不再是 Dhampir；他们错了 | `text/ch25` 原句 4；md 原句 4 | 理论方向正确 | 相符 |
| V3 | 破门见三人死亡、婴儿在血泊中长牙 | `text/ch25` 原句 5；md 原句 5 | 人数与细节相符 | 相符 |
| V4 | 带婴儿逃到 Argleton、在军阀阴影下建屋 | `text/ch25` 中段；md 概括 | 相符 | 相符 |
| V5 | Gideon 以 Sanctus 审批换住处与安全，后拒绝搬入 | `text/ch25` 原句 8；md 原句 8 | 交换方向正确 | 相符 |
| V6 | 章末血渍、气味、恶心之外别的东西 | `text/ch25` 原句 9；md 原句 9 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的「赌她会在意」、原句 2 的「同一条毯子/肋骨变翅膀」、原句 3 的「Isabelle 是朋友/癌症」、原句 4 的「孕中初拥理论/门外听尖叫」、原句 5 的「三人死/婴儿尖牙」、原句 6 的排水系统与生日、原句 7 的「这很残忍/该能开店上学投票」、原句 8 的审批换安全、原句 9 的血渍与气味，全部与中文理解/关键词/为什么对应。施事：John/Dulcina 初拥 Isabelle、Gideon 承诺又拒绝、Komal 指出残忍，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “if they turned Isabelle while the child was still inside her” 译「在孩子还在她体内时把 Isabelle 初拥」，条件方向正确，未写成「把孩子初拥」。
- “all three of them were screaming” 的三人是 Isabelle、John、Dulcina（下一句 bodies 三人），中文「他们三个」未误指。
- “Gideon promised me … if I pushed through the approvals” 译「Gideon 答应我，只要我推动审批通过」，交换双方方向正确（Augustin 推动审批，Gideon 给住处/安全）。
- “real shopkeepers” 译「真正的店主」，real 的分量保留，未简化为「店主」。
