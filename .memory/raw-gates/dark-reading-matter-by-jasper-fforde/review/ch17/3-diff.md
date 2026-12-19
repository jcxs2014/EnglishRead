# ch17 R3 对账 / R4 逐块

- 语料：`text/ch17_chapter_14_substation_hotel.txt`（17,143 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0（修后复跑）

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 4 的 Last Thursdayists 第 25 届年会、登记时间、H. G. Wells 展与 Lola Vavoom 回顾展仅由导航/一句话总结概括；R1 fact 2 的 Hilly 与 Stricknene 20 分钟后会面只在导航提及。主线（Hilly 对峙、Daisy 前台、Roger/Daphne 现身、世界始于上周四、承认女儿）已覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- [提示·已修] 导航称 Roger 是「该教派的创始人」；原文自述 `Founder member and keynote speaker`（text/ch17 15884 附近），已改为「创始成员兼主讲人」。

## R4 逐块（11 块）

- Q1–Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q4 dropped “damentalist” wordplay 与 focus groups 解释（text/ch17 对应句）一致。
- Q5 投票记录透明/忠诚受奖（text/ch17 Q5 段）一致。
- Q6 Stricknene 掌 Baconians 武装翼、狂热压过理智（text/ch17 Q6 段）一致。
- Q7 Daisy McKenna 前台、红鼻子感冒、员工太健康会被送回家的传闻（text/ch17 Q7 段）一致。
- Q8 创造论分裂到「世界始于上周四、记忆不超过一周」（text/ch17）一致。
- Q9 第一任丈夫/ Landen 大笑、Roger 不笑（text/ch17 14104 附近）一致。
- Q10 教义回答「未发生但对我们确实发生」（text/ch17 15586 附近）一致。
- Q11 视线躲避、hurt、承认 Daffy 是女儿（text/ch17 17114 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch17 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch17 片段全命中
