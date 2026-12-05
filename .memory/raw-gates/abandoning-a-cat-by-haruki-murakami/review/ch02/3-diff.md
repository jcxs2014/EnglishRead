# ch02 Afterword · R3 漏/编/错对账

- 语料：`text/ch02_afterword_a_tiny_fragment_of_history.txt`（2,015 字符 / 374 词）
- 素读：`1-suread.json` 6 条事实，6/6 锚点自校验通过
- 机器：`2-machine.json` verdict=ok（3 块）；`chapter.sh` rc=0
- 人判：3 块逐块比对；概览 / 论证结构 / 词汇例句另核

## 一、漏（原文有、精读未收或收而未尽）

| # | 原文事实 | 位置 | 判定 | 处置 |
|---|---|---|---|---|
| L1 | 斟酌发表形式后决定出单行本 | `text/ch02_afterword_a_tiny_fragment_of_history.txt:20` | 提示（出版细节；概览「出版经过」已概括，未入块） | 不修 |
| L2 | 猫在幕后「支持」了这本书 | `:17` | 不判漏：论证脉络已写「猫在幕后支持」 | 无需修 |
| L3 | Bungeishunju 编辑部在初刊时核对事实 | `:20` | 不判漏：词汇表例句已收此句，概览「出版经过」已提 | 无需修 |
| L4 | 落款 2020 年 2 月 | `:23` | 不判漏：概览已写「落款 2020 年 2 月」 | 无需修 |

## 二、编（原文没有、精读加了）

- 未发现。3 块引语、论证结构 3 条证据、概览事实均逐字可回原文。

## 三、错（原文有、精读说错）

- 未发现事实错误。两处措辞降级：
  - ch02 原句 1 中文理解「始终没能动笔」→「迟迟没能动笔」：原文 `couldn't get started` 是当时状态，非「至今始终」。
  - `00_金句精选` ㉔ 同句同步改「迟迟」。
- 位置标签核对：「后记第二段」「后记第三段」均按正文段落计，正确。

## 四、跨章/跨块核对

- 章号：ch02 ↔ `text/ch02_afterword_a_tiny_fragment_of_history.txt`，H1 `# 02. Afterword: A Tiny Fragment of History`，偏移 +0。
- 与 ch01 的呼应：父亲、弃猫、战争、历史传承均与 ch01 一致；无「上一章/下一章」误指。
- 数字：2020-02（落款）回 text 命中；「one reason」为原文 one，不是数字错误。

## 五、机器层复跑

- `chapter.sh` rc=0；`gate.sh` 0 阻断；`quotes.py verbatim` 38/38；`verify_fragments_indep.py` 29/29 片段、MISS 0；`overview.py quotes` 46/46；`structure.py order` 18 块 0 缺陷。
