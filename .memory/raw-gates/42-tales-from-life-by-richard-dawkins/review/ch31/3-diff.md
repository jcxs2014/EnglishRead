# ch31 The Embryo’s Tale · R3 漏/编/错对账

- 语料：`text/ch31_30_the_embryo_s_tale.txt`（9,106 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：10 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | Aldous Huxley 小说 After Many a Summer（1939）把人类幼态持续推向极端 | `text/ch31_30_the_embryo_s_tale.txt:6582` 附近 | 提示（取舍）：`可质疑处 4` 已标明是文学轶事；正文未设块 | 不修 |
| L2 | 斗牛獒等犬种也有幼态迹象 | 同文件吉娃娃/家犬段 | 提示（取舍）：`论证结构` 表已概括“家犬普遍幼态”，正文块 7 只取吉娃娃 | 不修 |
| L3 | 海鞘幼虫与脊椎动物起源的推广 | 同文件加斯唐段 | 提示（取舍）：`论证结构` 表已列，正文块 10 只取毛毛虫/蝴蝶 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。1903、Anthropogenie、18 种、三阶段、1864/34 只、Duméril、Ambystoma、Chauvin、Laufberger/Huxley、von Baer 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “海克尔认为胚胎像祖先成体，冯·贝尔认为像祖先胚胎”与 `ancestral adults` / `ancestral embryos` 一致。
  - “progenesis=生殖加速，neoteny=除生殖外迟缓”与两个条件句一致，未互换。
  - “美西螈以蝌蚪形态繁殖”与 `it reproduces – as a tadpole` 一致。
  - “人类头骨像幼年黑猩猩（南方古猿为推测）”与 `we presume` 的限定一致，未把推测写成事实。

## 四、跨章/跨块核对

- 章号：书内 Chapter 30 ↔ md `ch31`，H1 `# 30. The Embryo’s Tale`，偏移 +0。
- 跨章引用：块 9 的加斯唐与海克尔之争承接 ch01/ch13 的重演律线索，未错标章号；章末未越界写入下一章。
- 数字：1903、18、1864、34、1939 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch31 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
