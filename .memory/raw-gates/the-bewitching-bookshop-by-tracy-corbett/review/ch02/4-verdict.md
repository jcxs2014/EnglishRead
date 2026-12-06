# ch02 R4 逐块判定

引语 10 块；R1 8 条 facts；R2 verdict=ok。

| 块 | 引语 ↔ 中文理解 | 关键词 | 为什么这样写 | 施事三问 | 档 |
|---|---|---|---|---|---|
| 1 | 对应：小单间、无家具可躲、汤机爆炸 | 均在引语 | 空间=余量；爆炸物日常化 | 主语 Remy 的处境 / soup maker；无倒置 | 通过 |
| 2 | 对应：房东暴怒、六英尺身形、热汤 | 均在引语 | 房东无名=压力源；身体威胁 | 主语 landlord；受事 his face；Remy 躲 | 通过 |
| 3 | 对应：蜷缩、控制流失、火球、脚趾/胃/耳鸣 | 均在引语 | 魔法=身体程序；封闭→爆发 | 主语 Remy；her control / bubble of fire | 通过 |
| 4 | 对应：童年被霸凌、少女期争吵/迁徙、书是出口 | 均在引语 | 把事故写成成长史；外貌成谋生包装 | 主语 other children / mother-daughter fights；书=escape | 通过 |
| 5 | 对应：Reginald Black、遗嘱与遗产律师 | 均在引语 | 正式身份与厨房灾难反差 | 主语 the man（Reginald）；自称；无归属歧义 | 通过（提示已修） |
| 6 | 对应：三件遗物、道歉、磨损/裂痕 | 均在引语 | 母亲的「遗产」=道具箱；道歉的廉价 | 主语 mother（物主）；Mr Black 放置；烟斗=男人物件 | 通过（Torch 时序已修） |
| 7 | 对应：母亲只是转交人、委托人是外婆、sole beneficiary | 均在引语 | 两条线合并；第一次「被选中」 | 主语 Mr Black / our client=grandmother；Remy=beneficiary | 通过 |
| 8 | 对应：不寻常附加条件、搬去住两年、经营书店 | 均在引语 | 遗嘱=情节引擎+心理诊断 | 主语 grandmother（遗嘱）；Remy 受赠 | 通过 |
| 9 | 对应：停止逃跑、另一个故事、祝福非诅咒 | 均在引语 | 主题第一次正面陈述；祈使句像遗嘱 | 主语 grandmother（信）；受信人 Remy | 通过 |
| 10 | 对应：愤怒、母亲骗她、外婆也知道 | 均在引语 | 章末转向愤怒；重复句式砸实真相 | 主语 Remy（意识到）；mother/grandmother 隐瞒 | 通过（下一章指认已修） |

## R5 判定表
| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| 「律师后文沿用 / 不是一次性角色」 | `/usr/bin/grep -l Reginald text/*.txt` → 仅 ch02 | 已改为「只在这一章出现」 | 阻断（已修） |
| 「后文揭晓是 Torch」 | ch02:92 同章前文已交代 | 已改为「同章前文」 | 阻断（已修） |
| 「下一章 Remy 与母亲/外婆关系重新清算」 | ch03 为 Seb POV | 已改为「全书的母女/祖孙线」 | 阻断（已修） |
| 「这个悬念留给下一章」 | 同上 | 已改为「留给后文」 | 阻断（已修） |
| 块1「最后变成没有朋友、没有家人、没有地方可去」 | ch02 有 no friends/no extended family；「没有地方可去」是后文（ch04 才明确） | 保留，作修辞性预告 | 提示（不修，记档） |

| 「后文每次事故前按同一顺序敲警钟」 | 后文症状顺序并不完全一致（ch09 手抖/胃、ch11 发抖等） | 已改「敲一遍类似的警钟」 | 提示（已修） |

## 已核实为正确
- Remy 二十七岁：`text/ch02_chapter_1.txt:107`「Aged twenty-seven」。
- 外婆三年前去世：`text/ch02_chapter_1.txt`「‘Three years ago.’」；律师原文。
- Torch 是「fire-eating drug-dealer」：同章前文；烟斗为男人物件成立。
- Reginald 只在 ch02：`/usr/bin/grep -l Reginald text/*.txt` 仅列出 `text/ch02_chapter_1.txt`，退出码 0。
- 三件遗物属母亲：`text/ch02_chapter_1.txt:167`「Her mother’s worn pack...」。
