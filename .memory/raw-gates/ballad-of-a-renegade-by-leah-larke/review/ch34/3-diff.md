# ch34 · the box · R3 差异清单（漏 / 编 / 错）

- R1 素读：13 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；13 块 / 5994 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - **阻断** B6 读者视角提示：写 Pyral 矿「后面会成为重要地点」；该地名全书只在此处出现一次。 证据：text/ch34_34_the_box.txt:308「route into the Pyral Mines」；/usr/bin/grep -rn -i "Pyral" text/*.txt → 仅此一处
- **错**：
  - 未发现。
- 跨章/数字/施事专项：本章无此类断言命中。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
