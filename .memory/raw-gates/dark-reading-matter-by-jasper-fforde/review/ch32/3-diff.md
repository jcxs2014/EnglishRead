# ch32 R3 对账 / R4 逐块

- 语料：`text/ch32_chapter_21_being_landen.txt`（12,808 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 2 的 Wexler 背心 `librarian` 字样、fact 3 的假身安排细节已在 Q4/导航；主事件（银弹杀 Acheron、Wexler 牺牲、Landen 的 Day Player、沙漠读入、Jenny/Elmo/Anton、Chapter 13、Capel-y-ffin）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] Q2 中文「她等了一两分钟才起身」把 `waited for a moment or two` 夸成 minutes；已改「等了一会儿」。`a moment or two` 在 text/ch32 256 附近另有原句（醒来困惑），与本块 `after I’d waited for a moment or two` 均可读作片刻。

## R4 逐块（10 块）

- Q1–Q10 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 epigraph `Walking in another’s shoes... I did, though` → 中文准确。
- Q3 最后一枪 + `Again.`（text/ch32 2194 附近）一致。
- Q4 Wexler「三比三」「uncharacteristic hug」（text/ch32）一致；说话者为 Wexler，未错归。
- Q5 Landen 两个自己的困惑、`he knew`（text/ch32 4460 附近）一致。
- Q6 手写短篇、作者已故、唯一副本销毁（text/ch32 6798 附近）一致。
- Q7 Jenny「lost but never had / surf the DRM」（text/ch32 8741 附近）一致。
- Q8 Anton「Charge of the Light Armoured Brigade / red mist / blamed」（text/ch32）一致。
- Q9 WHISPER ALOUD / Chapter Thirteens / Millon/Realworld（text/ch32 11495 附近）一致。
- Q10 「The Church at Capel-y-ffin」（text/ch32 末段）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch32 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch32 片段全命中
