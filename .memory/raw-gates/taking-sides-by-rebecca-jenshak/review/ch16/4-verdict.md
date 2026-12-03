# ch16 判定表

| 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|
| 块1 拒绝回去当助理、喜欢教书 | text/ch16_chapter_15.txt:19-25 | ✓ | — |
| 块1 提示「第一次把喜欢说成理由」 | 已收紧措辞 | ✓ | 提示 |
| 块2 两种执教风格、需要 inspiration | text/ch16_chapter_15.txt:70-80 | ✓ | — |
| 块3 「等不及见你」与脸红 | text/ch16_chapter_15.txt:160-175 | ✓ | — |
| 块4 「Charming」称呼 | text/ch16_chapter_15.txt:209 | ✓ | — |
| 块4 提示「第一次起昵称」 | ch15 已有 Prince Charming（text/ch15_chapter_14.txt:109） | ✗ 已改为「第一次直接称呼」 | 阻断 |
| 块序 / 形态（R2） | chapter.sh --json；order | ✓ | — |
| 漏：Houston 三连败/门将/行程 | 3-diff | 提示 | 不修 |

## 已核实为正确

- 「三连败」确在原文：`text/ch16_chapter_15.txt:34`（third loss in a row）。
- 「Charming」确为本章首次直接称呼：`:209`。
- 「never understand」是她对 Victor 的判断，不是 Victor 的原话：`:20`。
