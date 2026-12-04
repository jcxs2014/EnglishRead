# 任务表 · We, The Missing (Arwyn Sherman)

- 体裁 mystery-thriller 长篇 · 42 章（One–Forty-Two，Part I 1–20 / Part II 21–42）· 总览三篇
- 批次节奏：长篇约 1 章/批；每章 `chapter.sh` rc=0 立即提交，再开下一章；每批前 `gate.sh`
- 语料：`text/` 42 件，`verify_corpus.py` PASS（--expect 42，epub toc.xhtml One–Forty-Two 三方对齐）
- 形态：H1 `# NN. One/Two/…`；导航 5 项（一句话概括 / 情感弧线位置 / 线索结构 / 人物弧线 / 叙事手法）；4 子项
- 主线：Caroline 追查城市失踪者（母亲 Maria）→ 遇 Dani（天使/坠落者）→ 被 Damien 带走

| 批 | 章 | 标题 | 词数 | 状态 | commit |
|---|---|---|---|---|---|
| 1 | ch01 | One | 1389 | ✅ 4 块 rc=0 | 2613d3b70 |
| 2 | ch02 | Two | 2428 | ✅ 8 块 rc=0 | f6cd1efa4 |
| 3 | ch03 | Three | 1000 | ✅ 4 块 rc=0 | 7a8e618e5 |
| 4 | ch04 | Four | 1660 | ✅ 5 块 rc=0 | 0f29a2c74 |
| 5 | ch05 | Five | 3429 | ✅ 7 块 rc=0 | 1db4f2dca |
| 6 | ch06 | Six | 3317 | ✅ 7 块 rc=0 | 29ac48bb5 |
| 7 | ch07 | Seven | 1780 | ✅ 6 块 rc=0 | ef6ff101b |
| 8 | ch08 | Eight | 1281 | ✅ 4 块 rc=0 | 76eafbc26 |
| 9 | ch09 | Nine | 2957 | ✅ 7 块 rc=0 | 8215d504d |
| 10 | ch10 | Ten | 2888 | ✅ 8 块 rc=0 | 56a6c9072 |
| 11 | ch11 | Eleven | 1869 | ✅ 6 块 rc=0 | bb2f22b26 |
| 12 | ch12 | Twelve | 7112 | ✅ 13 块 rc=0 | 7f4b851a4 |
| 13 | ch13 | Thirteen | 2155 | ✅ 6 块 rc=0 | 720d6f128 |
| 14 | ch14 | Fourteen | 1413 | ✅ 4 块 rc=0 | 9ca10c6c5 |
| 15 | ch15 | Fifteen | 2431 | ✅ 6 块 rc=0 | 5fc714050 |
| 16 | ch16 | Sixteen | 2820 | ✅ 6 块 rc=0 | 4f4c0c4cb |
| 17 | ch17 | Seventeen | 1386 | ✅ 4 块 rc=0 | 93c0c32b8 |
| 18 | ch18 | Eighteen | 1005 | ✅ 4 块 rc=0 | 45770ceb3 |
| 19 | ch19 | Nineteen | 3802 | ✅ 6 块 rc=0 | 25cf0bba1 |
| 20 | ch20 | Twenty | 3131 | ✅ 6 块 rc=0 | 69bc5723e |
| 21 | ch21 | Twenty-One | 4345 | ✅ 12 块 | bb3b1fa46 |
| 22 | ch22 | Twenty-Two | 1971 | ✅ 6 块 | f3d3620de |
| 23 | ch23 | Twenty-Three | 2536 | ✅ 8 块 | 18cbe2a60 |
| 24 | ch24 | Twenty-Four | 2234 | ✅ 6 块 | 3eafcb8ff |
| 25 | ch25 | Twenty-Five | 1812 | ✅ 5 块 | 9a7ae4516 |
| 26 | ch26 | Twenty-Six | 1124 | ✅ 3 块 | 6b781d258 |
| 27 | ch27 | Twenty-Seven | 914 | ✅ 3 块 | 1db5aaac9 |
| 28 | ch28 | Twenty-Eight | 1651 | ✅ 4 块 | 542f3c5e3 |
| 29 | ch29 | Twenty-Nine | 3784 | ✅ 6 块 | 3eafcb8ff |
| 30 | ch30 | Thirty | 961 | ✅ 3 块 | e746d6cf6 |
| 31 | ch31 | Thirty-One | 4417 | ✅ 8 块 | 9a7ae4516 |
| 32 | ch32 | Thirty-Two | 2257 | ✅ 6 块 | bfb89ed55 |
| 33 | ch33 | Thirty-Three | 3813 | ✅ 7 块 | 3eafcb8ff |
| 34 | ch34 | Thirty-Four | 1940 | ✅ 5 块 | a284cf25d |
| 35 | ch35 | Thirty-Five | 4064 | ✅ 12 块 | de4dfa6ac |
| 36 | ch36 | Thirty-Six | 3702 | ✅ 11 块 | 775c964d3 |
| 37 | ch37 | Thirty-Seven | 2012 | ✅ 6 块 | 3ee9efc1b |
| 38 | ch38 | Thirty-Eight | 2420 | ✅ 6 块 | d06851ca2 |
| 39 | ch39 | Thirty-Nine | 2704 | ✅ 6 块 | 0ccdf3166 |
| 40 | ch40 | Forty | 2705 | ✅ 6 块 | 2181c6871 |
| 41 | ch41 | Forty-One | 2223 | ✅ 7 块 | 3a5d40158 |
| 42 | ch42 | Forty-Two | 1843 | ✅ 6 块 | c8c73ce13 |
| — | — | 总览三篇 00_概述 / 00_金句精选 / 00_情感节点 | | ✅ 3 篇 gate 0 | 3eafcb8ff |
| — | — | T1 自检（t1-verdict.md / t1-candidates.txt / 台账一行） | | ✅ 阻断 0（抽 10 章） | 见 review/ |
| — | — | T3 深审（42 章 R1 素读 / R3 对账 / R4 逐块 + 机器对齐） | | ✅ 阻断 4（块序 3 + 语义 1，已修） | 见 review/chNN/ |
| — | — | T2 追加全量断言复读（451 行候选逐行） | | ✅ 新增阻断 0 | 并入 2026-12-04-复核与修复指令.md §3 |
