# ch10 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 「他自己开口要来借住、不是 Anselm 邀请」 | `text/ch10:44` 邻域 "Well, here is the thing, he didn't. It was Sir Nigel's idea." | 一致 | 通过 |
| 「白厅走廊上暗示要找清静地方写书」 | `text/ch10:44` 邻域 "hallways of Whitehall…looking for a quiet place to work on his book" | 一致 | 通过 |
| 「战时生意纠葛、闹翻、有官方调查」 | `text/ch10:56` 邻域 "some official inquiry into the whole sorry business" | 一致 | 通过 |
| 「职衔是工业联络事务司长」 | `text/ch10:92` 邻域 "Director of Industrial Liaison Affairs" | 一致（md 未逐字引职衔，是转述） | 通过 |
| 「工作内容是阻止工业机密外流」 | `text/ch10:92` 邻域 "stop industrial secrets from leaking out of the country" | 一致 | 通过 |
| 「她先笑出声再脸红转窗」 | `text/ch10:110` 邻域 | 一致（blushed / turned her face to the window 逐字） | 通过 |
| 「Bellamy 最可疑」 | `text/ch10:230` 邻域 "Mr. Bellamy is the most likely candidate" | 一致 | 通过 |
| 「昨天脸色惨白」 | 本章查无 `pale`；`text/ch05:188` 有 ghostly pale | 时间标注错 | 提示 |
| 词汇 9 条例句 | 逐条 `in text/ch10` 9/9（check_vocab FAIL 0） | 成立 | 通过 |

## 已核实为正确
- `text/ch10_chapter_10.txt:44` 「he didn't」的指代对象是「Sir Anselm 邀请」，md 原句 3 的中文理解补了「不是他请的」，未把否定指向 Nigel 提出。
- `text/ch10_chapter_10.txt:110` 「Ha!」后的问号与感叹号在 md 引语里逐字保留，未改成单问号。
- `text/ch10_chapter_10.txt:277` 收尾两句的主语都是 "they"（Daley 的话），md 原句 8 中文理解写作「它」（指那些话），指代未错。
