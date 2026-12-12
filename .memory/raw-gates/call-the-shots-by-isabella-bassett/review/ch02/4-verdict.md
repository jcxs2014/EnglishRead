# ch02 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 原句 2 的「手枪声音在乡间太陌生」归属 Ogden | `text/ch02_chapter_2.txt:29-33`："was no hunting rifle. It was a handgun."（Garner）→ "Yes, indeed…" Miss Ogden concurred… "A handgun sounds so foreign in the countryside." | md 中文理解/分析把引言归于 Ogden，并把「手枪」判断留给一句话总结里的 Garner，两者不串 | 通过 |
| 原句 4「一个在古树这一侧、一个在那一侧」 | `text/ch02:62` "each on one side of the ancient tree" | 一致 | 通过 |
| 原句 6「fogging of the gaze / only candidate / appropriated」 | `text/ch02:110` 邻域 | 一致；appropriated 译「搬来的」正确 | 通过 |
| 原句 7「clear eyes 挨个看我们」 | `text/ch02:197` "his clear eyes examining each of us in turn" | 一致 | 通过 |
| 块 3「Miss Liverseed 人如其名」 | `text/ch02:36` "lived up to her name by being of a rather sour and dour disposition" | 一致 | 通过 |
| John 解释躲枪一句未入 md | `text/ch02:107` "we thought someone was shooting at us" | 提示：可补，非阻断 | 提示 |
| 词汇 9 条例句 | 逐条 `in text/ch02` 校验 9/9 命中（check_vocab FAIL 0） | 成立 | 通过 |

## 已核实为正确
- `text/ch02_chapter_2.txt:66` 邻域写 Sir Nigel 是「another of Sir Anselm's distant relatives, in the Home Office」→ md 读者视角提示「远亲、在内政部任职」，与原文一致，不是编者补设定。
- `text/ch02_chapter_2.txt:11` "sprinted away like a young lamb, demonstrating once again why she had won so many of the games on May Day" → md「像只小羊羔似的蹿出去…五月节赢下那么多场比赛」，逐字对应。
- `text/ch02_chapter_2.txt:107` John 说 "we thought someone was shooting at us" → md 读者视角提示「两人听见枪声后躲了起来」，方向正确（躲，不是被击中）。
