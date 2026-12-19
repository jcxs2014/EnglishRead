# ch38 R3 对账 / R4 逐块

- 语料：`text/ch38_chapter_13_14th_may_1931.txt`（5,735 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）；`structure.py order` 0 缺陷

## R3 三张单子

### 漏（素读有、md 无）
- [阻断·已修] R1 fact 4–7（前台递名片自称 Mr. Pipeline / Pippelini，办访客证时 Sahara/Brent 假名绕晕前台，Scout 守卫盘查并按“父女”长相推断叙述者是 Thursday 丈夫，Disrupter 被按住、一秒后回到 TransGenre Taxi）是本章唯一的冲突高潮，原 7 块从 nameplate 直接跳到出租车上，完全缺失。已补原句 7–10，旧原句 7 顺延为 11（块数 7→11）。
- [提示·已修] 导航原写「Scouts 认出“父女”就是 Thursday 和她的“丈夫”」，与原文不符：守卫没认出女孩是 Thursday，而是由「你像 Thursday、他若是你父亲」推出叙述者（Landen 外形）是 Thursday 的丈夫。已改写，并补明 Thursday 借 Landen 的 Day Player 之身。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无（修后）。

## R4 逐块（11 块）

- Q1–Q6、Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 WTF 日期（text/ch38 开头）一致。
- Q2 Frog Footman / Norland Park / Sense and Sensibility / written me（text/ch38 1019 附近）一致。
- Q3 两笔倒计时 three hours and twenty-six minutes / one Chapter Thirteen（text/ch38 1576 附近）一致。
- Q4 improv 前两条规则 / no plan（text/ch38）一致。
- Q5 三版通缉标题 + `Husband of Thursday Next also sought.`（text/ch38 2479 附近）一致。
- Q6 Inspiration Incorporated / Creativity Is a Circular Economy（text/ch38）一致。
- Q7（新增）Mr. Pipeline / nine-thirty / Pippelini / nineteenth floor（text/ch38 3533 附近）引语逐字。
- Q8（新增）take your daughter to work day / Sahara / Sarah Pippelini / Brent（text/ch38 4125 附近）引语逐字。
- Q9（新增）“Are you her?” / I’m nine / husband—and a danger to the realm（text/ch38 5084 附近）引语逐字。
- Q10（新增）Disrupter held fast / a second later TransGenre Taxi（text/ch38 5391 附近）引语逐字。
- Q11 We try again / Watch this（text/ch38 5576 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch38 md>"` → rc=0
- `python3 scripts/structure.py order "<book>"` → 417 块 0 缺陷
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch38 片段全命中
