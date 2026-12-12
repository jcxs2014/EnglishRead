抽样章号：ch01、ch05、ch09、ch13、ch17、ch21、ch25、ch29、ch33（33 章取 1/4≈9 章，含首末章，其余等距）

T1 同会话自检（非异会话验收）；总览三篇全篇人判；assertion_scan 六类全量人读（①1行、②61行、③108行、⑥23行全读，④15行全读，⑤81行抽20行）。
抽样章复用素读：9 章锚点 72 条全命中，0 miss；重点读引语块原文邻域，未见阻断。

发现与处置（位置 / 改前 / 改后 / 原文依据）：
- ch14/ch17/ch27 块序倒置：order 报 3 章相邻块逆序，已用 reorder_quote_blocks 仅搬块重编号，order 复核 0 缺陷（另 5 章不可判定 15.2% >20% 阈值，见下）。
- ch28 原句3 关键词「promised to support her」不在引语内 → 改「I promised」；ch29 原句8「given my heart to you」→ 改「it’s no longer mine」。依据：⑱精确匹配。
- ch28 词汇虚构例句（Memorize her go-to coffee order，原文查无）→ hollow 词条改逐字句「Somehow, the space seems hollow without her.」（ch28 text:126）。
- ⑲中文理解夹杂多处（ch11/ch13/ch17-21/ch25/ch27/ch28-30/ch31）：均改为纯中文转述，⑲复核夹杂理解 0。
- ②dismissingly 拼写、ch30 中文理解标签笔误、ch25/26 中文过薄等单章红，均已修至 chapter.sh rc=0。
- gate 文本层⑱两处已修；overview 标签 What would Carole King do? 在 ch1/ch31 双现、hit material 在 ch2/ch14 双现，均为合法首尾呼应（full 只报不判红），不改。
- ①相对章号 ch23「留给了下一章的假唱与真情」为叙事预告，非章号错误，不改。
- ④亲属 15 行逐条回 text 核：母亲 Jenny、姐姐 Halley、Paisley 姐妹关系与 ch12「她就是 Paisley 的母亲」推断一致，无误归。
- ③年龄数字：概述「十八岁那年签约」回 ch01「At only eighteen…signed」属实；「三代经营」回 ch01 family’s business 属实。

机器结论：gate.sh EXIT=0（②FAIL 0、⑲ 0 阻断、㉒ 33/33）；overview quotes/labels/full 全绿（55/55、整串 52 命中）；structure order 0 缺陷，5 章不可判定（ch10/19/21/29/30 非唯一命中），不可判定占比 15.2%（5/33），未超 20%，可记块序已核（抽样外章节以 order 全跑为准）。

读了哪些候选行、共几行：assertion_scan 原始输出 303 行已落 t1-candidates.txt；人读 ①1+②61+③108+⑥23 全量、④15 全量、⑤抽 20，共 228 行；抽样 9 章引语块原文邻域全读。

结论：阻断 0 条；未达 T2 触发（≥3 条）。T3 深审未做（待用户发起）。本报告为同会话自检，不构成验收。