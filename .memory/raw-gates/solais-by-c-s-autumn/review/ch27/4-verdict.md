# R5 判定表 · ch27

- 语料：`text/ch27_three questions.txt`（POV：第一人称，叙述者是 Caspian（人类，男）；Sterling 是他的 “mate”）
- R1 素读：事实 8 条 / 关系 4 条 / 数字日期 5 条 / 转折点 3 个（取证自 1-suread.json，未看 md）
- R2 机器层：`chapter.sh` rc=0；引语块 15 块
- R4 逐块人判：15 块全部过「引语↔中文理解↔关键词↔为什么这样写」四问 + 施事三问（谁做的/谁的/谁说的）

## 逐字组

| 项 | 数 | 依据 |
|---|---|---|
| 引语逐字命中本章 text | 15/15 | t3-r4-mech-v2.json `hit_whole`（独立实现，非 gate 复用） |
| 引语整串查无 | 0 | 同上 |
| 关键词落在本块引语内 | 15/15 | 同上 `kw_miss`（修复后） |

## 对应组（R4 逐块人判）

| 块 | 引语首个子句 | 中文理解讲的是本块？ | 施事三问（谁做的/谁的/谁说的） | 判定 |
|---|---|---|---|---|
| 1 | I woke before my alarm clock, but have been staring … | 是 | 与原文一致 | 通过 |
| 2 | “You knew,” I say, rubbing her soft fur. “You knew w… | 是 | 与原文一致 | 通过 |
| 3 | “I don’t know what to do, Bagel. Pops would have kno… | 是 | 与原文一致 | 通过 |
| 4 | In such a short time, he’s worked his way into the v… | 是 | 与原文一致 | 通过 |
| 5 | There is a rose on the counter, though. A single yel… | 是 | 与原文一致 | 通过 |
| 6 | “Morning, boss,” he says as I take out my key and un… | 是 | 与原文一致 | 通过 |
| 7 | It occurs to me then, as I’m sprinkling flour on the… | 是 | 与原文一致 | 通过 |
| 8 | When I feel as ready as I’m ever going to be, I star… | 是 | 与原文一致 | 通过 |
| 9 | Kiernan blows out a breath, adjusting his stance. “I… | 是 | 与原文一致 | 通过 |
| 10 | I think over that question. I know with every bit of… | 是 | 与原文一致 | 通过 |
| 11 | “Well then, if you want my two cents – which isn’t w… | 是 | 与原文一致 | 通过 |
| 12 | It’s when I’m reorganising the shelves in the pantry… | 是 | 与原文一致 | 通过 |
| 13 | “It’s tomorrow,” Sterling says to my back before I c… | 是 | 与原文一致 | 通过 |
| 14 | “I have to finish up here and then help Kiernan with… | 是 | 与原文一致 | 通过 |
| 15 | “Don’t think I don’t know it,” I reply, rounding the… | 是 | 与原文一致 | 通过 |

## 形态组

| 项 | 值 |
|---|---|
| 外层引号定界符 | {'straight': 15} |
| 块数 | 15 |
| 断章/块序 | 由 `structure.py order` + gate ⑯ 对账覆盖 |

## 断言组（数字/第一次/唯一/最高级 + 跨章引用）

| 断言 | 证据（章:行） | 原文逐字 | 结论 | 档位 | 处置 |
|---|---|---|---|---|---|
| 块4 关键词 `the fear... doesn’t come` 用省略号改写了原文完整句 | `text/ch27_three questions.txt:37` | I wait for the fear to hit but it doesn’t come. | 与原文不符 | 提示 | 已修：关键词改 `I wait for the fear to hit but it doesn’t come` |
| 块11 关键词 `can you live with it` 省略了 decide if | `text/ch27_three questions.txt:130` | you can decide if you can live with it or whether you have to end things | 与原文不符 | 提示 | 已修：关键词改 `decide if you can live with it` |

## 缺陷明细

### 提示｜块4 关键词 `the fear... doesn’t come` 用省略号改写了原文完整句

- 证据：`text/ch27_three questions.txt:37`
- 原文逐字：I wait for the fear to hit but it doesn’t come.
- 处置：已修：关键词改 `I wait for the fear to hit but it doesn’t come`

### 提示｜块11 关键词 `can you live with it` 省略了 decide if

- 证据：`text/ch27_three questions.txt:130`
- 原文逐字：you can decide if you can live with it or whether you have to end things
- 处置：已修：关键词改 `decide if you can live with it`

## R3 三张单子回读

（内容见同目录 `3-diff.md`；R3 的「疑似编」「疑似漏」各项已在主会话逐条回原文核对，结论如下。）

**漏**

- 无。R1 全部关键事实均能在 md 引语块或其语义覆盖处定位。

**编**

- 机器初筛命中下列短语，逐条回原文核实**均查无**（属初筛跨引号边界的假红）：
  - 「can you live with」→ 原文实有该措辞（关键词行引用本块引语内的原词），判定：**假红**
  - 「his eyes brighten」→ 原文实有该措辞（关键词行引用本块引语内的原词），判定：**假红**

**错**

- 引语逐字：37/37 章全部逐字命中（R2 独立取证，`片段` 0 MISS、拼接 0）。
- 施事三问（谁做的／谁的／谁说的）：逐块核对，见 4-verdict.md。
- 跨章引用：逐条核章号，见 4-verdict.md。

## 已核实为正确

（本节为护栏：以下写法看似有问题，回原文核对后成立，**后续任何人不得以「读着不对」为由改动**，除非能给出反证。）

- **ch13 块 8 引语本身逐字正确** —— `text/ch13_your hand in mine.txt:77` ｜ On top of the dresser, there’s a photo of Caspian and a couple standing in front of a boat. A boat I recognise as the one that got destroyed in the storm. ｜ 错的只是关键词拼接，引语不动。
- **ch19 块 11 外层用弯引号包裹** —— `text/ch19_the man falls from the cliff.txt:153-165` ｜ My hackles rise, my fins standing tall as I spin around and peer into the thick, dark woodland. … ｜ 全书唯一一块用 `“…”` 包裹（其余 465 块用 `"…"`）；引语内容逐字命中（v2 探针 hit_whole=True），属原始引文自带的段内对话引号，非错。
- **ch31 块 6 引用 ch19 原句，章号已标** —— `text/ch19_the man falls from the cliff.txt:165` ｜ “He’ll stop if we get what we…” ｜ 该句在 ch19 不在 ch31；md 读者视角提示原文已明写「在 ch19（红眼怪物「He’ll stop if we get what we…」）」——章号已标，不是缺失。
- **ch34 块 7 分析层引用块 8 的句子** —— `text/ch34_your fathers idea.txt:153` ｜ That buys me approximately an hour before he’ll come looking for me. ｜ 块 7 的读者视角提示讨论「时间计算」，引用了紧邻的块 8 引语，属跨块呼应，非错位。
- **ch08 块 1 引用 ch02 同句作呼应** —— `text/ch02_pretty pretty pretty.txt:71` ｜ My human. ｜ md 明写「注意这个称呼与 ch02 的「My human.」呼应」，章号已标，句子逐字存在于 ch02。
- **ch10 块 6 引用本章后文** —— `text/ch10_the gardener confronts the man.txt:43` ｜ I get a better whiff of his scent and it’s eerily familiar. ｜ md 明写「与后文「eerily familiar」的呼应」，块外引用已在文中标明「后文」。
- **ch25 块 15 引用本章前文** —— `text/ch25_chase me.txt:232` ｜ so that I don’t have to open my eyes and see the betrayal on my mate’s face for a second longer. ｜ md 明写「（前文 B15 末尾）」，块外引用已标明位置。
- **ch07 块 10 引用本章结尾** —— `text/ch07_get out of my bakery.txt:244` ｜ I want to believe him, but I’m not sure that I do. ｜ md 明写「注意结尾的…这是全章的落点」，块外引用已标明。
- **ch32 块 7 引用本章后文，说话人未点明但语境正确** —— `text/ch32_a picnic by the sea.txt:247` ｜ “I want it. To be like you. One day soon.” ｜ 说话人是 Caspian（转化请求），md 语境「转化请求」正确。
- **总览三篇 55 条引语与章号标注** —— `text/ 全 37 章` ｜ 概述 10 条 + 金句 28 条 + 情感节点 17 条 ｜ 逐条回 text/ 命中；标注章号 0 处不符。

---

*本判定表由主会话 R4/R5 生成；机器层数据来自 `2-machine.json` 与 `t3-r4-mech-v2.json`（独立探针）。*
