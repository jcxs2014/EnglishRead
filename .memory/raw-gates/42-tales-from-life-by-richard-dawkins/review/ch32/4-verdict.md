# ch32 The Sea Squirt’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问；数字/专名回 `text/ch32_31_the_sea_squirt_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 海鞘属脊索动物门；成体不像脊椎动物；幼虫像蝌蚪、有脊索，暴露亲缘 | 对：成体骗人、幼虫作证 | 均在引语内 | “为海克尔/加斯唐之争搭台”判断准确 | 主语 sea squirts/larvae；notochord 为证据 | 正确 |
| 2 | 水从口吸管入、鳃篮纤毛推动、围鳃腔吸管出；鳃篮滤食 | 对：单向水流装置 | 均在引语内 | “先懂成体滤食机器，才有落差”判断准确 | 主语 water/cilia；branchial basket 为滤网 | 正确 |
| 3 | 幼虫几乎像脊椎动物；除像蝌蚪外有背神经管 | 对：外表/结构分层 | 均在引语内 | “superficial 贬低外表、背神经管才是证据”判断准确 | 主语 larva；vertebrates 为比较方 | 正确 |
| 4 | 幼虫前端有脑，固着时失去；海克尔按重演律认为祖先像幼虫、后成固着成体 | 对：幼虫推到极致 | 均在引语内 | “丢脑是固着的代价、为反转准备靶子”判断准确 | 施事=larva 固着失脑；Haeckel 提出解释 | 正确 |
| 5 | 加斯唐相反：固着成体早出现，蝌蚪幼虫是扩散装置；axolotl 提前性成熟、砍掉成体 | 对：正面反转 | 均在引语内 | “用 axolotl 让反转不只是思辨”判断准确 | 施事=Garstang 提出；axolotls 为例 | 正确 |
| 6 | 文昌鱼更像脊椎动物，但它是外群；海鞘才是姐妹群 | 对：反直觉收尾 | 均在引语内 | “亲缘不看外表，看发育与分子”判断准确 | 主语 lancelet/sea squirts；outgroup/sister group 未混 | 正确 |

## 汇总

- **阻断 0**。
- **提示 2（不修）**：Larvaceae 两派解释、脊索命名脚注，均为取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 6/6 块引语逐字命中 `text/ch32_31_the_sea_squirt_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 6/6 块四对语义对位；施事三问无倒置、无错挂；姐妹群/外群方向未倒。
- 概览字符数 3,318 与 `wc -m` 一致；论证结构 7 条证据全部可回原文（Larvaceae、Branchiostoma、don’t clearly come down 各命中）；可质疑处 3 条均有原文依据（`I support Garstang`、`don’t clearly come down`、`Mol­ecules don’t lie`）。
- 词汇三档 14 条例句逐条 `grep -c` 命中本章 text。
- 跨章引用 `The Ctenophore’s Tale` → ch28、`The Embryo’s Tale` → ch31，篇名与顺序正确。
