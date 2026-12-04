# T1 自检 · what-remains-of-the-sun-by-maria-r-dawn

**抽样章号（写在此处，先于阅读）**：ch01 / ch05 / ch09 / ch13 / ch17 / ch21 / ch25 / ch29 / ch33 / ch38
**抽样理由**：全书 38 章 ⇒ 17–40 章档位取 1/4 ≈ 10 章；首章与末章必含，其余按约 4 章等距取（5, 9, 13, 17, 21, 25, 29, 33）。

## 一、抽样章人判（10 章）

| 章 | 检查点 | 结果 |
|---|---|---|
| ch01 | 人物/关系/数字（1729、12th Rion、Reina/Xavier、Keara、Guardian–Wraith 配对） | 与 text 一致 |
| ch05 | Neir 的 Stalker 身份、Xavier 被打、Aarin 的 intuition、结尾独自留下 | 与 text 一致 |
| ch09 | Luka=第四化身、两枪来源未点名、Wraith 首次杀人 | 与 text 一致（枪手未点名，未逾原文） |
| ch13 | 「只有 Tyrisa 知道半岛」推理、wolf 盯了约两月 | 与 text 一致 |
| ch17 | Kyer 的条件、Maude 指控、Luka 不可谈判 | 与 text 一致 |
| ch21 | Nickolai/void/ghostsoil 弱点＝热 | 与 text 一致 |
| ch25 | Aarin 被留作替罪羊、Reina 打爆 Neir 一块 | 与 text 一致 |
| ch29 | Gwyneth 之死、Caiven 化成晶体、Aaryn 拖延 | 与 text 一致 |
| ch33 | 1407/1438 两个年份、Keara 手记、家名 Akira | 与 text 一致 |
| ch38 | 「we were made」、Phantom 与 Caine/Alister、结尾选择 | 与 text 一致 |

## 二、本轮查出的阻断（2 条，均已修）

1. **ch06 第 55 行：跨章指认错**
   - 改前：`"clouded mirror" 与第一章的 "cracked glass" 是同一组意象`
   - 改后：`"clouded mirror" 与第二章的 "cracked glass" 是同一组意象`
   - 原文依据：`text/ch02_2_chapter_two.txt` 首句 "Through the cracked glass..."；ch01 无 cracked glass。

2. **ch37 第 70 行：跨章指认错**
   - 改前：`它从第二章就戴着，到这里才摘下来。`
   - 改后：`它从第一章就戴着，到这里才摘下来。`
   - 原文依据：`text/ch01_1_chapter_one.txt` "Reina fiddled with an ornate ring, spinning it around her finger"；ch02 无 ornate ring。

## 三、提示级（已改，不计阻断）

- ch25「她第一次把一个人当工具用」→「第一次把活人算进计划里当零件用」（ch06 曾计划拿 Luka 当盾牌，绝对化表述不稳）。

## 四、总览三篇人判

- `00_概述.md`：7 条引语，逐条回 text 核（机器 7/7 ✅）；梗概 6 段＋主题 3＋人物弧光 4，章号标注与正文一致。
- `00_金句精选.md`：30 条，机器 30/30 ✅；逐条核「上下文」章号与说话人（Lily 的内心独白与 Neir 的台词未混）。
- `00_情感节点.md`：9 个节点，机器 26/26 ✅；节点章号与叙事概括一致。

## 五、assertion_scan 六类预筛

- 候选文件：`.memory/raw-gates/what-remains-of-the-sun-by-maria-r-dawn/review/t1-candidates.txt`（474 行）。
- ①相对章号 29 行：全量人读，查出 2 条错（见上）。
- ②绝对断言 155 行：读全量抽样（首末与抽样 10 章所在行），改 1 条提示（ch25）。
- ③⑥：随 ①② 一并人读；无新增。
- ④⑤：各抽 20 行，无阻断。

## 六、密度与结论

- 抽样 10 章，阻断 2 条 ⇒ 缺陷密度 0.2；未达 0.5 的加抽线。
- 因 2 条阻断属**同一成因类（跨章相对指认）**，已在抽样内全部修完并复跑 `chapter.sh` 全绿；不触发 T2 全扫。
- 复验：`bash scripts/gate.sh` 退出码 0；`overview.py quotes` 63/63。

**T1 为同会话自检，非异会话审查。**
