# ch01 Coming Home · R3 对账（R1 见 review/ch01/facts.txt + 1-suread.json，8条全命中）

## 漏
- 濒死交谈细节未成独立块：Norah 转述父亲声称与 Mom 谈过、得到活下去的理由（text/ch01_chapter_one.txt:114-123），md 以导航一句话概括 + 原句7/8 承载前提，未给该段独立引语块。提示·不修：前提在导航与总结层完整在册，块选取舍可接受；若补块应在原句7前。
- SICU 次日转出细节未收：Norah 说父亲明天离开 Surgical Intensive Care Unit（text/ch01_chapter_one.txt:244），导航/块均未提。提示·不修：后勤细节，不影响转折判断。

## 编
- 无。十二数字、三县最大果园、三年旅行均在引语内逐字有据（原句8、原句9、原句2）。

## 错
| 位置 | md 内容 | 问题 | 原文依据 | 档 |
|---|---|---|---|---|
| 原句5 为什么 | 「句子以「as though」开头」 | 引语以「Sooner or later」开头，as though 在后半句 | text/ch01_chapter_one.txt:72 原句逐字在案 | 阻断（已修：改「后半句用 as though」） |

## 已核（无问题项）
- 原句8「全章第一次写他身上出现生气」：/usr/bin/grep -n "color" text/ch01_chapter_one.txt → 仅命中 1 次（:310 "The first sign of color crept into his cheeks"）；退出码 0。成立。
- 原句7 说话人 Norah：text/ch01_chapter_one.txt:165「"I don't mind it," Norah said. … "Dad's smiling again.…」同段归属。本块引语起句不带归属语，中文理解写 Norah 有据。
- 原句2 为什么「与她被困住的处境咬合」：被困住的字面在同段下一句（text/ch01_chapter_one.txt:33 "her village was so isolated…"），属同段上下文外延。提示·不修留据：中文理解本身只述引语内事实，为什么的咬合句指向同段紧邻句，非越章引用。
- 原句5 施事：pretend 的主语是 Steffie（she'd pretend），中文「她打定主意装作」一致。
