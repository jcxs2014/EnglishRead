# ch01 R5 判定表
| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 块1-3 引语逐字且分析对应 | text/ch01_prologue.txt:14,20,32（chapter.sh --json 全 ok） | 引语与中文理解主谓一致（fog/he/woman） | 正确 |
| 块4 中文理解含引语外 L44 | text/ch01_prologue.txt:44 "But nowadays his charms were as sullied as his magic." | 超出本块引语 | 阻断（对应） |
| 关键词 sullied | text/ch01_prologue.txt:44（不在块4引语内） | 本章有、本块无 | 提示（升对应问题） |
| 杀戮决心三句无块 | text/ch01_prologue.txt:47,50,53 | 总结称已成形但无块承载 | 阻断（漏） |
| 守卫纠正句无块 | text/ch01_prologue.txt:26 "Not gathered...Guarded...blades strapped" | 未精读 | 提示偏阻断（漏，见diff） |
四组数：逐字 ok（2-machine verdict ok，0>100词）/ 对应 阻断1 / 形态 ok / 断言 无编造。
## 已核实为正确
- 块3「红发女人仰头大笑…书即生命丝线」：text/ch01_prologue.txt:32 "throw her head back as she cackled...threads of his life were sewn" 与 md 一致，不得改。
- 块1「先听后见」：text/ch01_prologue.txt:14,17 与 md 一致。
说明：POV 窥者身份原文未命名，md 不指名正确；总结「已经成形」须待补块或改措辞，见修复指令。
