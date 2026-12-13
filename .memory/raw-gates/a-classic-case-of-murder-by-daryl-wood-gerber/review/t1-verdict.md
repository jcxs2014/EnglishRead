抽样章号：ch02、ch06、ch11、ch15、ch20、ch24、ch28（27 章按 1/4 分级取 7 章，首末必含、其余等距；2026-12-12 动手前先定，不许读后挑选）
机器层前置：gate.sh EXIT=0（414/414 引文 · 总览 41/41）· structure.py order 27 md / 346 块缺陷 0 章（ch10、ch28 不可判定 2 章占 7.4% <20%）· 章号对账 27/28（ch01 短件放过）
门禁初检先行修复（不计 T1 人判）：ch12 原句1/2 块序互换（order lane）· ch11 词表 dict-repr 6 条 · ch20 tongue in cheek 裸例句 1 条 · 中文层夹杂 3 处（ch15×2、ch19×1），均已修并复跑 rc=0。

【T1 人判缺陷清单】位置 / 改前 / 改后 / 原文依据
1. [阻断·④数字] 00_概述.md 梗概1「00:02–4:05 的时间线」→「案发时间线」。依据：text/ch09:244,258 显示 4:02–4:05 是凌晨四点的时间线（Allie 制表窗口），非 00:02；EMT 在 ch06:487 推断死亡窗口为午夜至凌晨一点。
2. [阻断·④亲属] ch02 chapter 1.md:13 人物弧线「照顾继女的丈夫」→「独自照顾亲生女儿的丈夫」。依据：text/ch02:229「Freddy's ten-year-old daughter from his first marriage... wife died, he had to take over all of Tinsley's care」，Tinsley 是 Freddy 亲生女儿，Felicity 是继母。
3. [提示·⑥方位] 00_概述.md Zach 弧光「最后在拱门下表白的人」→「最后在 inn 里表白并请她小心的人」。依据：表白在 ch23 inn 内（Zach held up Allie 一场）；mistletoe 之吻在 ch27、是吻不是表白地点本身。
4. [提示·⑥场景] 00_金句精选.md ②上下文「书店选品的轻快一幕」→「Noeline 在 dining table 开盒取出 bust 的轻快一幕」。依据：text/ch03:64「set the box on the dining table and opened the lid. She withdrew a bust... and hooted」。

抽样章核查（7 章素读锚点全命中，均已用 suread.py 复跑）：
- ch02：grep text 核 severe asthma / ten-year-old daughter（line 229）一致；缺陷 2 在本章导航，已修。
- ch06：grep 核 wintergreen tea（316,322）、showbox empty（295）、EMT 死亡窗口午夜至一点（487）一致。
- ch11：missive 来信（line 160 Helga 当众点出 Xenia 房中 Gilbert 来信）一致；词表 6 条 dict-repr 已在门禁初检修复。
- ch15：charcuterie board 与 appetizers 清单（line 19）一致；中文层 2 处已在门禁初检修复。
- ch20：Ozzie lip bleeding（line 148）一致；Steri-Strip 后续在 ch21:226 Three Steri-Strips 互证。
- ch24：下楼顺序复述（Xenia robe 首、Kiki 梳头后殿）与 text/ch24 叙述一致（引语逐字已由 chapter.sh 核）；stairs 假说落点在 ch26 复盘闭环。
- ch28：160°F（line 653）与 steep 3 minutes、toss sugared berries 等工序回源一致。

总览三篇全篇人判：概述梗概 8 段、主题 3、人物弧光 5 人逐句回 text 核（信件年份 1843、stone of help、Dickens Society 捐赠、Freddy 加薪与医疗费均有正文支撑，见 ch27:237–264）；情感节点 8 节点引语与叙事概括逐一对回章节块；金句 25 句每句回章节块核说话人与场景，未发现误归（②的场景误记已修为缺陷 4）。同一文件内引语无重复（脚本 Counter 核：节点 16/16 唯一、金句 25/25 唯一）。

assertion_scan 六类预筛：①②③⑥全量读（8+36+145+13 行），④亲属 51 行全读，⑤方向施受 243 行全读；命中行中仅缺陷 1–4 为真错，其余多为「第一次/唯一」等措辞与正常引用，逐条核过未见新阻断。密度：人判阻断 2 条 ÷ 抽样 7 章 = 0.29，未达 0.5 加倍线；阻断 <3 不进 T2。

读了哪些候选行：assertion_scan.py 原始输出 510 行文件中候选 496 行（六类全部读完），抽样 7 章各读首末引语块并回源 2–3 条事实。
结论：T1 人判阻断 2 + 提示 2，均已当场修复并复跑 gate EXIT=0；T1 为同会话自检。
