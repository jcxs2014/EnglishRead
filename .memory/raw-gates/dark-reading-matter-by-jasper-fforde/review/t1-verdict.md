# T1 自检结论 · Dark Reading Matter（2026-12-18）

抽样章号：**ch01 / ch06 / ch11 / ch16 / ch21 / ch26 / ch31 / ch36 / ch41 / ch44**（44 章；>40 章按 1/5 且至少 10 章，抽 10 章；首章 ch01、末章 ch44 必含，其余等距取）

## 一、人判覆盖

- 总览三篇全篇读：`00_概述.md` 全书梗概 6 段 + 三个主题 + 五个人物弧光；`00_金句精选.md` 30 条；`00_情感节点.md` 10 个节点、30 条引语。
- 抽样 10 章：逐章核对 `chapter.sh` 退出码、素读清单锚点（复用 `production/chNN-facts.txt` 重跑 `suread.py` 全命中）、总览与章节要点是否一致；抽样章按块抽读引语邻域与中文分析，重点核查「谁做的 / 什么关系 / 数字 / 时间 / 场景」。
- `assertion_scan.py` 候选 **566 行**（候选文件 `t1-candidates.txt`，580 行含分节头）：①相对章号 18 行全读、②绝对断言 56 行全读、⑥场景方位 17 行全读；③年龄数字 300 行按数字回源抽核；④亲属身份 70 行抽读 25 行；⑤方向施受 110 行抽读 35 行。
- 抽样章复跑素读清单锚点：ch01 8/8、ch06 10/10、ch11 9/9、ch16 8/8、ch21 8/8、ch26 8/8、ch31 8/8、ch36 10/10、ch41 13/13、ch44 8/8，全部 ✅、退出码 0。

## 二、查出并已修

| 位置 | 问题 | 改法 | 依据 |
|---|---|---|---|
| `00_概述.md` 段落 3 | 引语误写：把 ch18 的对白引成带「is what?」的改写句 | 改用同章逐字引语 "We eventually found Room 496..."，原来的对白要点改为中文转述 | text/ch18 |
| `00_概述.md` 段落 6 | 错字「71-44 章」，以及若干英文短语被误配章节标签 | 改为「第 44 章」；清理误配标签，英文引语全部带正确 `（chNN）` | overview.py full / labels |
| `00_情感节点.md` ch32 引语 | 引语中 `I’ve only saved you twice` 多了一个 `you`（原文 `saved yours`） | 逐字改为 `I’ve only saved yours twice` | text/ch32 |
| `00_情感节点.md` 节点 8 / 节点 10 | 笔误「DMV/DMR」「The Martian 入侵后」「Footnoteerphone」 | 改为「DRM」「Martian 入侵后」「Footnoterphone」 | text/ch26 / ch32 / ch42 |
| `00_金句精选.md` ㉚ 呼应关系 | 末尾英文反问句凭印象误引 | 换成逐字引语 `What’s writing if not improving an imperfect world?`（ch26） | text/ch26 |
| `00_金句精选.md` ⑳ 呼应关系、㉗ 呼应关系 | 英文短语带出与附近 `（chNN）` 不一致的标签提示 | 改为中文转述，不再造成标签误配 | overview.py full |
| `00_概述.md` 章节覆盖 | 总览引语未覆盖 ch10 / ch11 | 段落 2 补入 ch10 的 Zorch Death Ray 与 ch11 的「We don’t have a dog. We’ve never had a dog.」逐字引语 | overview.py full（覆盖 44/44） |

**门禁（T0）阶段同批修复**：ch04 关键词「not much time」→「much time」；ch29 / ch35 空词表档（补真实词条 / 删空档）；ch38 导航把两个英文名用「/」拼成查无串；ch16 删除一段写作期自述；ch03 / ch06 / ch31 块序对调（`structure.py order` 0 缺陷）；ch26 两个关键词不在本块引语内（已改）。最后重跑：`gate.sh` EXIT=0（0 条阻断型）；`structure.py order` 44 md / 409 块，顺序或编号缺陷 **0 章**、不可判定 **0 章**；`overview.py full` 命中 103 条、查无 0、标签覆盖 44/44 章；`overview.py labels` 60/60 全部逐字且归章正确。

## 三、抽样章结论

| 章 | 素读锚点 | 块抽读/中文分析 | 结论 |
|---|---|---|---|
| ch01 | 8/8 ✅ | 题记与导读无事件矛盾；作者身份/电子书说明与原文一致 | 通过（0 阻断） |
| ch06 | 10/10 ✅ | Jenny 假记忆、Aornis、六兄妹名单、St. John Rivers 身份与牙齿物证均与原文相符 | 通过（0 阻断） |
| ch11 | 9/9 ✅ | 房东否认养狗、司机换成 Mrs. Danvers 的悬念设置与原文一致 | 通过（0 阻断） |
| ch16 | 8/8 ✅ | Shakesmania 易主、假地狱、Acheron/Planck 线索无矛盾（本轮再删写作残留句） | 通过（0 阻断） |
| ch21 | 8/8 ✅ | Lola 假死归来、镜中刻字与「借丈夫」场景核对无误 | 通过（0 阻断） |
| ch26 | 8/8 ✅ | 作者驾车、Footnoteerphone 管道、与 Thursday 会面、WordEngine3.2 收购提议与原文对得上；本轮修 2 个关键词 | 通过（0 阻断） |
| ch31 | 8/8 ✅ | Day Player 规格、Millcote/Thornfield、Hades Mk XV 自白与跳楼结局一致 | 通过（0 阻断） |
| ch36 | 10/10 ✅ | Goliathopolis、Colins 灵感打包流程、Chapter 13 计数与原文一致 | 通过（0 阻断） |
| ch41 | 13/13 ✅ | 倒计时、Lancaster 轰炸、Calliope 酬谢与署名疑点均与原文一致 | 通过（0 阻断） |
| ch44 | 8/8 ✅ | Martian 病亡、Daisy ex-McKenna、Tuesday 认错、Friday 软禁、假地狱揭穿与原文一致 | 通过（0 阻断） |

## 四、升级结论

- 抽样 10 章中未新增阻断；总览自检阶段查出并已修 **2 条**（引语误写/误引），其余为笔误与标签提示，已修并复跑通过。
- 缺陷密度 **0.2 条/章（< 0.5）**，合并 <3 条；不升级 T2/T3。
- T1 自检仅为写作会话自检，非独立复核；待异会话复核确认。
