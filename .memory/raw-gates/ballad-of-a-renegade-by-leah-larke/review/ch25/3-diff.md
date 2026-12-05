# ch25 · the catacomb scenario · R3 差异清单（漏 / 编 / 错）

- R1 素读：12 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；12 块 / 5205 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - 未发现。
- **错**：
  - **阻断** B4/B5 块序（块序）：原句 4/5 与 text 顺序相反，已整块交换并重编号。 证据：text/ch25_25_the_catacomb_scenario.txt:170（grasped hand）先于 :173（Regardless）；修复前原句 4/5 相反
  - **提示** B3 读者视角提示（越权）：写「第一次把人和规矩放在前面」；ch12 她已为 Jiro 破过一次藏身规矩。 证据：—
  - **提示** B5 为什么这样写（越权）：写「全书对那件事唯一一次正面陈述」；ch29 还有当众命名。 证据：text/ch29_29_kasians_birthday.txt
- 跨章/数字/施事专项：本章无此类断言命中。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
