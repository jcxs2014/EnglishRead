# ch18 The Siphonophore’s Tale · R3 漏/编/错对账

- 语料：`text/ch18_17_the_siphonophore_s_tale.txt`（5,770 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 7 条事实，7/7 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：8 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | Physalia 没有泳钟（nectophores），不会游动，只靠“帆”漂流 | `text/ch18_17_the_siphonophore_s_tale.txt:1342` 附近 | 提示（取舍）：块 2 只讲浮囊与帆，未点明“无泳钟”；`论证结构` 未列 | 不修 |
| L2 | 触手蜇痛剧烈，偶被归咎于人类死亡，但确认的致死罕见 | 同文件 `fatalities` 段 | 提示（取舍）：`论证结构` 表已概括“偶有致死但确认罕见”，正文未展开 | 不修 |
| L3 | 社会昆虫“几乎满足第三条”，单倍二倍体亲缘度未展开 | 同文件 `social insects` 段 | 提示（取舍）：`可质疑处 2` 已点出“几乎”未量化 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。1912、25 岁、Huxley 的定义、黏菌/兔对比、三条判据、`fulfils all three criteria`、`What do you think?` 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “个员基因完全相同”与 `They are genetically identical` 一致，未夸成“所有管水母都如此”。
  - “蚜虫只满足第三条、不满足第一二条”与原文一致。
  - “Physalia 三条全满足→是个体”与 `fulfils all three criteria. It is an individual` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 17 ↔ md `ch18`，H1 `# 17. The Siphonophore’s Tale`，偏移 +0。
- 跨章引用：块 1 与 ch17 的 Hydra 芽体对比，篇名/概念正确；章末 `What do you think?` 为本章收束，不指下一章。
- 数字：30 米、1912、25 岁均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch18 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
