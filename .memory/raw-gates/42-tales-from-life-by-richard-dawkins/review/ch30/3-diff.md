# ch30 The Spider’s Tale · R3 漏/编/错对账

- 语料：`text/ch30_29_the_spider_s_tale.txt`（24,466 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：12 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 跳蛛八眼定位、液压弹跳约体长 15 倍 | `text/ch30_29_the_spider_s_tale.txt:3224` 附近 | 提示（取舍）：`论证结构` 表已列，正文块 2–3 只取丝与网 | 不修 |
| L2 | 蜘蛛每天吃网回收蛋白质，一小时或更短重建整张网 | 同文件 `:4269` 附近 | 提示（取舍）：`论证脉络` 已概括“每天吃网重织”，未设块 | 不修 |
| L3 | 拟态清单：树枝毛虫、potoo、食蚜蝇、兰花、海龙、北极熊 | 同文件拟态段 | 提示（取舍）：`论证结构` 表已概括，正文块 8 只取归谬原则 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。Seven Wonders、gun turrets、180° reach、kite、temporary spiral、stabilimentum、Cyclosa、Sahlins 1977、kidney/integral calculus 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “网是延伸表型、织网行为是网的胚胎学”与块 9、12 引语一致。
  - “Cyclosa 假蜘蛛不能证明自我意识”与 `No, it doesn’t!` / `even weak evidence` 一致，未夸成“蜘蛛绝无意识”。
  - “Sahlins 以语言缺 r/分数批亲属选择”与块 10 引文一致，且 `可质疑处 2` 标明只据一段引文。

## 四、跨章/跨块核对

- 章号：书内 Chapter 29 ↔ md `ch30`，H1 `# 29. The Spider’s Tale`，偏移 +0。
- 跨章引用：块 12 `The Extended Phenotype` 为作者前作书名，未误当本书章节；`The Spider’s Tale` 与 ch07 的前向引用互文，篇名正确。
- 数字：15 倍、180°、1977 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch30 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
