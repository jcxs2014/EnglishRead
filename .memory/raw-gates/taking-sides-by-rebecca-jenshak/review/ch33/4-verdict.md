# ch33 判定表

| 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|
| 块1 Jenny 怀孕时也混吃 | text/ch33_chapter_32.txt:24 | ✓ | — |
| 块2 她扔手机、否认 | text/ch33_chapter_32.txt:88 | ✓ | — |
| 块3 房子=第二次机会 | text/ch33_chapter_32.txt:321 | ✓ | — |
| 块4 Victor 说 Conrad 自大、有人庆祝 | text/ch33_chapter_32.txt:315 | ✓ | — |
| 块5 她领悟「只有她」 | text/ch33_chapter_32.txt:332 | ✓ | — |
| 块6 「你嫉妒的是支持」 | text/ch33_chapter_32.txt:342 | ✓ | — |
| 块7 「我在这儿」「对不起」 | text/ch33_chapter_32.txt:400 | ✓ | — |
| 块8 两条粉线 | text/ch33_chapter_32.txt:534 | ✓ | — |
| 引语行外层引号 | 8 块全部缺开头 `"`、尾部多 `"` | ✗ 已补正；chapter.sh rc=0、verbatim 8/8 | 阻断 |
| 块序 / 形态（R2） | structure.py order 0 缺陷；chapter.sh --json | ✓ | — |

## 已核实为正确

- 房子「second chance」是 Whitney 说：`:321`。
- Victor 的嫉妒不是技巧赛输赢，而是「有一群人庆祝」：`:315-332`。
- 「两分钟计时器」确在原文：`text/ch33_chapter_32.txt:~600`（I set a timer on my phone for two minutes）。
