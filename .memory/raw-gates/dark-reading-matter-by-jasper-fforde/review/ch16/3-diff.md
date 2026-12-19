# ch16 R3 对账 / R4 逐块

- 语料：`text/ch16_chapter_12_shakesmania.txt`（20,949 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 6 的 Cerberus 追 Thursday 进 Tempest Waterslide、哨声召回恶犬等动作只在情感弧线「转为追逐躲避」概括，未单独成块；主线（公园易主/轮胎天坑/Plankton 请求/Lydia 直播/恶魔现身）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] Q9 读者视角提示末尾混入写作期草稿：`Hmm "龙门阵" odd; ... Simpler: "这是两人在午餐时谈的另一个话题..." Good.`（整行非成稿中文，且与本块引语无关）。已替换为成稿句：「这段把“机器能否写书”的讨论落到“亲历”二字；这是两人在午餐时谈的另一个话题，别把它当成对恶魔现身的解释。」

## R4 逐块（12 块）

- Q1–Q12 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 仿古 "if 't be true / at which hour" 解读与原文一致。
- Q3 售票女转述 Gammon Equity 收购/改造成 Bacon 主题园（text/ch16 1643 附近）一致。
- Q5 Gammon 资金压力、Baconian Militant Wing、Jolly Hilly 竞选费用（text/ch16 2637 前后）一致。
- Q6 轮胎阴燃而非硫磺（text/ch16）一致；提示未当成超自然。
- Q7 Gammon 要钱重塑培根署名说、把 Shakespeare 降为 frontman（text/ch16）一致。
- Q8 拒绝声明（with considerable restraint）一致。
- Q9 Word Engine 只能二手模仿（text/ch16 13819 前后）一致；提示修后只谈本段。
- Q10–Q11 Lydia 直播、Mephistopheles 红肤西装/三叉戟/三头六眼犬（text/ch16 15658、16090 附近）一致。
- Q12 控制室监控录像交给媒体、报道可能带来曝光（text/ch16）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch16 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch16 片段全命中
