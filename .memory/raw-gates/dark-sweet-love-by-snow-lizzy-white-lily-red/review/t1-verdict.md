抽样章（28 章 → 17–40 档 1/4 = 7 章；首末必含、其余等距）：ch01、ch05、ch09、ch14、ch18、ch23、ch28
T1 自检（同会话）｜28 章 + 总览三篇｜assertion_scan 506 条
抽样理由：先写本行再读；ch01 开篇、ch28 末章必含，其余间隔 4 等距。读后缺陷密度 0 阻断 / 7 章 → 可停，不加抽。总览三篇全篇人判。

【已改（T1 人判）】
1. ch03:40 读者视角提示：改前「而他和 Damien 共享“loro”这个主语」→ 改后「而 Nathan 和 Damien 共享“loro”这个主语」｜text/ch03…:148「devono stare lontani da lui e suo cugino Damien. Loro possono rovinarti…」：lui 指 Nathan。
2. 00_情感节点.md:118：改前「信上的“I人”与 Adam 的口吻重合」→ 改后「信上的“我还在这里”与 Adam 的口吻重合」｜text/ch27…:219「Io sono ancora qui, assassini」。
3. 00_情感节点.md:36：改前「Sophai」→ 改后「Sophia」｜text/ch19 只有 Sophia。
4. 00_情感节点.md:122：改前「又一年。Nathan…」→ 改后「一年后。Nathan…」｜text/ch28…:21「Un anno dopo」（与 ch27:21 同点）。
5. 00_情感节点.md:132：改前「一年前的两封信」→ 改后「一年前的隐瞒，如今又是一封红蝴蝶结的信」｜ch27/ch28 两封信同时点，非一年前。

【未改 / 非阻断】
- 00_金句精选.md:278 同一句同时标 ch27/ch28：原文两章皆有，不算错标；gate 的 check_overview_full ⚠️ 提示保留。
- 以上 5 处均为轻量修正，无阻断级；不触发自动 T2（≥3 阻断或同因 ≥2 章阻断）。
- t1-candidates 506 条：六类逐条人判后无新增阻断；⚠️/❓ 型提示不阻断。

【机器层复核】
- bash scripts/gate.sh → EXIT 0（T1 修改后复跑，review/gate-final.txt）：298 块，总览引文 66/66，章号 28/28，corruption 0。
- python3 scripts/structure.py order → 2 章缺陷已修（ch23 块 18/17 互换、ch24 块 14/13 互换）→ 0 缺陷/0 不可判定（review/order-final.txt）。
- assertion_scan.py 原始输出 520 行 = 6 节 506 条（review/t1-candidates.txt）。
- 读过的候选行：t1-candidates.txt 全量 506 条（①②③⑥ 全量；④⑤ 亦全量，超过「各抽 20 行」）。
- 抽样 7 章生产素读 JSON 锚点复核全命中（suread.py rc=0 ×7）；7 章 md 全文 + 总览三篇全文人判。

结论：T1 为同会话自检，不写作「已通过审查」。无阻断 → 不自动进 T2。未 push。
