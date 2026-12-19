# ch09 R3 对账 / R4 逐块

- 语料：`text/ch09_chapter_7_spike.txt`（24,781 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 relations 中 Stig 妻子 Mrs. Stiggins 想要孩子、Friday 一周后开庭、Spike 两次提出可把他弄出来等支线未入 14 块；主事件（鬼宅调查、Phlegethon 移动规则、银弹、狗与 Lucy/Mrs. Danvers 钩子）均已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航/一句话总结「最终判为善意的 Grade One 守护灵」→ text/ch09 20650 附近 `not malevolent... guardian spirit who is sent to guide you clear`，成立。
  - Q14「不是 Lucy，而是黑衣妇人」→ text/ch09:24758，成立。

## R4 逐块（14 块）

- Q1–Q14 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q4 1725 年反讽原句逐字（text/ch09 前段）。
- Q7 音叉敲腿贴罐、猎犬呜咽而「nothing」（text/ch09 对应段）一致。
- Q8 Edwardian 舞者、车流干扰忽明忽暗；Q10 二楼冷意/金属味/Spike 独自进房；Q12 Phlegethon 地形限制；Q13 银弹传统论——均与原文逐字对应。
- Q11 Cindy 葬礼「hits denied her / not a dry eye」中文准确。

## 机器层复跑
- `bash scripts/chapter.sh "<ch09 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch09 片段全命中
