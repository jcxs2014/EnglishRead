# ch18 对账（R3：漏 / 编 / 错）

素读：`1-suread.json` 8 条（8/8）｜机器层：`2-machine.json` rc=0（9 块）

| # | 素读事实 | md 落点 | 判定 |
|---|---|---|---|
| 1 | 冒名 Keeling 屋外被按倒 | 原句 3、一句话总结 | ✅ |
| 2 | 遗嘱附录把未申请专利的发明留给 Liverseed | 原句 4 | ✅ |
| 3 | 消音枪在灌木丛、几乎听不见 | 原句 5、6 | ✅ |
| 4 | 四点刚过那声枪响是 Keeling 放的、作信号 | 原句 6 邻域，**一句话概括写错归属** | ❌ 见下 |
| 5 | Hopkins 与 Keeling 同谋断言 | 原句 7 邻域、一句话总结 | ✅ |
| 6 | 4:10 已潜伏小屋、女仆听见的窸窣是她 | 未入 md | 提示 |
| 7 | Hopkins 被探长带走 | 未入 md | 提示 |
| 8 | 图纸是「无线电操控飞机」、空军嫌荒唐 | 原句 9 | ✅ |

**编 / 错**：**1 阻断**——`ch18 the papers and the schoolmistress.md:9` 一句话概括写「把消音枪**藏在袖子里**、用一声『示警枪』给自己做不在场证明的 Hopkins 小姐」：
- 「藏在袖子里」全书查无。`grep -rn "sleeve" text/` 只命中 `ch03:71` 的 "In his shirtsleeves"（Bellamy 卷袖子）；`text/ch18:146` 明写 "Then you dropped the gun in the bushes… you were wearing gloves to tea, so there were no fingerprints"。
- 「用一声『示警枪』给自己做不在场证明」归属错：`text/ch18:125` "It was Mr. Keeling who fired that shot… he had an alibi"——那声枪是 Keeling 放的、是给 Hopkins 的**信号**；Hopkins 的不在场证明是她自己临时拉 Bellamy 散步（`:140` "you thought you'd be clever and give yourself an alibi with Mr. Bellamy"）。
**改后建议**（同一句内替换）：「真正的凶手不是那个「侄子」，而是靠一声由 Keeling 放出的『示警枪』当行动信号、又临时拉 Bellamy 散步给自己做不在场证明的 Hopkins 小姐」。

**漏**：0 阻断，2 提示（4:10 潜伏与窸窣归属、Hopkins 被带走）。
