抽样章：ch01 / ch05 / ch09 / ch13 / ch17 / ch21 / ch26（26 章按 17–40 档取 1/4＝7 章；首末必含，其余等距 ch05/09/13/17/21）。理由：覆盖开篇、攀岩转折、动物园母亲、水疗双人按摩、真心话大冒险、户外中心旧地、番外求婚；每章逐段对 text/ 复核事实，并复用 production/chNN-suread.json 的锚点。

总览三篇全篇人判：概述 13 引、金句 30 条、情感节点 10 节点（21 引），逐条回 text/ 找支撑行。

修复清单（位置 / 改前 / 改后 / 原文依据）：
1. 00_情感节点.md 节点一 / 「扛上七楼」 / 「扛进顶层的公寓」 / ch01「The condo was on the top floor」，全文未写七楼。
2. 00_概述.md 安娜段 / 「甚至替他把『你值得更好的人』说出口」 / 「甚至听信他那句『你值得更好的人』」 / ch09 该句是卢克说的（"You deserve a guy who thinks you hung the moon"），不是安娜。
3. 00_概述.md 科林段 / 「连求婚的时机都替卢克想好」 / 「连卢克的自我贬低都提前写进信里」 / ch26 求婚由卢克筹划数月；ch25 科林只预判卢克会自我贬低（"you don't deserve her"），未安排求婚时机。
4. ch05 / 「上一章他列的『不能』清单」 / 「第三章他给自己列的『不能』清单」 / ch03「She was Colin's sister... couldn't, wouldn't」；ch04 无此清单。
5. ch06 / 「上一章她还想捶他的胸」 / 「第一章她还想捶他的胸」 / ch01 她推/捶他的胸；ch05 无此动作。
6. ch11 / 「上一章他说『他不是我兄弟，但我爱他像兄弟』」 / 「第六章他说……」 / ch06「He wasn’t my brother... But I loved him like he was」；ch10 无此句。
7. ch21 / 「上一章他刚承认无家可归」 / 「第十九章他刚承认无家可归」 / ch19「Technically yes」；ch20 无此内容。
8. ch08 / 「十五年前他十五岁」 / 「他十五岁那年妈妈告诉他得了癌症」 / ch08 Mateo 十五岁＝卢克被告知患癌的年纪；母亲十五年前去世时卢克已十七岁（ch06「unlike seventeen-year-old Luke」）。
9. ch10 / 「第一次被她明确放进『家人』的位置」 / 「第一次被她明确放进『我有你』的位置」 / ch10 原句「Colin made sure I have you」；「家人」是 ch11 才由安娜说出口。
10. ch21 / 「安娜第一次正面质疑他的『为你好』」 / 「安娜又一次正面质疑他的『为你好』」 / ch09「You think I’m that weak...」已是第一次。
11. ch12 / 「下一章他又会退」 / 「第十四章他又会退」 / 下一章 ch13 是水疗升级；退在 ch14（自认 coward）。
12. ch18 / 「g stomach tightened」 / 「his stomach tightened」 / 原句「his stomach tightened」。
13. ch26 词表 / 高级档 over-the-top / 下调至常用档 / check_vocab 判「高级档混入常用词」WARN；调整后 0 FAIL 0 WARN。

候选行：assertion_scan.py 六类共 439 行（① 7 / ② 100 / ③ 247 / ④ 46 / ⑤ 15 / ⑥ 10），①②③⑥全读、④⑤全读；未再发现阻断型新事实错误；check_vocab 364 词条 0 FAIL 0 WARN。

T2 断言全扫（T1 12 条阻断自动触发）：439 行六类逐条回 text/；新增阻断 0；T1 清单 12 条全修；修改章 chapter.sh 8/8 rc=0；gate EXIT=0。T3 深审未做（待用户发起）。
