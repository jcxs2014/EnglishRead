# ch10 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 引语逐字 | chapter.sh --json verdict=ok，9 块 / 9 片段全命中；verify_fragments_indep 全书 298 片段 0 MISS | 无跨章搬句、无拼接尾巴 | 通过 |
| 中文对应（R4） | 逐块读引语+中文理解（ch10 全 9 块） | 9/9 对应，无施事反转 | 通过 |
| 关键词 / 子项 / 形态 | chapter.sh rc=0；gate ⑱ 全书 0 阻断 | 关键词均在块内、子项齐全 | 通过 |
| 块序 | structure.py order：本章引语展平非唯一命中，不可判定 | 机械层未核；R4 阅读次序与 text 顺序一致（人工） | 跳过（机械） |
| 摘要层提示/假红 | 证据：Hideaway 于 ch08 确立为木屋名，本章 Kash 在该木屋起床，属跨章已确立地点；check_summary_names 本章口径提示，不改。 | 导航「Hideaway 卧室」本章 text 查无 | 假红 |

## 已核实为正确
- 本章 9 块引语均在同章 text 逐字命中（2-machine.json），无跨章搬句。
- 说话人/施事：check_speaker_consistency 全书 0 矛盾（抽查级）；本章对话块的说话人标签已在 R4 阅读中逐块核对。
