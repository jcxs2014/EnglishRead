抽样章号（先定后读）：ch01, ch07, ch13, ch19, ch25, ch31, ch37, ch43, ch47, ch49（10/49，>40章按1/5且含首末；等距抽样）

# T1 自检结论（同会话）
- 书：notes/books/novels/defended-by-meribeth-richards（Defended, Meribeth Richards, 49章+尾声）
- 审查方：自检（同会话 Opencode-Mac）
- 日期：2026-12-28

## 覆盖
- 总览三篇全篇人判：00_概述.md / 00_金句精选.md / 00_情感节点.md（逐段读过；核对主线事实：Molly Kirtley 家暴保护令案、Malachi Hayes 为镇长之子、Skyla 买下 Sheets n’ Sweets、Malachi 持枪闯入 B&B、Mayor Hayes 纵火被录像坐实、Skyla 回麻州后返镇告白、尾声订婚暗示）。
- 抽样章复核：ch01,ch07,ch13,ch19,ch25,ch31,ch37,ch43,ch47,ch49（导航/引语/中文理解/关键词/总结抽读，确认与原文事件一致；无新增阻断）。
- assertion_scan 全量过读（173行候选）：①相对章号8行（均为“上一章/下一章”承接语，无错指）②绝对断言55行（“第一次/唯一”等与情节一致：Camden 初夜、Skyla 第一次留下等）③年龄数字32行（32岁/十岁/七岁等与文本一致）⑥场景方位8行（车内/卧室/窗外等与文本一致）④亲属身份53行、⑤方向施受17行抽查未见事实反转。

## 阻断
- 无新增阻断（0）。

## 已在本轮修复（门禁拦截后）
- 关键词不在引语内：ch03/ch07/ch17/ch19/ch20/ch36（已改为引语内词）。
- 中文理解夹杂/过薄：ch39/ch40/ch43/ch46（已改写）。
- 词汇表头词/例句不在本章：ch17/ch19/ch21/ch27/ch30/ch34/ch35/ch36/ch37/ch40/ch41/ch44/ch45/ch46（已替换为本章可核词条/例句）。
- 00_情感节点.md 一处非原文引语（节点四）已替换为 ch12 原文逐字句。

## 结论
- 机器门禁：`bash scripts/gate.sh "notes/books/novels/defended-by-meribeth-richards"` = 0 条阻断型（退出码 0）。
- T1（同会话自检）阻断：0；未发现需进 T2 的同成因类≥2章阻断。
- T3 深审未做（待用户发起）。

已读候选行：173 行（assertion_scan 全量输出）；抽样章 10/49。
