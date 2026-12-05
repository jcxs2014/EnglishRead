# ch38 The Gastropod’s Tale · R3 漏/编/错对账

- 语料：`text/ch38_37_the_gastropod_s_tale.txt`（13,289 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 7 条事实，7/7 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：11 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 表面装饰：Astralium 剑龙状三角、Murex 针行、Calcar 八角星 | `text/ch38_37_the_gastropod_s_tale.txt:57` 附近 | 已入块 2（`Stegosaurus-like...`） | — |
| L2 | 日本奇壳需手绘截面；razor shell 可用螺旋管程序模拟 | 同文件模型边界段 | 提示（取舍）：`论证结构` 表已概括，正文未展开 | 不修 |
| L3 | 松鼠=鼠沿“树栖性”维度移动 | 同文件 `arboreality` 段 | 提示（取舍）：`词汇分级` 收例句，正文块 10 只取蝙蝠翼/人手 | 不修 |
| L4 | 哺乳动物头骨、人脸差异生长、哈布斯堡下巴 | 同文件块 8 | 已入块 8 | — |

## 二、编（原文没有、精读加了）

- 未发现。five-dimensional hypercube、teardrop、Vermicularia、Partula suturalis、left-handed dominant、Maureus/Conus、Thompson 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “圆是椭圆特例、加偏心率→四维、加角度→五维”与原文的加维顺序一致。
  - “泪滴=椭圆管+侵占咬口”与 `elliptical tube with an encroaching “bite”` 一致。
  - “左旋显性、效应延迟一代、母亲基因型决定后代”与块 7 一致，方向未倒。
  - “变换不代表演化、只对同源结构有效”与块 10 一致，未把变换当成演化路径。

## 四、跨章/跨块核对

- 章号：书内 Chapter 37 ↔ md `ch38`，H1 `# 37. The Gastropod’s Tale`，偏移 +0。
- 跨章引用：块 1 明说 `presupposes` 上一则（ch37），未错标章号；Raup 立方体/flare/verm/spire 均来自 ch37，术语一致。
- 数字：13,289 字符与 `wc -m` 一致（与 ch29 同值属巧合，已核）。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch38 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
