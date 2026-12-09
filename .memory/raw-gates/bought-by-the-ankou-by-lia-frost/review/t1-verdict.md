# T1 自检 · bought-by-the-ankou-by-lia-frost

抽样章（先定后读）：**ch01、ch06、ch10、ch15、ch19、ch24** —— 24 章按 1/4 取 6 章（17–40 档），首末必含，其余按 23/5≈4.6 等距取。

## 机器层（完工基线）

- `gate.sh` **EXIT=0**：24 md / 24 text，偏移 +0，少写 0；引文 191/191（--full）；总览 70/70；完整干净文件 27/27。
- `chapter.sh` 24/24 **rc=0**；`overview.py lint` 3 篇 0 阻断 0 提示。
- `assertion_scan.py` 418 行候选（①21 / ②139 / ③204 / ④29 / ⑤12 / ⑥13），**全量人读**，逐条回 text 取证。
- 抽样章 `suread.json` 全部复验：锚点 7/7、8/8、13/13、15/15、15/15、14/14 全命中。

## 查出的缺陷与整改（全部已修，复跑绿）

### A. 相对章号错指（14 处，阻断级）

| 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|
| ch01 导航 | 主角两人「下一章」才出场 | Enora 到 ch02、Riwal 到 ch03 | ch02 首行 ENORA / ch03 金面具男人出场 |
| ch04 读者提示 | 下一章「跳到拍卖之后」 | 下一章就是拍卖当天 | ch05 全章为拍卖日 |
| ch05 读者提示 | 习惯「从第一章延续」 | 从 ch02 延续 | ch01 无人物对白；ch02 有「almost」等短句 |
| ch09 读者提示 | 名字「下一章」才会被叫出 | 直到 ch12 | 「Riwal，Take it off」在 ch12 |
| ch09 读者提示 | 「下一章」为不问付出代价 | 后文 | 代价在 ch11 信与 ch18 才显形 |
| ch09 读者提示 | 「下一章」开始过日子 | ch10 起 | ch10 已是婚后日常 |
| ch11 读者提示 | 无钟出门是「下一章开头」 | 后文交代 | ch12 开头是第十天，不是那一夜 |
| ch12 读者提示 | 「下一章」她采取行动 | ch14 | 她上车同行在 ch14 |
| ch12 读者提示 | 「下一章起」改称呼 | 从本章起 | ch12 双方已互称名字 |
| ch16 叙事手法 | 回到「第一章」的铸坊 | 回到 ch02 | 铸坊首现 ch02；ch01 是世界设定页 |
| ch16 读者提示 | 「下一章」会打破或解释 | 后文 | ch17 仍是三夜无事 |
| ch18 读者提示 | 未说出口的回应是「下一章」伏笔 | 后文 | ch19 未回收，ch22 才回收 |
| ch22 叙事手法 | 结尾回到「第一章」的铸坊声学 | 回到 ch11 | 拍手听声首现 ch11 |
| 00_金句 ② | 「全书第一章正文开场」 | ch02 开场 | ch02 是首个叙事章 |

### B. 事实/时间/关系错（9 处，阻断级；T2 全扫发现）

| 位置 | 改前 | 改后 | 原文依据 |
|---|---|---|---|
| ch23 一句话概括/总结 | 「一个月后」Corentin 进沼泽 | 一周后 | 「It has been a week, and I have carried three people.」 |
| ch24 一句话概括/总结 | 「一年后的日常」 | 次年春到夏的日常 | 白发在 March；八月才是一年后 |
| 00_概述 | 一对夫妇带祖母上门 | 一家人 | 原文只说 a family（woman/man/child），未称夫妇 |
| 00_概述 | Corentin 的理由「只有一个」 | 只有两个 | 原句并列「furnace」与「truly my Nora」 |
| ch05 分析 | 「全书第一次」把爱换算成月份 | 又一次 | ch02「A bell buys weeks. A bride buys a year.」在前 |
| ch08 分析 | 「这面镜子是宅子里唯一的镜子」 | 窗玻璃（他 keep no mirror） | 「I keep no mirror in this house... reflection in the glass」 |
| ch20 分析 | 怪物「先看他再看他」 | 先看他再看我 | 「looks at him, and then at me」 |
| ch23 分析 | 「这栋房子四百年没死过人」 | 从没有死过人 | 殓布句只说 the dead this house has never had，未给年数 |
| ch15 分析 | 「两人第一次以夫妻相称」 | Riwal 第一次称她 my wife | 本章只有他说「My wife」，Enora 未称丈夫 |

### C. 分析层行内英文（6 处，提示级→已修）

`no word for what he is` / `eyes black all the way across` / `his voice does not carry` / `nothing arranged for me` / `hand on the warm place` / `not the one who carries you` —— 均为引语的压缩改写，已改为逐字子串（`a word for what he is`、`black all the way across`、`they do not carry`、`nothing about him is arranged for me`、`the warm place`、`the one who carries you`）。

### D. 逐字错误（门禁先抓到，已修）

- ch20 原句 3：`the wall on the other` → `the wall is on the other`（漏 `is`，structure 逐段取证判红）。

## 总览三篇人判

- 00_概述：8 段梗概 + 3 主题 + 3 人物弧光；逐条回 text 核对时间、金额、亲属、谁做的。
- 00_金句精选：29 条（31 个引语段），圈码唯一、无重复文本；`verify_overview_quotes` 70/70。
- 00_情感节点：9 个节点，每节点 2–3 句引语；节点时间线（八月拍卖→九月诱饵→次年三月白发→八月祖母）已校正。

## 判定

- 阻断级 **23 条**（A 14 + B 9），提示级 6 条，全部整改；复跑 `gate.sh` **EXIT=0**、总览 70/70、24 章 `chapter.sh` rc=0。
- 因阻断 ≥3 且「相对章号」同一成因跨 8 章，**已按 T2 口径全量复扫 assertion_scan 418 行并全修**；残留 0。
- 读了哪些候选行：①21 / ②139 / ③204 / ④29 / ⑤12 / ⑥13，共 **418 行**；另读总览三篇全篇与 6 章抽样正文。
- **T1 为同会话自检**（写作方读自己的稿），不是异会话验收；T3 深审未做（待用户发起）。
