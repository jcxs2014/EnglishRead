# ch01 判定表

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| 块1 引语逐字 | text/ch01_prologue.txt:15-18 | ✓ | — |
| 块1「Victor 先动手伤人」 | text/ch01_prologue.txt:18（high-sticking me in the face） | ✓ | — |
| 块2 双向对骂归属（Shepard→Victor→Victor） | text/ch01_prologue.txt:28-38 | ✓ | — |
| 块3 三球落后、剩不到一分钟 | text/ch01_prologue.txt:105-111 | ✓ | — |
| 块3 提示「休斯敦是不该走到这里的球队」 | text/ch01_prologue.txt:63（Houston was never supposed to make it this far） | ✓ | — |
| 块序 / 形态 / 引语逐字（R2） | structure.py order；chapter.sh --json | ✓ | — |
| 漏：判罚争议与教练让他喘气 | 3-diff | 提示 | 不修 |

## 已核实为正确

- 「球杆击中下巴」不是「撞倒」：`text/ch01_prologue.txt:78`「Victor clips me on the chin with the butt end of his stick」。
- 「蝴蝶形缝合贴布」在左眉：`text/ch01_prologue.txt:18`。
- 「Ticktock, Shepard」确为 Victor 原话：`text/ch01_prologue.txt:75`、`:111`。
