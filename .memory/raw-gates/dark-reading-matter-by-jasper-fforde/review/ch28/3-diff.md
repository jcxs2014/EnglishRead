# ch28 R3 对账 / R4 逐块

- 语料：`text/ch28_chapter_19_the_ceo.txt`（17,199 字符）
- R1 素读：`1-suread.json` 8 条事实，锚点 8/8（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- [提示·不修] R1 fact 2 的 John Henry V、Dawkins、Spinks 前情与「forty-six times」道歉，fact 5 的 Landen 也要一具 Day Player、fact 6 的 Freddo Bar 法律战，fact 7 的 Book Deletion Order 细则等只在导航/总结概括；11 块覆盖任命/权力/薪酬/管理/Deletion Order/原创新/ISBN 辩护/The End。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - Q9「Has an ISBN. Being read by Jo and Juliet as we speak. This is actually the end of the book right here.」与 text/ch28 14056 附近一致。
  - Q10 引语中 `What do you think, Land?` 中文直呼 “Land” 未误改成他人。

## R4 逐块（11 块）

- Q1–Q11 逐块核对：中文理解/关键词/为什么/提示均对应本引语；无施事反转。
- Q2 Spinks 的 break apart/checks and balances/overseeing 两选项（text/ch28）一致。
- Q3 Creator/Adler 打字机/纸/剪刀/Pritt Stick（text/ch28）一致。
- Q4 760 million before stock options 全转图书馆服务、90 分钟内接管（text/ch28 4910 附近）一致。
- Q5 Number 1026/Wilfred Pipsqueak/Synthetic Human Division/Mk VIII（text/ch28）一致。
- Q6 26 周/瑕疵存货当天从 Goliathopolis 运来（text/ch28）一致。
- Q7 Deletion Order/Well of Lost Plots/ salvage/Great Samuel Pepys Fiasco（text/ch28）一致。
- Q8 Muses 厌恶 Originality、怕失业（text/ch28 13278 附近）一致。
- Q11 The End/致谢/歌单/Welsh Tourism 广告（text/ch28）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch28 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch28 片段全命中
