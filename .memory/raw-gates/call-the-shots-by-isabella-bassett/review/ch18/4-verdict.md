# ch18 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 「那声枪是 Keeling 放的、是信号」 | `text/ch18:125` "That was Miss Hopkins' signal… It was Mr. Keeling who fired that shot." | 与原文一致，但 md 一句话概括把「给自己做不在场证明」安给这声枪 | **阻断（编/错）** |
| 「把消音枪藏在袖子里」 | 全库 `grep sleeve` 仅 `text/ch03:71` shirtsleeves；`text/ch18:146` 枪丢在灌木丛、戴手套 | **查无** | **阻断（编）** |
| 「未申请专利的发明留给 Liverseed」 | `text/ch18:44` "left all his un-patented inventions to her" | 一致 | 通过 |
| 「几乎听不见、不如一个喷嚏」 | `text/ch18:83` 邻域 | 一致 | 通过 |
| 「五分鐘的窗口（后门离开 Bellamy 到 4:15 电话）」 | `text/ch18:146` 邻域 | 一致 | 通过 |
| 「她临时起意给自己加散步戏」 | `text/ch18:140` "you thought you'd be clever and give yourself an alibi with Mr. Bellamy" | 一致 | 通过 |
| 「图纸是无线电操控飞机、空军嫌荒唐」 | `text/ch18:212` 邻域 | 一致 | 通过 |
| 词汇 9 条例句 | 逐条 `in text/ch18` 9/9（check_vocab FAIL 0） | 成立 | 通过 |

## 已核实为正确
- `text/ch18_chapter_18.txt:44` 「un-patented inventions」→ md 原句 4 译「未申请专利的发明」，未译成「未发表的图纸」。
- `text/ch18_chapter_18.txt:146` 「gloves to tea」是免指纹的手段，md 未另编「手套藏在手包里」之类细节。
- `text/ch18_chapter_18.txt:212` 「a radio-controlled airplane」→ md 原句 9 与读者提示（1927 年）与 `text/ch01:15` "The English Countryside, 1927" 一致。
