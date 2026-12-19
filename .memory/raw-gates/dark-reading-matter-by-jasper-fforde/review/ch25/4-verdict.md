# ch25 判定表

- R1：7 条素读（`1-suread.json`，锚点 7/7 命中）
- R2：`chapter.sh --json` verdict=ok，4 块，引语 4/4 可核实
- R3/R4：全章 4 块逐块人判；覆盖声明：全章，无跳过

| 断言 | 证据（章:行/区间） | 结论 | 档位 |
|---|---|---|---|
| 邮件头 From/January 13, 2025/Subject | text/ch25:11 附近 | 与原文一致 | 已核实为正确 |
| Early Riser / however long it takes / phoenix | text/ch25 547 附近 | 与原文一致 | 已核实为正确 |
| take a month off / speak to them again | text/ch25 968 附近 | 与原文一致 | 已核实为正确 |
| Mari / Call me / Best Will | text/ch25 1098–1244 | 与原文一致 | 已核实为正确 |
| 导航提「Chapter 21」非邮件正文词 | `check_summary_names` 提示 | 合法章节引用 | 提示（不修） |

## 已核实为正确
- `From: Will Francis, Janklow and Nesbit` / `Monday, January 13, 2025 12:01 PM` / `Re: Dark Reading Matter Update`：text/ch25 11 附近。
- `I’m reminded of “Early Riser” ... eventually finished and was well received.`：text/ch25 448 附近。
- `why not take a month off ...`：text/ch25 968 附近。
- `Has Mari read it? What does she think? ... Best Will`：text/ch25 末段。

## 结论
阻断 0、提示 1（合法引用，不修）。覆盖 ch25 全章 4/4 块。
