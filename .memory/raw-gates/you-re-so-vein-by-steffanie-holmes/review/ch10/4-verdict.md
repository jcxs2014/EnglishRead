# 4-verdict.md · ch10《komal breaks her father out of hospital》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch10_chapter_10_komal.txt`｜受审：`ch10 komal breaks her father out of hospital.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 13/13（段 13，查无 0） |
| 对应 | 13/13 |
| 形态 | 13 块（本书建议 8–14）；H1/导航/子项齐全 |
| 断言 | 共核 9 条：相符 6 / 提示 2 / 阻断 1（已修） / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Augustin 来取 Papa 退选签字，使 Komal 可正式参选 | `text/ch10:36` “I need your father’s signature on his mayoral withdrawal paperwork so you can officially enter the race.”；md 原仅「Papa 的签字」 | 关键动机缺失；导航已补明 | **阻断（已修）** |
| V2 | 三周来第一次呼吸新鲜空气 | `text/ch10:120` 一带；md 原句 6 | 数字相符 | 相符 |
| V3 | 「这五年我的日子一塌糊涂」 | `text/ch10` 原句 7；md 原句 7 | 年数相符 | 相符 |
| V4 | Papa 点名 Jashn-E-Bahaara，Augustin 跳得笨拙仍获胜 | `text/ch10` 舞池段；md 原句 10–12 | 相符 | 相符 |
| V5 | 相亲卡片用 RAF 毕业照、家里还有五盒 | `text/ch10` 客厅段 | 细节未进 md | 提示（不修） |
| V6 | Augustin 转圈撞鼻子 | `text/ch10` 舞池段 | 细节未进 md | 提示（不修） |

## 三、R4 逐块对应（13/13）

逐块核：原句 1 的「Dad’s favourite」、原句 2 的「我是女儿，花该我送」、原句 3 的「看见我还是晚饭」、原句 4 的出院辩解、原句 5 的花墙、原句 6 的三周新鲜空气、原句 7 的「为自己也要赢」、原句 8 的「没说出口的回来理由」、原句 9 的便利贴、原句 10 的歌词两层、原句 11 的舞步对照、原句 12 的「装得可真像」、原句 13 的雅典哲学家酒，全部与中文理解/关键词/为什么对应。施事：Komal 抢花/推轮椅/转身，Augustin 抢花/让花疯长/抱父亲下车，Papa 自己要出院，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；quote_long 0、keyword_bad 0、cjk_low 0、template 0、hole 0。

## 五、已核实为正确

- 引语写 “Dad’s favourite”，中文作「爸爸最喜欢的」，与全书 Papa 称呼不一致属原文用词变化，不是误译。
- “for the last five years” 译「这五年」，未被写成「这几年」而模糊年数。
- “first time in three weeks” 译「三周来头一回」，数字与原文一致。
- “Athenian philosopher” 作为「藏品里最上等的佳酿之一」是吸血鬼黑色幽默，中文保留「货真价实的雅典哲学家」，未解释成「哲学家口味的酒」。
