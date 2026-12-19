# ch24 R3 对账 / R4 逐块

- 语料：`text/ch24_chapter_21_end_of_watch.txt`（15,568 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5 的 Zhark 下令 `Abandon book`、四五个 Martian Fighting Machine 掀屋顶抓走 Zhark、房间被恢复原状只在导航提及，未单独成块；R1 fact 4 Acheron 吸子弹/能量/火焰入掌（text/ch24 6026 前）亦仅在导航。12 块已覆盖混战、Acheron 无敌、Hades 来历、交易与结尾处决。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航「Red Seven 宣告 Big Bird 阵亡」→ Q12 引语逐字；「e e cummings 式的 I died」→ Q11 引语 `i died an e e cummings death`。

## R4 逐块（12 块）

- Q1–Q12 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 一百多面镜子/背靠背/换弹匣（text/ch24 前段）一致。
- Q3 Big Bird to Melanie / Zhark 支援（text/ch24 1916 附近）一致。
- Q4 rogue Muse 直通 Creator / narrative hijacked（text/ch24）一致。
- Q6 Acheron impervious to bullets/bolts/Zorcher（text/ch24 5008 附近）一致。
- Q7 Hades 3rd Most Evil Man / 备份丢失 / 没人读过 / lifeboat（text/ch24 9231 附近）一致。
- Q8 交易条件、Q9 Final answer / busted flush / closure（text/ch24 10148 附近）一致。
- Q10 glass egg timer / 天使升天 / Preludio Sinfonico（text/ch24）一致。
- Q11 字体崩坏/Helvetica/speling/Comic Sans/e e cummings（text/ch24）一致。
- Q12 Red Seven 盲发、Evacuation Protocol Delta-6（text/ch24 15343 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch24 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch24 片段全命中
