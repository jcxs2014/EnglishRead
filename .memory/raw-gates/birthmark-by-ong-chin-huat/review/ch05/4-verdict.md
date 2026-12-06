# ch05 · T3 判定表

- 章：`ch05 one of you will stay.md`；原文 `text/ch05_chapter_5_kah_lai.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 39 | ✅ | ✅ 电话里孩子被说成可转让、她接受双胞胎为观音所赐 | 说话的是陌生人；承受的是她 | 通过 |
| 原句 2 | 26 | ✅ | ✅ 不立刻回答、目光越过肩膀、“我们谈过” | 回答的是 Ah Keong；问的是 Kah Lai | 通过 |
| 原句 3 | 36 | ✅ | ✅ 两个婴儿难分、只有一处印记 | 被观察的是两个婴儿；观察者是母亲 | 通过 |
| 原句 4 | 19 | ✅ | ✅ 擦手、厨房门口、听着风扇、明天少一个女儿 | 属于的主语是女儿；占有者是母亲 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 双胞胎是观音的馈赠 | `text/ch05_chapter_5_kah_lai.txt:7` “She had accepted the twins as Kwan Yin’s offering.” | 成立 | 已核实为正确 |
| 她排行第六 | `text/ch05_chapter_5_kah_lai.txt:31` “She had grown up the sixth child in a crowded household” | 成立 | 已核实为正确 |
| 拇指大的印记 | `text/ch05_chapter_5_kah_lai.txt:49` “a mark of pigment no larger than a thumbprint” | 成立 | 已核实为正确 |
| 明天会少一个女儿 | `text/ch05_chapter_5_kah_lai.txt:64` “tomorrow, one of her daughters would no longer belong to her.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–39）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她早就料到会这样」：`text/ch05_chapter_5_kah_lai.txt:31` 原文 “She had expected nothing different.”，属实。
- 「叙事者没有说胎记长在哪个孩子身上」：`text/ch05_chapter_5_kah_lai.txt:49` 只写 “on one small body”，确实未点名，分析属实。
