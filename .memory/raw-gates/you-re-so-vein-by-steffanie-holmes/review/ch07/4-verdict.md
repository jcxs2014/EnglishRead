# 4-verdict.md · ch07《komal on a date and dante chosen》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch07_chapter_7_augustin.txt`｜受审：`ch07 komal on a date and dante chosen.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 10，查无 0；原句 8 含 `…`，逐段独立取证命中） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 6 条：相符 6 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | 三位 Conclave 代表：Kael Morrigan / Irene of the Blood Delassane / Dante di Sangro | `text/ch07:172` 起；md 导航 | 姓名与身份逐字相符 | 相符 |
| V2 | 听见 Dante 的名字即失态，因对方捏着把柄 | `text/ch07`；md 原句 5/6 与导航 | 相符 | 相符 |
| V3 | Gideon 提议让 Komal 以人类身份陈述、Alaric 说别无选择 | `text/ch07`；md 原句 7/8 | 相符 | 相符 |
| V4 | Jo 邮件：毒素=真菌孢子混 Alyra 血，疑为 Dusk Court 魔法/取血装置 | `text/ch07:360` 起；md 原句 9 | 相符 | 相符 |
| V5 | 章首 9 点战情会未进 md | `text/ch07` 开头装置文本 | 背景引子，非转折 | 提示（不修） |
| V6 | Alaric 500 多岁、三法庭归属未进 md | `text/ch07` 中段 | 世界观背景，ch13 再交代 | 提示（不修） |

## 三、R4 逐块对应（9/9）

逐块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么」：原句 1–9 全部对应。施事链核对：Reginald 开车（非 Augustin）、男士替 Komal 擦嘴、Gideon 提议利用 Komal、Alaric 下结论、Jo 写邮件——均与原文一致；无跨章指认、无引语外事实。

## 四、机器层

`chapter.sh --json`：rc=0，verdict ok；quote_long 0、keyword_bad 0、cjk_low 0、template 0、hole 0；含 `…` 的原句 8 经 `verify_fragments_indep.py` 逐段命中。

## 五、已核实为正确

- “It does not always work” 的指代（前一段「新建立的友谊/想融入」）在中文里用「某种办法」保持模糊，未误指成具体法术；原文本身也未点名，属正确保留。
- “full, annoying lips” 译作「饱满、恼人的嘴唇」保留了 annoying 的嫌弃与在意双关，未改成「可爱」。
- “Thrall Reginald” 译作「仆人 Reginald」，与后文 Thrall 身份一致，不是「司机」误译。
- Jo 的邮件中 “probably / so that” 的推测语气在中文「大概 / 好让」中保留，未写成定论。
