# ch36 The Tortoise’s Tale · R3 漏/编/错对账

- 语料：`text/ch36_35_the_tortoise_s_tale.txt`（6,202 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：9 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 四类对策的实例：野牛反击、柳雷鸟伪装、野兔逃跑、刺猬/龟装甲；野牛可把狮子抛起、剑羚可杀狮 | `text/ch36_35_the_tortoise_s_tale.txt:1468` 起 | 提示（取舍）：`论证结构` 表已列，正文块 2–3 只取“两类不可兼得” | 不修 |
| L2 | stotting 的南非荷兰语词源 pronking（“炫耀”） | 同文件 `:4325` 附近 | 提示（取舍）：`词汇分级` 收 pronking 例句，正文块 7 只取 Zahavi 信号说 | 不修 |
| L3 | 熊笑话：两人遇熊，一人只需跑赢同伴 | 同文件 `:6060` 附近 | 提示（取舍）：`论证结构` 表已概括“熊笑话”，块 8 用鹰/椋鸟承担同一逻辑 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。nine years、about a tenth、under-populated、2 米、70?（无）、stotting、Zahavi、hawk/starling 均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “丁尼生诗早于《物种起源》九年”与 `predated Origin of Species by nine years` 一致。
  - “装甲与逃跑不可兼得、伪装与奔跑可共存”与块 4–5 一致，未把例外扩大成“所有对策都互斥”。
  - “一鹰一次只抓一椋鸟”与 `A hawk can take only one starling at a time` 一致。

## 四、跨章/跨块核对

- 章号：书内 Chapter 35 ↔ md `ch36`，H1 `# 35. The Tortoise’s Tale`，偏移 +0。
- 前后指认：本章承接 ch35 兰花章的“经济账”，未错标章号；章末无下一章预告。
- 数字：九年、约十分之一、2 米、6,202 字符均与原文/`wc -m` 一致。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch36 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
