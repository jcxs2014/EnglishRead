# ch07 判定表

| 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|
| 块1 最糟主意、想吐、抖腿 | text/ch07_chapter_6.txt:19-23 | ✓ | — |
| 块2 第一次看她的次数、紫 Converse | text/ch07_chapter_6.txt:31-40 | ✓ | — |
| 块2「三句里两句是外貌」 | 该段四句、后三句写外貌 | ✗ 已改「四句里三句」 | 阻断 |
| 块3 欠解释、catch-22 | text/ch07_chapter_6.txt:55-60 | ✓ | — |
| 块3「唯一时间刻度」 | :157 另有 twenty minutes | ✗ 已改「最明确…另有二十分钟」 | 阻断 |
| 块4 提前三步推演失败 | text/ch07_chapter_6.txt:75-90 | ✓ | — |
| 块序 / 形态（R2） | chapter.sh --json；order | ✓ | — |
| 漏：座位/比分/D-Low 计划细节 | 3-diff | 提示 | 不修 |

## 已核实为正确

- 全章未出现叙述者姓名（`/usr/bin/grep -n "Conrad\|Shep" text/ch07_chapter_6.txt` → 0 命中，退出码 1），块1「名字一概没给」成立。
- 「紫色 Converse」确为初次约会那双：`text/ch07_chapter_6.txt:35`（same purple Converse from our first date）。
