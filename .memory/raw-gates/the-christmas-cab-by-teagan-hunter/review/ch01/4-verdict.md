# ch01 R4 逐块裁定（T3 深审）
施事三问每块已问。引语逐字由机器层（132/132）+ 条块片段独立取证（MISS 0）覆盖，本表只记人判断言。

| 块 | 断言 | 证据（章:区间/原文） | 结论 | 档位 |
|---|---|---|---|---|
| 1 | 公司终止职位、圣诞前一周多 | ch01 [30,86] "We are terminating your position, effective immediately." + "a week and some change before Christmas" | 与理解一致 | 无 |
| 2 | 误判Eric、被开了三年没回WA | "It was me…back to Washington State…haven't set foot in in three years" | 事实对，为什么句回指"小城"漂移（WA State） | 提示（3-diff已记） |
| 3 | 完美伴侣/14岁暗恋 | [1390,1438] "crush on since I was fourteen" | 一致 | 无 |
| 4 | 厨房推开、mortified/Gutted/Rejected | [2038,2075] + [2168,2190] "he was pushing me away" | 一致；受事为叙述者 herself，无施事反转 | 无 |
| 5 | Manny短信、五次、last week | [3660,3719] "fifth time…since they fired me last week" | 数字对 | 无 |
| 6 | 按不下发送、六个月资金 | "press send"+"six months" | 一致 | 无 |
| 7 | 吓得她倒退一步 | 原文 "I jump back with a gasp"（text/ch01_chapter_1.txt 同段） | 增写"吓得/一步"，无原文 | 阻断（修复指令） |
| 8 | 405堵车/咖啡错单重做 | "Traffic on 405 was horrendous…go back…remake it" | 一致 | 无 |
| 9 | 后备箱推东西 | 行133 trunk 动作在块外，引语内仅 waves glove | 轻度外溢 | 提示 |
| 10 | 清单身份与精灵装 | [10276,10321] "My older brother's best friend" | 一致 | 无 |

## 已核实为正确
- text/ch01_chapter_1.txt "We are terminating your position, effective immediately."（[30,86]）↔ 块1理解"公司以终止职位方式当场解雇" 一致。
- "fifth time they've called me since they fired me last week."（[3660,3719]）↔ 块5"被开一周内已被找五次" 一致。
- "a place I haven't set foot in in three years" ↔ 块2"三年没踏足" 一致（仅为什么句回指对象待修）。
- 词汇节例句：monstrosity/astronomical/chopping block/carousel 等例句均经 chapter.sh/vocab lane 核逐字（gate rc=0），本轮人判未发现虚构词条。
判定计数：阻断 1（块7中文理解增写）；提示 3。
