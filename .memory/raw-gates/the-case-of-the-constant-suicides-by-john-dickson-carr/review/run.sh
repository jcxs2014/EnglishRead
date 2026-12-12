#!/usr/bin/env bash
# T3 深审 · 复现脚本（The Case of the Constant Suicides）
# 用法：bash run.sh  （在仓库根执行）
set -u
BOOK="notes/books/mystery-thriller/the-case-of-the-constant-suicides-by-john-dickson-carr"
EPUB="$BOOK/library/The Case of the Constant Suicides (John Dickson Carr) (z-library.sk, 1lib.sk, z-lib.sk).epub"
OUT=".memory/raw-gates/the-case-of-the-constant-suicides-by-john-dickson-carr/review"

echo "== 0. 语料 =="
python3 scripts/verify_corpus.py "$BOOK"

echo "== 1. R2 逐章机器层（重建 2-machine.json） =="
for i in $(seq -w 1 20); do
  bash scripts/chapter.sh "$BOOK/ch$i chapter $((10#$i)).md" --json > "$OUT/ch$i/2-machine.json" 2>/dev/null
done

echo "== 2. 整书门禁 =="
bash scripts/gate.sh "$BOOK"; echo "gate rc=$?"

echo "== 3. 引语层（epub 整串 / 逐片段） =="
python3 scripts/quotes.py verbatim "$BOOK" "$EPUB" --full | tail -3
python3 scripts/verify_fragments_indep.py "$BOOK" | tail -3

echo "== 4. 总览三篇 =="
python3 scripts/overview.py quotes "$BOOK" "$EPUB" | tail -3
python3 scripts/overview.py full "$BOOK" "$EPUB" | tail -6

echo "== 5. 块序 / 词汇 / 断言扫描 =="
python3 scripts/structure.py order "$BOOK" | tail -2
python3 scripts/check_vocab.py "$BOOK" | tail -3
python3 scripts/assertion_scan.py "$BOOK" > "$OUT/../$(date +%F)-assertion-candidates.txt" 2>&1
wc -l "$OUT/../$(date +%F)-assertion-candidates.txt"
