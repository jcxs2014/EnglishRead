# ch03 R3 对账（R1 素读 ↔ md）

R1：`1-suread.json`（8 条 facts，锚点 8/8 命中，text 22,060 字符）。
R2：`2-machine.json`（verdict=ok，12 块；本轮补 2 块后 14 块，rc=0）。

## 漏（素读有、md 无）
| R1 fact | 原 md | 处置 |
|---|---|---|
| 2 Hudson 因 Ambrose 多付钱而大吼 | 只有 Hudson 外形描写；核心家庭冲突未进引语块 | **阻断（已修）**：补入新块4（`You paid more than the seller asked for?`） |
| 7 Seb 得知 Remy 是 Celeste 的外孙女 / 书店继承人 | 只有后续指责，缺「对上号」这一刻 | **阻断（已修）**：补入新块12（`She was my grandmother. She left me the bookshop.`） |
| 3 Hudson 说律师找到受益人、收购可推进 | 导航/上下文提到收购，但该句未进块 | 提示（情节铺垫；补块后块数将达 15，取舍保留） |
| 8 Seb 用钥匙替 Remy 开门、告知备用钥匙 | 未进块 | 提示（动作细节，非转折） |

## 编（md 有、原文无）
无情节/关系/数字凭空出现。

## 错（两边都有但不一致）
| 位置 | 改前 | 改后 | 依据 |
|---|---|---|---|
| 块13 分析 | 他刚失去母亲 | 他失去了母亲 | 母亲死于两年前（ch05:41），「刚」过强 |

## 跨章数字说明
ch03 原文作 Fabian「two decades earlier」，ch07 作「twenty-five years ago」，ch17 Hudson 说「dead for over twenty years」。**源文自身不一致**；md 各随本章原文（ch03 写「二十年前」，ch07 写「二十五年」），不擅改。

## 结论
R3 阻断 2（两处关键事件漏引，已补块修复）；提示 2（铺垫/动作细节）；错 1（「刚」已修）；跨章数字源文矛盾 1 处已记档。
