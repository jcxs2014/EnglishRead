# ch10 判定表

| 断言 | 证据（章:行） | 结论 | 档位 |
|---|---|---|---|
| 块1 Landon 电脑坏、学校要先赔偿 | text/ch10_chapter_9.txt:46-52 | ✓ | — |
| 块2 多笔欠费、不是第一/第二台 | text/ch10_chapter_9.txt:94 | ✓ | — |
| 块3 7 号球衣、她连日梦见 | text/ch10_chapter_9.txt:212 | ✓ | — |
| 块4 他看见球衣时的厌恶 | text/ch10_chapter_9.txt:240-246 | ✓ | — |
| 块5 没发短信=她的判决 | text/ch10_chapter_9.txt:290-300 | ✓ | — |
| 块1 提示「电脑是别人弄坏的」 | 原文无此说；ch30 只说 Taylor 弄坏他的东西 | ✗ 已改 | 阻断 |
| 块序 / 形态（R2） | chapter.sh --json；order | ✓ | — |
| 漏：测验/旧电脑/舞会邀请 | 3-diff | 提示 | 不修 |

## 已核实为正确

- 「7 号」确为 Conrad：`text/ch10_chapter_9.txt:212`。
- 「不是第一台，也不是第二台」：`:94` Or the second。
- Taylor 弄坏的是「我的东西」，不是特指电脑：`text/ch30_chapter_29.txt:106`。
