# T1 自检 · 42-tales-from-life-by-richard-dawkins（2026-12-05，同会话）

抽样章（动手前先定，未事后挑）：**ch00, ch04, ch08, ch12, ch16, ch20, ch24, ch28, ch32, ch36, ch40, ch44**（45 章 → 1/5 且 ≥10；首末必含，其余每 4 章等距）。理由：覆盖导论、选择论、形态论、共生、深时、性选择、感官与尾声，且包含 4 个短章与 3 个长章。

## 一、机器层
- `bash scripts/gate.sh`：EXIT=0；388/388 引文可核实（100%）；45 md / 45 text，偏移 +0；overview 50/50；corruption_scan FAIL 0；结构阻断 0；总览轻量体检 3 篇 0 阻断。
- `sweep_analysis_inline`：🟠 0；`assertion_scan` 745 行候选（①2 / ②28 / ③508 / ④8 / ⑤187 / ⑥0）。

## 二、抽样章人判（12/45）
逐章读 `## 概览` / `## 论证结构` / `## 一句话总结`，并把关键数字/关系回 `text/` grep 取证：
- ch00：59 Tales、十二世纪抄本、Haeckel 1834–1919 —— 命中。
- ch04：1896、130 years、seventy-five generations、Columba livia —— 命中。
- ch08：3,508 / 4,318、1860 信、twelve new species —— 命中。
- ch12：五大腹肢、19 项附肢清单 —— 命中；无“21 节”断言（该说法在 ch27，已核）。
- ch16：30 metres、20 million、2.5 kilo-metres —— 命中。
- ch20：9+2、two whips / two flagella —— 命中。
- ch24：20 million routes、thirty-six towns、100,000 amoebae、1–5 cm/h —— 命中。
- ch28：2023 Nature、fourteen species of gibbons、1.5–2 million years —— 命中。
- ch32：Branchiostoma / sister group —— 命中；无 1864（该说法在 ch31）。
- ch36：about a tenth、2 metres stotting —— 命中。
- ch40：one per cent volume change —— 命中；10^21 在 ch39，已核。
- ch44：100 pictures、274 moons、Life 1.0、42 —— 命中。
- **改动 1 处**：ch13 `一句话总结` 原写“Kerkut 的切神经实验把天平压向后者”，原文是“as expected by the CNS theory but not the ‘go with the flow’ theory”，且作者承认证据“alternately favouring first one, then the other”；已改为“为后者提供了关键支持”，与 `核心论点` 一致。

## 三、总览三篇人判
- `00_概述.md`：全书 8 段梗概 + 3 主题 + 6 位人物；逐条回 text/ 核过章号与事实（如 ch02 200 pixels/mm²、ch25 20 million years、ch29 PBS、ch44 Enceladus 274 moons）。
- `00_金句精选.md`：28 句，`overview.py quotes` 28/28；逐条核说话人/场景，均为 Dawkins 叙述或书中引文；圈码 ①–㉘ 连续唯一。
- `00_情感节点.md`：10 节点，19/19 引语可核实；节点与章号对应，无跨章误挂。
- 备注：ch35“花存在的唯一理由”是原文 `That is the sole reason why any plant has flowers` 的直译，**不是**过度概括；ch21 的 50%/80% 两个数字已在可质疑处标明口径不同。

## 四、assertion_scan 处置
- ① 相对章号 2 行：ch34 “预告下一章”指 ch35、ch38 “上一则”指 ch37，均正确。
- ② 绝对断言 28 行：逐行读；均为引语内或对引语的转述（“唯一/第一次”多带引号或限定），无新增阻断。
- ③ 年龄数字 508 行：按年份/百分比/倍数筛读，抽样章数字已回 text/ 取证；未发现与原文冲突的断言。
- ④ 亲属身份 8 行：Fisher 父/母遗传、Hydra 母/女、蜗牛“母亲”均为引语内比喻，正确。
- ⑤ 方向施受 187 行：抽 20 行（ch02/ch13/ch18/ch21/ch28/ch30/ch42），未发现施受倒置。
- ⑥ 0 行。

## 五、结论
- **阻断 0**（抽样 12 章 + 总览三篇）；提示 1（ch13 总结强度，已改）。
- T1 为**同会话自检**，不是异会话验收；T3 深审未做（待用户发起）。按规则，阻断 0 → 不自动进 T2。
- 机器层复跑命令：`bash scripts/gate.sh "notes/books/non-fiction/42-tales-from-life-by-richard-dawkins"`；`python3 scripts/overview.py quotes "<书>" "<epub>"`。
