# ch05 · korina · R3 差异清单（漏 / 编 / 错）

- R1 素读：10 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；11 块 / 3303 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - **阻断** B7 读者视角提示：写 Cyra「四年没碰」水晶；原文只说她把它藏得很深，没有「四年没碰/从未使用」的表述。 证据：/usr/bin/grep -n "four years" text/ch05*.txt → 无输出，退出码 1
- **错**：
  - **阻断** B5 读者视角提示（数字）：写「找了两个小时」；原文是「一小时内」。 证据：text/ch05_5_korina.txt:96「Within the hour, she found telltale broken branches and footprints…」
- 跨章/数字/施事专项：
  - 读者视角提示（数字）：写「找了两个小时」；原文是「一小时内」。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
