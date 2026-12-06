# ch46 · T3 判定表

- 章：`ch46 just coffee.md`；原文 `text/ch46_chapter_46_nicole.txt`
- R1 素读：`1-suread.json`（独立子代理，只读 text；6 条事实，锚点经字符区间核验全命中）
- R2 机器层：`2-machine.json`（verdict=ok；3 块 / 3 片段 / segment_miss=0）
- R3 对账：`3-diff.md`
- 覆盖：**全章 3/3 块逐块 R4**

## R4 逐块对应（全量 3/3）

| 块 | 词数 | ��语逐字 | 中文在讲本块引语 | 施事三问（主语/受事/归属） | 档位 |
|---|---|---|---|---|---|
| 原句 1 | 29 | ✅ | ✅ 荒唐、撞脸常见、好奇不必行动 | 说服者是她；被说服的是自己 | 通过 |
| 原句 2 | 34 | ✅ | ✅ 抢先发送、扣下手机、心跳过重、这很荒唐 | 发消息的是她 | 通过 |
| 原句 3 | 23 | ✅ | ✅ 本该松口气、反而久坐、沉默更不安 | 感受者是她 | 通过 |

## R5 判定表

| 断言 | 证据（text 文件:行 ＋ 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| 她与许多连姓都不熟的男人来往 | `text/ch46_chapter_46_nicole.txt:28` “men whose last names she barely knew.” | 成立 | 已核实为正确 |
| Li Yen 周日早上有空 | `text/ch46_chapter_46_nicole.txt:37` “I’m usually free Sunday mornings.” | 成立 | 已核实为正确 |
| 匿名邮件停了 | `text/ch46_chapter_46_nicole.txt:43` “the anonymous emails had stopped.” | 成立 | 已核实为正确 |
| 约在 Bangsar | `text/ch46_chapter_46_nicole.txt:43` “a cafe in Bangsar” | 成立 | 已核实为正确 |

## 分组计数（只报四组）

- **逐字**：3/3 块整串命中，查无 0（3 片段逐条回查，segment_miss=0）
- **对应**：阻断 0，提示 0
- **形态**：阻断 0（导航 5 项 · 4 子项 · 编号连续 · 块词数 23–34）
- **断言**：阻断 0，提示 0，未核 0

## 已核实为正确

- 「她立刻拿起手机，又气自己拿得太快」：`text/ch46_chapter_46_nicole.txt:34` 原文 “Nicole picked it up immediately, annoyed with herself for doing so.”，属实。
- 「她对自己说只是喝咖啡」：`text/ch46_chapter_46_nicole.txt:22` 原文 “Just coffee.”，属实；但结尾又写 “It was just coffee.”，说明她并不完全相信。
