# ch13 The Starfish’s Tale · R3 漏/编/错对账

- 语料：`text/ch13_12_the_starfish_s_tale.txt`（21,471 字符，`wc -m` 命中概览）
- 素读：`1-suread.json` 8 条事实，8/8 锚点自校验通过
- 机器：`2-machine.json` rc=0；`chapter.sh` rc=0
- 人判：12 块逐块比对；概览/论证结构/可质疑处/词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 蜜蜂理论的可检验预测：若某条腕管足较少（“票数”少），它就不该成为主导腕；该预测被证伪，为 CNS 理论再得一分 | `text/ch13_12_the_starfish_s_tale.txt:91` | 提示（论证细节）：`论证结构` 未列此预测，块 11 只取 Kerkut 切神经结果；CNS 结论仍有 Kerkut 支撑，故不判阻断 | 不修 |
| L2 | 椋鸟群飞的“单一生物/空中变形虫”比喻 | 同文件块 9 引语 | 已入块 | — |
| L3 | Lindauer 记录蜂群分裂、蜂王只随一半 | 同文件 `:12092` 附近 | 提示（取舍）：`可质疑处 2` 已用此例说明共识可能破裂，未单独设块 | 不修 |
| L4 | 海星体表叉棘 pedicellariae、作者梦见管足 | 同文件 `eyelids` 段 | 提示（取舍）：个人记忆的修辞，未入块 | 不修 |

## 二、编（原文没有、精读加了）

- 未发现。2001 年《The Oxford Tutorial》、五条等长腕、筛板/石管/环管/侧水管、JE Smith、Kerkut 1953、五个接点、Hox 全身表达均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现。逐项核对：
  - “一周里连睡眠都被这个题目占据”与 `For that one week I remember that I slept, ate and dreamed starfish hydraulics` 一致。
  - “没有血管和循环系统”与 `Starfish don’t have blood vessels or a circulatory system` 一致。
  - “五个控制中心”与 `a controlling centre at each of the five junctions` 一致；“若有脑则有五个”未夸成“有五个脑”。

## 四、跨章/跨块核对

- 章号：书内 Chapter 12 ↔ md `ch13`，H1 `# 12. The Starfish’s Tale`，偏移 +0。
- 前后指认：`The Antelope’s Tale` 未在本章出现；Hox 结论与 ch31 胚胎章相接，md 未把 ch31 内容写进本章。
- 数字：2001、五条腕、五个接点、成千上万管足均在本章原文。

## 五、机器层复跑

- `bash scripts/chapter.sh "<ch13 md>"` → rc=0
- `bash scripts/gate.sh "<book>"` → 0 阻断
