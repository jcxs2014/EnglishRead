# ch16 The Jellyfish’s Tale · R3 漏/编/错对账

- 语料：`text/ch16_15_the_jellyfish_s_tale.txt`（2,926 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：6 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 水母湖案例在《The Ancestor’s Tale》中有更详细讨论（Yan Wong 与作者） | `text/ch16_15_the_jellyfish_s_tale.txt:24` 段末 | 提示（取舍）：前作外链，与本章论证无直接关系 | 不修 |
| L2 | 表层有食物也有“视觉狩猎的捕食者”；小型浮游生物夜间上浮、白天退回深水 | 同文件 `:21` | 已入 `论证结构` 表（“表层有食物也有视觉捕食者”），块 4 引语含 `rising and falling`，未逐句展开机制 | 不修 |
| L3 | 箱水母属于正常水母之外的类群 | 同文件 `:24` | 已入 `论证结构` 表 | — |

## 二、编（原文没有、精读加了）

- 未发现。30 米、20 million、2.5 kilo-metres、Mastigias、Mercherchar、二战声呐均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “搏动主要造流而非定向”与 `not so much to get anywhere, more to drive a current of water` 一致。
  - “不主动追捕/逃跑”与 `doesn’t actively pursue... nor... flee` 一致。
  - “水母湖追日是例外”与 `The best example I know of directed locomotion among true jellyfish` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 15 ↔ md `ch16`，H1 `# 15. The Jellyfish’s Tale`，偏移 +0。
- 跨章引用：块 1 的 medusa 与 ch15 水螅型对照，篇名未错标；`The Ancestor’s Tale` 为前作书名，未误当本书章节。
- 数字：30 米、20 million、2.5 km 均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch16 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
