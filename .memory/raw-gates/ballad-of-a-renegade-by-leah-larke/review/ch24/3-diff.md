# ch24 · royce castle · R3 差异清单（漏 / 编 / 错）

- R1 素读：13 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；12 块 / 4356 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - 未发现。
- **错**：
  - **阻断** B11 为什么这样写（跨章）：把《Myths and Legends》课与 Primorians 标为第七章；原文在第八章。 证据：text/ch08_8_partner_projects.txt:189「Galodia Mao's massively overwrought tome on the Primorians」
  - **提示** B12 读者视角提示（跨章）：写「Kade 这个名字，下一章就会印证」；ch25 无 Kade，他在 ch24 被提名、ch26 再被问起。 证据：/usr/bin/grep -n -i "kade" text/ch25*.txt → 无输出，退出码 1
- 跨章/数字/施事专项：
  - 为什么这样写（跨章）：把《Myths and Legends》课与 Primorians 标为第七章；原文在第八章。
  - 读者视角提示（跨章）：写「Kade 这个名字，下一章就会印证」；ch25 无 Kade，他在 ch24 被提名、ch26 再被问起。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
