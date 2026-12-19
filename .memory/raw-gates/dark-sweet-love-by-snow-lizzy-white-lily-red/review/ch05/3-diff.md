# ch05 · R3 对账

R1：`1-suread.json`（独立子代理，只读 text，8 条；主会话复验锚点 8/8）

| R1 事实 | md 覆盖 | 结论 |
|---|---|---|
| 1 几乎整夜没睡，反复想桌上纸条；几乎断定是 Nathan 为吓她去墓地 | 原句 1、2 | 相符 |
| 2 Adam：路被雪封，就算能离开岛也没用 | 原句 4（新增） | 相符（已修） |
| 3 Ava 提议烧柴、做 Clootie Dumpling | 原句 5（新增）＋导航 | 相符（已修） |
| 4 Sophia 三楼挑衅、讥讽；随后放狠话 | 原句 8（新增）＋导航「遭 Sophia 挑衅」 | 相符（已修） |
| 5 Nathan 喝止 Sophia（Basta così），抓她手肘把她带离大厅 | 原句 8（新增）＋导航 | 相符（已修） |
| 6 Ava 把纸条给 Nathan 质问，他否认 | 原句 9、10（质问「你们是不是想吓我」） | 相符 |
| 7 Nathan 打开床边隐藏抽屉，取出另一张同字迹黑墨同句的纸条 | 原句 12（扩写地说取纸条动作） | 相符（已修） |
| 8 走廊捡到刻 S.T. 的银色 Zippo，认出属 Scott Tavez | 原句 14、15 | 相符 |

## 编造检查

未发现 md 有而原文无的情节、关系或数字。核对：`19 dicembre`、`Sei giorni al Natale`、`siamo tutti fottuti`、`S.T.` 均在 text 命中（各 1 次）；`basta così`、`cassetto nascosto`、`Clootie Dumpling`、`Ti avverto` 均为新块引语原文。

## 提示（不修）及取舍

- R1-4 中 Sophia 的那句讥讽（原句 10 附近 `Sono solo una nullità` 是 Ava 自嘲）未单列原文块；原句 8 从 `Ti avverto, ragazzina` 起，已把它升级为公开威胁，导航也写了「遭 Sophia 挑衅」。
- 原句 12 的 `lasciato`—无此词，勿误；`Stessa grafia` 旧块只引三短句，本轮扩到 481–490 并把旧重复子项删掉。

## 已修

- 漏 4 处（R1-2、R1-3、R1-4/5、R1-7）：新增原句 4（:148–151）、5（:172–178）、8（:316–325）及四件套；原句 12（旧 9）扩写为 :481–490 并把「他打开隐藏抽屉」写进中文理解；旧 4–12 顺延；导航「一句话概括」「一句话总结」同步。
- 修后 `chapter.sh` rc=0：15 块、18 片段、查无 0；`gate.sh` rc=0。曾因中文层写 `Yule log` 被 check_entities 判未知实体，已改「圣诞柴」。
