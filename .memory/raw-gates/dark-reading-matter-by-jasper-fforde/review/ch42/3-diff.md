# ch42 R3 对账 / R4 逐块

- 语料：`text/ch42_chapter_22_wantage_has_fallen.txt`（17,771 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 1 的 Barton/SLS 照顾、fact 2 的登陆频率与全球城市、fact 6 的 Baconian 招募 / Barton 副手、fact 7 的德文报告（neun gute Menschen）与损失九人、fact 8 的最后 Day Player 是 Musical Opera / Song and Dance 且两右手等细节只由导航/总结概括，11 块聚焦主线（醒来三天/战况简报/喷嚏/病原体/deus ex machina/抢手稿/读入前史）。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航「最糟的歌舞型 Day Player」有据：text/ch42 15186 附近 `It was the worst Day Player of them all ... Musical Opera Entertainment Model`。

## R4 逐块（11 块）

- Q1–Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q1 题记 debrief / failed reality distortion experiment / Mother’s Day present / painted pasta（text/ch42 开头）一致。
- Q2 裂缝/瓦砾/“Ah-loo”战吼（text/ch42 1740 附近）一致。
- Q3 three days / 19h37m / 48h / Bobby Ewing / Flashback（text/ch42）一致。
- Q4 Brief me hard / 城市受袭 / Heat-Ray 熔钨（text/ch42）一致。
- Q5 Barton 约一千台 Fighting Machines / 每日两三次登陆（text/ch42 3200 附近）一致。
- Q6 车站补给 / 炮击吊舱 / Martian 外形 / Daisy 喷嚏（text/ch42）一致。
- Q7 咳出肺叶 / 病原体 cocktail（text/ch42 10164 附近）一致。
- Q8 Daisy ex-McKenna（text/ch42 11426 附近）一致。
- Q9 deus ex machina / only nine pages to go（text/ch42）一致。
- Q10 抢 H. G. Wells 巡回展《The War of the Worlds》手稿第一卷（text/ch42 11885 附近）一致。
- Q11 Hold my arm / enter backstory（text/ch42 17745 附近）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch42 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch42 片段全命中
