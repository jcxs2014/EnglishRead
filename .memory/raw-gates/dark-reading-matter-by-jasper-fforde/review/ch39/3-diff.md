# ch39 R3 对账 / R4 逐块

- 语料：`text/ch39_chapter_13_a_penguin.txt`（14,368 字符后段；文件 14,600+）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）；`structure.py order` 0 缺陷

## R3 三张单子

### 漏（素读有、md 无）
- [阻断·已修] R1 fact 4–7 的本章高潮全部缺失：Antikytheria 把众 Muse 封进 Carbonite（并变权杖为巨石、Scouts 化蓝火、Calliope 被链）、Young Thursday 用 Disrupter 打 Thalia 融掉牢笼、Antikytheria 把众 Muse 送去 Pluto、Roger 按下上传按钮两分钟倒计时、白热火球与瞬移到 Shakesmania。原 11 块在“Thatt Man Out”揭晓前直接跳过冲突，读者不知道为什么 Shakesmania 消失。已补原句 10、12、13、14（原句 10→11、原句 11→15），块数 11→15。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无（修后）。导航「Realm Integrity 委员会」→ text/ch39 3034「Committee for Realm Integrity」成立。

## R4 逐块（15 块，含新增 4）

- Q1–Q9、Q11、Q15 原块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 `he'd given up... random words`（text/ch39 开头）一致。
- Q4 Calliope 外貌 / lucky I looked like Landen / Pippelini / Sarah（text/ch39）一致。
- Q5 `Creativity Is a Circular Economy` 口号由 Calliope 自认（text/ch39）一致。
- Q6 「scraped for content... strip mining DRM... server farms」（text/ch39 Q6 段）一致。
- Q9 Antikytheria 认罪 + 12 squintillionaires by 2042（text/ch39 8916 附近）一致。
- Q10（新增）Carbonite 封众 Muse 引语逐字（text/ch39 9342 附近）。
- Q12（新增）Disrupter 打 Thalia / Carbonite 气化 引语逐字（text/ch39 11838 附近）。
- Q13（新增）Roger 按按钮 / 两分钟倒计时 引语逐字（text/ch39 12576 附近）；Pluto 在紧前文已述。
- Q14（新增）白热火球 → Shakesmania 与 Landen 对话 引语逐字（text/ch39 13227 附近）。
- Q15 `Thatt Man Out` / Shakesmania was no more（text/ch39 14368 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch39 md>"` → rc=0
- `python3 scripts/structure.py order "<book>"` → 421 块 0 缺陷
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch39 片段全命中
