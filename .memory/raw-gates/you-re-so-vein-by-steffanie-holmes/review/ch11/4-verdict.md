# 4-verdict.md · ch11《the cure is far away from here》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch11_chapter_11_augustin.txt`｜受审：`ch11 the cure is far away from here.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 6/6（段 6，查无 0） |
| 对应 | 6/6 |
| 形态 | 6 块（本书建议 7–12，本章 4,000+ 词；建议区间下限略低，硬限 2–15） |
| 断言 | 共核 6 条：相符 4 / 提示 2 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Augustin 说 1891 年被图书馆员嘘过 | `text/ch11:1` “the one who shushed me in 1891”；md 原句 1 | 年份逐字相符 | 相符 |
| V2 | 打油诗押韵：spin/in、right/night | `text/ch11:152`；md 原句 5 为什么 | 原写「charm 对 spin、in 对 right」，韵脚配对错误 | 提示（已改） |
| V3 | Komal 自称健康、嘲他「棺材小子/棺材男人」 | `text/ch11` 短信段；md 原句 3–4 | 相符 | 相符 |
| V4 | Chirag 的报道：女儿参选是为让 Gorilla Gardener 这类人留下 | `text/ch11:188`；md 原句 6 | 相符 | 相符 |
| V5 | Gideon 的四条猜测未进 md | `text/ch11` 开头 | 背景短信 | 提示（不修） |
| V6 | Hannah 的生日购物承诺未进 md | `text/ch11` 中段 | 伏笔细节 | 提示（不修） |

## 三、R4 逐块对应（6/6）

逐块核：原句 1 的「怕图书馆员」借口、原句 2 的「在她背上画圈」、原句 3 的「对纯粹吸引力过敏」、原句 4 的「维多利亚疗养处方」、原句 5 的打油诗、原句 6 的报道引语，均与中文理解/关键词/为什么对应。施事：Augustin 翻书/发短信/写诗又删，Komal 只在短信里回呛，Hannah 追问，Chirag 受访；报道中的「我」是记者（this reporter），未被误写成 Augustin 或 Komal。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “this reporter … hug me … pick some of the flowers for myself” 中的「我」是记者本人；md 写「抱了我一下」并在为什么里点明「拥抱记者」，未误归给 Augustin。
- “shushed me in 1891” 的年份 1891 与中文一致，未写成 1981。
- “coffin-boy / Mr Coffin-MAN” 中文作「棺材小子/棺材先生」，保留大小写玩笑的语气差别，不算误译。
- “early hours of this morning” 未进 md 的「刚出院」，属细节取舍，不是时间错误。
