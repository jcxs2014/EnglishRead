# ch25 R3 对账 / R4 逐块

- 语料：`text/ch25_email.txt`（1,259 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏（素读有、md 无）
- 无。R1 的 7 条（发件人/时间/主题、与 Jo/Juliet 通话、Early Riser 先例、Hodder/Soho 态度与 Shades of Grey III、休假一个月、读稿邀请、Mari 询问、署名）4 块覆盖。

### 编（md 有、原文无）
- 无。

### 错（两边都有但不一致）
- 无。
  - 导航中「Chapter 21: End of Watch」是对前一章标题的引用（不是邮件正文词），`check_summary_names` 提示型可解释。

## R4 逐块（4 块）

- Q1 邮件头（From/Sent/To/Subject/Dear Jasp）与「absolutism/stumbling block」措辞（text/ch25 11 附近）一致。
- Q2 Early Riser / however long it takes / phoenix / Shades of Grey III / resolution（text/ch25 547 附近）一致。
- Q3 take on board / take a month off / speak to them both again（text/ch25 968 附近）一致。
- Q4 read what you've done / Mari / Call me / Best Will（text/ch25 1098–1244）一致。

## 机器层复跑
- `bash scripts/chapter.sh "<ch25 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch25 片段全命中
