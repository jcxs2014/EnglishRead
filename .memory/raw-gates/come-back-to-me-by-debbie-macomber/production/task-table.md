# Come Back to Me (Debbie Macomber) 精读任务表

- 书目录: notes/books/novels/come-back-to-me-by-debbie-macomber/
- 体裁: novels（言情长篇）｜契约: bookform.py --contract（4 子项 / 导航 5 项 / 块数硬限 2-15）
- 原文: library epub《Come Back to Me (Debbie Macomber) ... .epub》，First published as Stephanie 1992（copyright page）
- 目录对齐: Contents.xhtml Chapter One-Ten（10 章）+ toc.ncx playOrder 5-14（10 章）三方一致
- 提取: extract_chapters.py 初出 11 件（back cover 误占 ch01），删 ch01_back_cover_text.txt、余者前移一位 → text/ 10 件 ch01_chapter_one..ch10_chapter_ten
- 语料验收: verify_corpus.py --expect 10 --anchors "ch01=Joan; ch06=Bart" → PASS（FAIL 0 / WARN 0）

批次节奏（30-writing 第6条：按产出体量，~30KB/次，长篇约 1 章/次）:
| 章 | text | 词数 | 状态 | commit |
|---|---|---|---|---|
| ch01 Chapter One | ch01_chapter_one.txt | 5020 | 完成 10块 rc=0 | d29ffdfc3 |
| ch02 Chapter Two | ch02_chapter_two.txt | 4591 | 完成 13块 rc=0 | 2ad2c81b9 |
| ch03 Chapter Three | ch03_chapter_three.txt | 4404 | 完成 13块 rc=0；fix ff14d4d4a | db4ddff80 |
| ch04 Chapter Four | ch04_chapter_four.txt | 4259 | 完成 14块 rc=0 | 8392f5a13 |
| ch05 Chapter Five | ch05_chapter_five.txt | 4169 | 完成 14块 rc=0 | 96d472468 |
| ch06 Chapter Six | ch06_chapter_six.txt | 3673 | 完成 13块 rc=0 | 8154ccd63 |
| ch07 Chapter Seven | ch07_chapter_seven.txt | 3867 | 完成 14块 rc=0 | 93deb6c97 |
| ch08 Chapter Eight | ch08_chapter_eight.txt | 4169 | 完成 14块 rc=0 | 8646bce6a |
| ch09 Chapter Nine | ch09_chapter_nine.txt | 4082 | 完成 14块 rc=0 | 9bfd2d67d |
| ch10 Chapter Ten | ch10_chapter_ten.txt | 3378 | 完成 14块 rc=0 | 5edcaf6d5 |
| 总览三篇 00_概述/00_金句精选/00_情感节点 | 程序化抽已核引语池 | | 完成 | f19be4686 |
| T1 自检 (创建卡 §6.1) | ≤16章→抽样≥1/3且含首末: ch01,ch06,ch10 | | 完成：阻断2已修，不升级T2 | c74efb2e6 |

每章流程: 素读清单 suread.py → 选段(grep逐字) → 先落引语再写子项 → vocab_candidates挑词 → chapter.sh rc=0 → structure.py order 无倒置 → pathspec 提交本章(+suread json) → 每批 gate.sh + corruption_scan + md==text 件数对账。
