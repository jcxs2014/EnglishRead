# ch11 R3 对账 / R4 逐块

- 语料：`text/ch11_previously_on_dark_reading_matter.txt`（863 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的房主问答（Stoker 记录鬼魂/最强鬼未找到/狗否认/上车见 Mrs. Danvers）2 块全覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [阻断·已修] Q2 读者视角提示称「Mrs. Danvers 在紧接其前的 Chapter 8 初版里已经登场」——原文顺序中她先在前一章 Chapter 7: Spike 末尾以司机出现（ch09 末尾 `It was a Mrs. Danvers.`）；已改为「前一章（Chapter 7: Spike）末尾已作为司机登场」。

## R4 逐块（2 块）

- Q1：引语（房主问 Stoker 是否登记全部鬼魂；答除最强外都找到，认为 benign；房东满意；Thursday 提到 spaniel）↔ 中文理解/关键词/为什么/提示均对应；无施事反转。
- Q2：引语（房东否认养狗；上车、喊 Lucy、发现 Mrs. Danvers）↔ 分析准确；`middle-aged woman dressed in black with grey hair tied neatly up in a bun` 逐字对应。

## 机器层复跑
- `bash scripts/chapter.sh "<ch11 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch11 片段全命中
