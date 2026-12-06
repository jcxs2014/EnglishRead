# ch03 · T3 判定表

- 章：`ch03 two girls.md`；原文 `text/ch03_chapter_3_kah_lai.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；8 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；4 块 / 4 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 4/4 块逐块 R4**

## R4 逐块对应（全量 4/4）

| 块 | 词数 | 引语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 19 | ✅ | ✅ 够用、为一人准备、没想到两个 | 主语是他们（Kah Lai 与 Ah Keong）；准备的对象是一个孩子 | 通过 |
| 原句 2 | 39 | ✅ | ✅ 性别不可控、来什么接什么、夜里求男 | 祈祷的是她；请求的对象是尚未出生的孩子 | 通过 |
| 原句 3 | 26 | ✅ | ✅ 护士说双喜、母亲明白是两个女孩 | 说话的是护士；明白的是母亲 | 通过 |
| 原句 4 | 36 | ✅ | ✅ 同意后向摊主提送养、生存非残忍 | 同意由 Ah Keong 给；执行与承受的是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 没钱做超声波 | `text/ch03_chapter_3_kah_lai.txt:25` “There was no ultrasound. The cost was indulgent.” | 成立 | 已核实为正确 |
| Ah Keong 是送货司机 | `text/ch03_chapter_3_kah_lai.txt:46` “Ah Keong’s assured wages as a delivery driver” | 成立 | 已核实为正确 |
| 距出生两个月 | `text/ch03_chapter_3_kah_lai.txt:58` “Only two months had passed since the birth.” | 成立 | 已核实为正确 |
| 只念到小学六年级 | `text/ch03_chapter_3_kah_lai.txt:10` “For Kah Lai, school had ended at standard six.” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：4/4 块整串命中，查无 0（4 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 19–39）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「三层无电梯公寓」：`text/ch03_chapter_3_kah_lai.txt:16` 原文 “rented a small flat in a three-storey walk-up”，属实。
- 「她只念到小学六年级」：`text/ch03_chapter_3_kah_lai.txt:10` 原文 “school had ended at standard six”，属实。
- 「同意是 Ah Keong 给的，执行落在她身上」：`text/ch03_chapter_3_kah_lai.txt:52` 原文 “With Ah Keong’s consent, she mentioned quietly…”，施事方向正确。
