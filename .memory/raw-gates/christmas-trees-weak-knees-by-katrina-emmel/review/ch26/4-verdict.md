# ch26 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 引语逐字 | chapter.sh --json verdict=ok，8 块 / 9 片段全命中；verify_fragments_indep 全书 298 片段 0 MISS | 无跨章搬句、无拼接尾巴 | 通过 |
| 中文对应（R4） | 逐块读引语+中文理解（ch26 全 8 块） | 8/8 对应，无施事反转 | 通过 |
| 关键词 / 子项 / 形态 | chapter.sh rc=0；gate ⑱ 全书 0 阻断 | 关键词均在块内、子项齐全 | 通过 |
| 块序 | structure.py order 全书 0 缺陷（本章无缺陷） | 顺序与 text 一致 | 通过 |
| 分析越界（提示） | 证据：细节在相邻原文，事实成立；属上下文展开。 | bleary-eyed 块提 7-Eleven 浣熊 | 提示 |

## 已核实为正确
- 本章 8 块引语均在同章 text 逐字命中（2-machine.json），无跨章搬句。
- 说话人/施事：check_speaker_consistency 全书 0 矛盾（抽查级）；本章对话块的说话人标签已在 R4 阅读中逐块核对。
