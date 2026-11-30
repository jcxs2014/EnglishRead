# R5 判定表 · ch08

- 语料：`text/ch08_harder to walk away.txt`（POV：第三人称，叙述者是自称 “my human” 的 cryptid Sterling（章节标题 STERLING；它被 Caspian 见到时呈现为野兽））
- R1 素读：事实 8 条 / 关系 4 条 / 数字日期 2 条 / 转折点 3 个（取证自 1-suread.json，未看 md）
- R2 机器层：`chapter.sh` rc=0；引语块 9 块
- R4 逐块人判：9 块全部过「引语↔中文理解↔关键词↔为什么这样写」四问 + 施事三问（谁做的/谁的/谁说的）

## 逐字组

| 项 | 数 | 依据 |
|---|---|---|
| 引语逐字命中本章 text | 9/9 | t3-r4-mech-v2.json `hit_whole`（独立实现，非 gate 复用） |
| 引语整串查无 | 0 | 同上 |
| 关键词落在本块引语内 | 9/9 | 同上 `kw_miss`（修复后） |

## 对应组（R4 逐块人判）

| 块 | 引语首个子句 | 中文理解讲的是本块？ | 施事三问（谁做的/谁的/谁说的） | 判定 |
|---|---|---|---|---|
| 1 | My human is a mess.… | 是 | 与原文一致 | 通过 |
| 2 | A sad, beautiful, imperfect mess who is currently cr… | 是 | 与原文一致 | 通过 |
| 3 | “Why didn’t you take me?” Caspian yells now, swishin… | 是 | 与原文一致 | 通过 |
| 4 | He thinks he doesn’t believe in them – in me – but I… | 是 | 与原文一致 | 通过 |
| 5 | With one hand on the rock, he goes to stand, but his… | 是 | 与原文一致 | 通过 |
| 6 | He doesn’t fight the current that’s pulling him away… | 是 | 与原文一致 | 通过 |
| 7 | It’s easy to carry him to bed. It’s harder to walk a… | 是 | 与原文一致 | 通过 |
| 8 | I’ve never met another cryptid like me, but I have h… | 是 | 与原文一致 | 通过 |
| 9 | It would be so easy to try. To have one tiny taste a… | 是 | 与原文一致 | 通过 |

## 形态组

| 项 | 值 |
|---|---|
| 外层引号定界符 | {'straight': 9} |
| 块数 | 9 |
| 断章/块序 | 由 `structure.py order` + gate ⑯ 对账覆盖 |

## 断言组（数字/第一次/唯一/最高级 + 跨章引用）

本章未查出断言类缺陷（数字/第一次/唯一/最高级/跨章指认 逐条回原文核对，全部成立）。

## 缺陷明细

无。

## R3 三张单子回读

（内容见同目录 `3-diff.md`；R3 的「疑似编」「疑似漏」各项已在主会话逐条回原文核对，结论如下。）

**漏**

- R1 记到但未进 md 引语块的条目，逐条判定如下（**均非关键事件/转折缺失**）：
  - Caspian 的车早上打不着火，朋友开车送他去；当天晚些一个开着印有卡车图案蓝色厢式车的男人把他送回农场并把车启动　｜原文：his car wouldn’t start this morning｜判定：提示（环境/次要动作，或已被同章其他块的语义覆盖；关键情节未缺失）
  - 那个蓝厢式车司机把车送回农场并启动引擎，手势夸张，Caspian 因此皱眉　｜原文：dropped him back at the farm later in the day｜判定：提示（环境/次要动作，或已被同章其他块的语义覆盖；关键情节未缺失）
  - 叙述者在灯塔背后的黑暗里蹲得更低，用带爪的手抓住藏身的岩石、脚趾抓住沙子，躲着 Caspian 的视线　｜原文：the lighthouse cast in darkness at my back｜判定：提示（环境/次要动作，或已被同章其他块的语义覆盖；关键情节未缺失）
  - 叙述者把昏迷的 Caspian 抱回床上，脱掉他的鞋、袜、T 恤和裤子，他只发出轻哼没有醒　｜原文：His clothing is wet and sandy, and he stirs when I remove th｜判定：提示（环境/次要动作，或已被同章其他块的语义覆盖；关键情节未缺失）
  - 叙述者舔过 Caspian 的脖子、牙齿蹭过他的锁骨，在他眼皮颤动时退回阴影中　｜原文：licking a stripe up the side of his neck｜判定：提示（环境/次要动作，或已被同章其他块的语义覆盖；关键情节未缺失）

**编**

- 无。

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
