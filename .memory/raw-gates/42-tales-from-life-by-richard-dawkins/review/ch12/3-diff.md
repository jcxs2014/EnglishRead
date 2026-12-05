# ch12 The Decapod’s Tale · R3 漏/编/错对账

- 语料：`text/ch12_11_the_decapod_s_tale.txt`（5,658 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：9 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 19 项附肢“典型列表”（typical list），不同类群有变异 | `text/ch12_11_the_decapod_s_tale.txt` `19`/`typical list` 段 | 提示（取舍）：`可质疑处 4` 已点名并提醒不可当固定公式；`论证脉络` 未展开清单，块 5–7 承担模块化论证 | 不修 |
| L2 | 普通对虾 Palaemon serratus 在图版中右 | 同文件 `:611` 附近 | 提示（取舍）：块 3 只讲 Stenopus hispidus；`论证结构` 表已列两种虾 | 不修 |
| L3 | 昆虫三大体段：头/胸/腹，腹部通常 11 节，有时因性别而异 | 同文件 `:4530` 附近 | 提示（取舍）：`论证结构` 表已概括“昆虫分头/胸/腹”，11 节细节未入块 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。11 节、19 项、carcinization、coconut crab、Palaemon serratus、Stenopus hispidus、铰链独立发明均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - `A lobster is a kind of giant shrimp` 被 `可质疑处 3` 标为口语化亲缘说法，未当成严格分类。
  - 蟹化“多次独立演化”与原文 `evolved several times independently` 一致。
  - 泳足“从最后一对向前”与原文 `beginning with the rear pair` 一致，方向未倒。

## 四、跨章/跨块核对

- 章号：书内 Chapter 11 ↔ md `ch12`，H1 `# 11. The Decapod’s Tale`，偏移 +0。
- 跨章引用：块 3 `see The Coral’s Tale` → ch21，篇名正确；本章在前、ch21 在后，属前向引用，未标错章号。
- 数字：11 节、19 项、五对泳足均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch12 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
