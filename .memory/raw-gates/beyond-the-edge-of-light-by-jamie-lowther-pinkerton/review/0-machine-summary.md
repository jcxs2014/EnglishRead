# 机器层汇总（T3 · 2026-12-06）

- `gate.sh`：EXIT=0（49 md / 49 text，章号偏移 +0；文本层 ❌ 0）
- `quotes.py verbatim … --full`：437/437 引文可核实（100%）；完全干净文件 51/51
- `verify_fragments_indep.py`：397 条引语 / 513 个受检片段 / MISS 0 / 拼接未标省略号 0
- `overview.py full`：A 整串 40 命中、拼接 0、查无 0；B 章节标签对 26、不符 0；E H1 语义错配 0
- `structure.py order`：49 个 md / 379 块，顺序或编号缺陷 0（2 章因引语重复不可判：ch13、ch32，已逐块手核位置正确）
- `chapter.sh --json`：49/49 `verdict: ok`；每块引语片段 `ok=true`；块数 5–10（本书中位 8）
- 词汇：`check_vocab.py` FAIL 0 / WARN 0（T1 修复后复跑）
