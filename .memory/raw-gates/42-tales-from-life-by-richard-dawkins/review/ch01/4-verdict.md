# ch01 Haeckel’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问（谁做的 / 谁的 / 谁说的），数字/专名回 `text/ch01_haeckel_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | “德国达尔文”称号；魏斯曼更有资格；更像德国赫胥黎；欧洲大陆最敢言 | 对：三称号并置 | 均在引语内 | “章首先给坐标、再用 although 限定”判断准确 | 说话人=Dawkins（in my opinion）；Haeckel 为被评价者 | 正确 |
| 2 | 社会达尔文主义、种族优越论、重演律 | 对：三桩污点 | 均在引语内 | “最重的一刀/为分开评价立前提”与原文 `unfortunately` 语气相符 | 施事=Haeckel embraced/went overboard；Dawkins 评价 | 正确 |
| 3 | 结巴英语、互听不懂、对视大笑 | 对：语言失败的喜剧 | 均在引语内 | “把德国达尔文还原成会紧张的年轻人”判断合理 | 施事=Haeckel jabbering / Darwin 说话 / They 笑 | 正确 |
| 4 | 艺术家；影响克里姆特、蒙克；Binet 的世博正门取自放射虫 | 对：艺术价值外部验证 | 均在引语内 | “艺术价值抬成公共事实”判断有 `are said to have influenced` 支撑 | Klimt/Munch 为受影响者；Binet 为设计者；Haeckel 为灵感源 | 正确 |
| 5 | 100 幅图版；挑选并补充；恰好 42 | 对：选材与体例 | 均在引语内 | “42 不是先定数字再凑”与 `When I counted these` 相符 | 施事=Dawkins 挑选/计数；“my Darwinian bestiary” | 正确 |

## 汇总

- **阻断 0**。
- **提示 3（不修）**：三到四小时睡眠、达尔文 1868 年同类错误、海克尔命名新种与专著群，均为选择性精读的取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 5/5 块引语逐字命中 `text/ch01_haeckel_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 5/5 块四对语义对位；施事三问无倒置、无错挂；“德国罗威纳犬”经核原文为 `German rottweiler`，事实无误。
- 概览字符数 6,350 与 `wc -m` 一致；论证结构 6 条证据全部可回原文；可质疑处 3 条各有原文依据（`Neither Huxley nor Haeckel…`、`At a rough estimate`、`W. Bölsche’s 1906 biography`）。
- 词汇三档 12 条例句逐条 `grep -c` 命中本章 text。
- 章号：导论章无编号、H1 `# Haeckel’s Tale`，与 md 文件名 `ch01` 的映射符合全库约定。
