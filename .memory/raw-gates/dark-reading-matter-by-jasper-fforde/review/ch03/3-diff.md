# ch03 R3 对账 / R4 逐块

- 语料：`text/ch03_chapter_1_i_m_back.txt`（23,512 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 5/relations 中的周边细节：Gravitube 扩张后 85% 地球只需 12 小时（text/ch03:94 后）、Global Mental Age 13.25/12.25（text/ch03:265）、BUF/Jolly Hilly 的排外主张与月球隧道（text/ch03:262–280）、庄园的 ornamental hermit Millon de Floss（text/ch03:35 附近）。原句 10 已抓住 Stupidity Surplus 与英格兰第 91 位这一核心；这些属铺陈型政治笑话，未进 12 块取舍。

### 编（md 有、原文无）
- 无。人名、数字、事件均可回原文：十二年月、四次飞镖、1/750,000、3 后 23 个零、212 国第 91 位均在 text/ch03。

### 错（两边都有但不一致）
- 无。
  - 原句 4「对方猜她是不是怀孕了」→ text/ch03:40 上文 `“You’re pregnant?” he said, a standard answer.`（Landen 的玩笑式猜测），成立。
  - 原句 5「叔公 Mycroft Next」→ 原文 `great-uncle Mycroft Next`（text/ch03:85），成立。

## R4 逐块（12 块）

- Q1–Q12 逐块对照：中文理解、关键词、为什么这样写、读者视角提示均围绕本块引语；未见把引语外的情节安到引语上。
- Q9 概率数字核对：`750,000 个落点`（text/ch03:200 附近）→ 四次 `three hundred sextillion`（3 后 23 个零）→ 与引语一致。
- Q10 政治背景（大选一个月后、212 国中第 91）与 text/ch03:262 一致。
- Q11 READ ALOUD 句逐字、Q12 Wing Commander 订酒店与 text/ch03:319、:340 一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch03 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch03 片段全命中
