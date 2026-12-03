# ch09 判定表

| 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|
| 块1 规矩源自童年队内经历 | text/ch09_chapter_8.txt:30-36 | ✓ | — |
| 块2 一周客场、禁令解除再见 | text/ch09_chapter_8.txt:60-70 | ✓ | — |
| 块3 走廊球衣、误以为她崇拜 Victor | text/ch09_chapter_8.txt:124-136 | ✓ | — |
| 块4 「He’s my brother」为章末 | text/ch09_chapter_8.txt:145-150 | ✓ | — |
| 块4 提示「章末不写他的反应」 | 章末确为她的台词，他的反应在 ch10 | ✓ | — |
| 块序 / 形态（R2） | chapter.sh --json；order | ✓ | — |
| 漏：初夜与打趣 | 3-diff | 提示 | 不修（不引露骨段落） |

## 已核实为正确

- 球衣挂在走廊：`text/ch09_chapter_8.txt:124`（framed jersey hanging in the hallway）。
- 她答「He’s my brother」前确有 `lets out a breath`：`:150`。
- 「potential girlfriend」是她的原词：`:30`。
