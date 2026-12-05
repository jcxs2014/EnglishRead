# ch21 · diversion · R3 差异清单（漏 / 编 / 错）

- R1 素读：12 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；12 块 / 3570 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - 未发现。
- **错**：
  - **提示** B7 读者视角提示（越权）：写「这个数字后面会被反复引用」；其后 text 未再出现「数千人」记在她名下。 证据：/usr/bin/grep -rn -i "thousands" text/ch2*.txt text/ch3*.txt → 仅 ch21 一处
  - **提示** B9 读者视角提示（越权）：写「她没有撒谎」；同块分析已说她其实记得，Finn 随后也称她 terrible liar，判断相互矛盾。 证据：text/ch21_21_diversion.txt — 'You're a terrible liar'
- 跨章/数字/施事专项：本章无此类断言命中。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
