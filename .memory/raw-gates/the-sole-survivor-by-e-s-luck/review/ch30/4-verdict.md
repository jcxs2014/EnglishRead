# R4/R5 判定表 · ch30

覆盖：R1 盲读 8 条 → R3 → R4 逐块 14/14。

## 施事三问（每块）
- B1：主语=Hamilton 余部炸路障；受事=John/Claire；归属/说话人=Hamilton=救援者；结论=正确。
- B2：主语=Hamilton 说明来意；受事=两人；归属/说话人=Hamilton=说明者；结论=正确。
- B3：主语=手下抬担架；受事=Claire；归属/说话人=手下=转运者；结论=正确。
- B4：主语=装甲车穿交火；受事=两人；归属/说话人=司机=运输者；结论=正确。
- B5：主语=Hamilton 推 Claire 入医院；受事=Claire；归属/说话人=Hamilton=护送者；结论=正确。
- B6：主语=Kimmy 诊断左肺；受事=Claire；归属/说话人=Kimmy=诊断者；结论=正确。
- B7：主语=Kimmy 说明物资匮乏；受事=伤员；归属/说话人=Delta=断供者；结论=正确。
- B8：主语=Kimmy 反驳 John；受事=John；归属/说话人=Kimmy=回应者；结论=正确。
- B9：主语=Kimmy 解释 CPR 断肋；受事=John；归属/说话人=Kimmy=说明者；结论=正确。
- B10：主语=Kimmy 缝合 John；受事=John；归属/说话人=Kimmy=治疗者；结论=正确。
- B11：主语=Gizzi 关追踪器；受事=Claire；归属/说话人=Gizzi=行动者；结论=正确。
- B12：主语=Ayanna 讲白玫瑰词源；受事=John；归属/说话人=Ayanna=说明者；结论=正确。
- B13：主语=Ayanna 让三人回家；受事=John/Claire/Kimmy；归属/说话人=Ayanna=决定者；结论=正确。
- B14：主语=Kimmy 回吻 Ayanna；受事=Ayanna；归属/说话人=Kimmy=告别者；结论=正确。

## 跨章 / 数字 / 第一次 / 唯一
- 三日马程：It’s three days on horseback. → text/ch30_30_john.txt:190。
- Ghost 两日：Ghost can make it in two, if I push her hard. → text/ch30_30_john.txt:193。
- 最后一行四词：If she survived this. → text/ch30_30_john.txt:325。

## 断定
| 断言 | 证据（text:行 + 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| F1/F2/F4/F7/F8 关键节点未入块 | text/ch30_30_john.txt:17 “they blew it up” / :32 “lift Claire onto the stretcher” / :96 “makeshift field hospital” / :217 “I just needed stitches” / :265 “then you have to go”；原文：“As it turned out, the last of Hamilton’s crew had made it to the Order’s blockade, and rather than waste time fighting their way through, they blew it up. I remembered what Claire had said about the vault being bomb-proof, and I half-carried, half-dragged her in there to shelter us.” | 补 B1/B3/B5/B10/B13 | 阻断 |
| B7 中文含块外 sterile environment | text/ch30_30_john.txt:181 “And without a sterile environment, the risk of infection is high.”；原文：“Kimmy paced in a circle. “I don’t have the things I’d need. The Delta has been starving the White Rose of medical supplies on purpose. We don’t have much more than the basics, and now adding civilian casualties into the mix…there’s not enough to go around. And without a sterile environment, the risk of infection is high.”” | 收窄到断供与伤员超额 | 阻断 |
| B6 why 把病因归到 CPR，引语只到断肋 | text/ch30_30_john.txt:142 “one of your broken ribs punctured it”；原文：““Your left lung has collapsed,” she said, and my stomach dropped. “There’s no entrance wound, so my guess is that one of your broken ribs punctured it. That’s why you’re having trouble breathing.”” | 改为断肋刺肺的新危险 | 阻断 |
| B12 why 编造 Julius 长子对照 | /usr/bin/grep -Rni -E 'Julius.*(eldest\；原文：“text/ch30_30_john.txt:272 Because my mother loved them. She told me that in the Old World, white roses symbolized purity in the face of evil, and resistance to oppression and violence. I’ve never forgotten it.” | firstborn\ | oldest)\ | (eldest\ | firstborn\ | oldest).*Julius' text；输出空，rc=1 | 删除整项无据对照 | 阻断 |
| B8 原对话 5 句 | text/ch30_30_john.txt:199 “That there’s no hope? That I have to sit here and watch her die?”；原文：““So, what then, Kim?” I demanded, temper flaring. “What are you telling me? That there’s no hope? That I have to sit here and watch her die?”” | 改取 Kimmy 同段三句回应 | 阻断 |
| B13 原 Ayanna 台词 5 句 | text/ch30_30_john.txt:313 “So, you should go. All of you.”；原文：““It is,” Ayanna murmured, in a way that felt way too intimate for an audience. “All things are a risk. But this is her best chance. So, you should go. All of you.”” | 改取 line265 三句，保留回家与 Kimmy 同行 | 阻断 |
| F3 医院封锁源段五句，任何三句不足 30 词 | text/ch30_30_john.txt:35 “The Order has it blocked off.” | 导航保留，不硬凑 | 提示 |
| F6 三日/两日分属自然段，不能跨段缝合 | text/ch30_30_john.txt:190 “It’s three days on horseback.” / :193 “Ghost can make it in two” | 导航与 B8 提示保留 | 提示 |

## 已核实为正确
- 左肺塌陷：`Your left lung has collapsed` 原文“text/ch30_30_john.txt:142”。
- 追踪关闭：`finally disabled the tracking beacon` 原文“text/ch30_30_john.txt:244”。

结论：**逐字 14/14 / 对应 14/14 / 形态 14/14 / 断言（阻断 7 · 提示 2 · 假红 0 · 跳过 0）**。

已核实为正确
