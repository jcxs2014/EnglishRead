# ch26 · the photograph · R3 差异清单（漏 / 编 / 错）

- R1 素读：13 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；13 块 / 3824 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - 未发现。
- **错**：
  - **阻断** B2 中文理解/读者视角提示（错译）：把 a life left behind 译成「被抛下的人生」，并据此说「她觉得自己被丢下」；原意是她主动留在身后的生活。 证据：text/ch26_26_the_photograph.txt:56「finery evoking a life left behind」（她主动留在身后的生活）
  - **阻断** B10 为什么这样写（跨章）：把「死在 Willowwood 的鬼」标为第五章；原句在第三章。 证据：text/ch03_3_the_saloon.txt:110「someone who died at Willowwood」
  - **提示** B1 中文理解（格式）：「把藏在水晶碎片从靴子里取出」缺「的」，语句不通。 证据：—
- 跨章/数字/施事专项：
  - 中文理解/读者视角提示（错译）：把 a life left behind 译成「被抛下的人生」，并据此说「她觉得自己被丢下」；原意是她主动留在身后的生活。
  - 为什么这样写（跨章）：把「死在 Willowwood 的鬼」标为第五章；原句在第三章。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
