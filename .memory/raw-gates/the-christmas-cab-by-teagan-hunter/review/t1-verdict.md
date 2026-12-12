抽样章：ch01、ch05、ch09、ch12（12 章 ≤16 按 1/3 应抽 4 章；首章 ch01 与末章 ch12 必含，其余等距取 ch05、ch09）
抽样理由：12 章书 1/3 = 4 章，首末必含 + 等距；ch05/ch09 各含双时间线与厨房告白的事实密集段；ch12 验尾声未问出口的收束口径。

机器层：structure.py order（109 块）首跑缺陷 1 章（ch08 块4/块5 颠倒）→ 交换后缺陷 0 章 / 不可判定 0 章；gate.sh EXIT=0（文本层 0 阻断型）；overview quotes 49/49、full 查无 0、labels 52/52。

【1】位置 ch08 块4/块5 | 改前：块4="You should ask her…" 在块5="Honestly, that thought depresses me…" 之前 | 改后：两块交换，块4=Honestly 段（pos 2902）、块5=You should ask her（pos 3231） | 原文依据：text/ch08_chapter_8.txt:88 后接 124 一带，Honestly 段在前、Jonah 续说在后；structure order 复跑 rc=0、chapter.sh rc=0

【2】位置 总览金句③/情感节点引语（ch02）| 改前："…kissing my best friend’s sister." 并删后半句 | 改后："…best friend’s little sister, so I pushed her away and told her we couldn’t." | 原文依据：text/ch02_chapter_2.txt:73 逐字全句；overview labels 52/52

【3】位置 总览金句⑧/情感节点引语（ch05）| 改前："…after the kiss." | 改后："…after she walked out of my room." | 原文依据：text/ch05_chapter_5.txt:64 逐字；overview labels 52/52

【4】位置 总览概述引语（ch10）| 改前："I have wasted three years, you know?" | 改后："I wasted three years, you know?" | 原文依据：text/ch10_chapter_10.txt:28 "It's not you. It's just…I wasted three years, you know?"；quotes 49/49、full 查无 0

缺陷计数：阻断 1（ch08 块序，已修）；总览 3 条逐字误抄（已修，属同成因类·凭记忆重打）；实体硬伤 0。已读候选行：assertion_scan 全量 288 行候选（①1全读 ②29全读 ③/⑥抽查 TP1–TP4 各数行 ④35抽5行 ⑤抽20行），抽样章 suread 复验 ch05/ch09/ch12 均命中；ch01 现查 "terminating your position" 命中 1。
未进 T2 理由：阻断 1 条 < 3 条阈值；总览 3 条改写属同文件同成因、非跨章实体错误，修后三 lane 全绿。
