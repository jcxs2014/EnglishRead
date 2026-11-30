# R4/R5 判定表 · ch32

覆盖：R1 盲读 7 条 → R3 → R4 逐块 11/11。

## 施事三问（每块）
- B1：主语=Granny 抚养兄妹；受事=John/Kimmy；归属/说话人=Granny=母亲；结论=正确。
- B2：主语=John 反思深爱代价；受事=Claire；归属/说话人=John=思考者；结论=正确。
- B3：主语=John 决定明早回家；受事=Claire；归属/说话人=John=决策者；结论=正确。
- B4：主语=Kimmy 诊断气胸；受事=Claire；归属/说话人=Kimmy=诊断者；结论=正确。
- B5：主语=Leo 数断肋/测体温；受事=Claire；归属/说话人=Leo=检查者；结论=正确。
- B6：主语=Leo 要求无菌环境；受事=Claire；归属/说话人=Leo=治疗者；结论=正确。
- B7：主语=Leo 准备青霉素；受事=Claire；归属/说话人=Leo=施治者；结论=正确。
- B8：主语=John 安慰 Claire；受事=Claire；归属/说话人=John=保护者；结论=正确。
- B9：主语=Asha/Cade 亲密；受事=Kimmy；归属/说话人=Asha/Cade=旧情人；结论=正确。
- B10：主语=Cade 开交换条件；受事=John；归属/说话人=Cade=定价者；结论=正确。
- B11：主语=John 乞求后获准进入；受事=Claire；归属/说话人=John=恳求者；结论=正确。

## 跨章 / 数字 / 第一次 / 唯一
- 半小时：every half hour → text/ch32_32_john.txt:47。
- 两/三根：Two, possibly three, broken ribs → text/ch32_32_john.txt:98。
- 103.8：it read 103.8 → text/ch32_32_john.txt:98。
- 五秒：I met you five seconds ago → text/ch32_32_john.txt:137。

## 断定
| 断言 | 证据（text:行 + 原文逐字） | 结论 | 档位 |
|---|---|---|---|
| F1/F3/F4/F6 关键节点未入块 | text/ch32_32_john.txt:17 “the only mother either of us had ever known” / :53 “We wait till tomorrow morning” / :98 “103.8” / :218 “this was the guy that Asha had supposedly been all broken up over”；原文：“When Granny died, I thought I understood what my grandfather was going through. I thought we all shared in the same grief. After all, she was the woman who’d raised me and Kimmy, the only mother either of us had ever known. Her death was a gut punch to our family and to the community who’d loved her.” | 补 B1/B3/B5/B9 | 阻断 |
| B3 原中文含块外 fever/half hour | text/ch32_32_john.txt:47 “I’ve been refreshing the cloth every half hour”；原文：““The fever’s worse,” Kimmy said, sounding hoarse. “I’ve been refreshing the cloth every half hour, but it’s not doing much at this point. The infection is taking hold.”” | 源段仅 28 词，删除短块并列提示 | 阻断 |
| B5 引语是无菌环境，中文却写胸管问答 | text/ch32_32_john.txt:122 “We need a sterile environment” / :125 “Have you done it before?”；原文：““Well, we can’t perform surgery out here, can we?” Leo said with a touch of impatience. “We need a sterile environment, and she’ll be hooked up to drainage for a while. I’ve prepped the infirmary back at Ashburn, so it’ll be ready when we get back.”” | 改取同段无菌环境三句 | 阻断 |
| B6 原引语跨自然段拼接 | text/ch32_32_john.txt:137/140 “Let Kimmy look over everything”；原文：““I understand fine,” I shot back. “This is my wife, and I met you five seconds ago. Let Kimmy look over everything before you give Claire anything.”” | 改取青霉素准备三句；验药列提示 | 阻断 |
| B9 原引语拼接且中文含块外 Everything’s got a price | text/ch32_32_john.txt:236 “Everything’s got a price, Wastelander.”；原文：“Cade nodded. “Everything’s got a price, Wastelander. This can’t be news to you.”” | 改取 Cade 旧情三句 | 阻断 |
| B10 原引语跨自然段拼接 | text/ch32_32_john.txt:245/248 “Just help her. Please.”；原文：““Fine,” I shot back. “We’ll help you with whatever you want. Kimmy, too. Just help her. Please.”” | 改取乞求与放行两句 | 阻断 |
| F2/F5 源段分别仅 28/27 词 | text/ch32_32_john.txt:47 “The infection is taking hold.” / :137 “Let Kimmy look over everything” | 不硬凑，导航与提示保留 | 提示 |
| F7 whatever 承诺源段三句仅 25 词 | text/ch32_32_john.txt:245 “We’ll help you with whatever you want.” | B11 提示与导航保留 | 提示 |

## 已核实为正确
- 103.8：`it read 103.8` 原文“text/ch32_32_john.txt:98”。
- 半小时：`every half hour` 原文“text/ch32_32_john.txt:47”。

结论：**逐字 11/11 / 对应 11/11 / 形态 11/11 / 断言（阻断 6 · 提示 2 · 假红 0 · 跳过 0）**。

已核实为正确
