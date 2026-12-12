# ch07 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| Anselm「够时间跑到小屋再回来」 | `text/ch07:11` 同段第二句："John had admitted that Sir Anselm had been gone long enough to have had time to nip to the cottage and back." | 引语止于 `a few minutes.`（句子完整），md 分析用到了下一句的「换算」——引语未覆盖该半句 | 提示（可延长引语，但 +17 词会到 79 词，需同时替换） |
| 「发掘队无一人缺席、无人与死者有联系」 | `text/ch07:65` 邻域（Salter 语） | md 原句 4 逐字；`no one was missing` + `no connection` 两条都保留 | 通过 |
| Peter 的证词「没见他用过，只见鼓着」 | `text/ch07:98` | 一致 | 通过 |
| 「Salter 什么都没听见」 | `text/ch07:128` | 一致，且 md 补「Peter 的耳朵更年轻」是叙述者原话 | 通过 |
| 原句 9 三问 | `text/ch07:224` | 一致 | 通过 |
| 词汇 9 条例句 | 逐条 `in text/ch07` 9/9（check_vocab FAIL 0） | 成立 | 通过 |

## 已核实为正确
- `text/ch07_chapter_7.txt:11` 引语止于句号，**不是**截断半句（下一句独立成句「After some questioning…」），与 ch01 第 4 块的问题性质不同。
- `text/ch07_chapter_7.txt:38` Sir Nigel 生前多次到发掘现场，md 原句 5「先是村里，现在是发掘点」有据。
- `text/ch07_chapter_7.txt:224` Liverseed 绕开草地的三问：md 未把她写成「已确证跟踪」，只写「想不通」，与原文疑问语气一致。
