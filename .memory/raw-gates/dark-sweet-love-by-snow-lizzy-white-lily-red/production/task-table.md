# dark-sweet-love-by-snow-lizzy-white-lily-red 任务表

- 体裁：novels（言情 / 情感小说（长篇））｜profile 子项 4：中文理解 / 关键词 / 为什么这样写 / 读者视角提示
- 语言：本书原文为意大利语（epub dc:language it-IT）——引语、词汇、导航英文词均按原文意大利语逐字取；中文分析照常。
- 语料：extract_chapters.py 出 31 件；非叙事件改名 xx_（xx_copyright / xx_contents / xx_ringraziamenti），余下叙事篇按序重编为 ch01–ch28。
  - ch01 = Regolamento della George Ariot School（校规，TOC 第 1 条，280 词，按章写）
  - ch02 = Prologo（747 词）
  - ch03–ch26 = Capitolo 1–24
  - ch27–ch28 = Epilogo 1–2
- 契约：`python3 scripts/bookform.py "<书目录>" --contract` 已跑（2026-12-18）；引语句级 1–3 句 / 30–70 词 / ≤4 行，块数硬限 2–15（新书）；导航 5 项。
- 语料验收：`verify_corpus.py --expect 28`（来源：目录页 29 条 TOC 剔除 Ringraziamenti 1 条 + 版权页/正文提取实测 28 件叙事篇）
- 批次：ch01 首章试产 → chapter.sh rc=0 → 主会话 commit；ch02–ch28 按 ≤3 并行派子代理起草（给创建卡 + 本章 text + 上一章形态，不给审查表），主会话复核 chapter.sh + gate.sh + pathspec commit。
- 完工：gate.sh EXIT=0 + structure.py order 0 缺陷 + 总览三篇 + T1 自检三件产物
- 完工记录（2026-12-19）：28 章 + 总览三篇 = 31 md；`review/gate-final.txt` EXIT=0（298 块、总览引文 66/66）；`review/order-final.txt` 0 缺陷/0 不可判定；T1 三件＝`review/t1-verdict.md`（抽样 ch01/ch05/ch09/ch14/ch18/ch23/ch28）＋`review/t1-candidates.txt`（506 条）＋`.memory/review-ledger.md` 一行（审查方 `自检`）；T1 查出 5 处轻量修正（1 章内提示 + 4 总览笔误），无阻断，未触发 T2；完工 commit `7f318698d`。未 push。T1 为同会话自检。

| ch | text | 精读 md | H1 | 状态 | commit |
|---|---|---|---|---|---|
| 01 | ch01_regolamento_della_george_ariot_school.txt | ch01 school rules.md | 01. Regolamento della George Ariot School | ✅ chapter.sh rc=0（2 块） | 591c4d0a3 |
| 02 | ch02_prologo.txt | ch02 prologue.md | 02. Prologo | ✅ chapter.sh rc=0（4 块；建议 2–2 的 ⚠️偏离，非阻断） | 542208342 |
| 03 | ch03_capitolo_1_il_natale_non_perdona.txt | ch03 christmas does not forgive.md | 03. Capitolo 1 — Il Natale non perdona | ✅ chapter.sh rc=0（14 块） | 83a1e526d |
| 04 | ch04_capitolo_2_natale_non_per_tutti_specialm.txt | ch04 christmas is not for everyone.md | 04. Capitolo 2 — Natale non è per tutti, specialmente non per me | ✅ chapter.sh rc=0（11 块） | 83a1e526d |
| 05 | ch05_capitolo_3_natale_senza_via_d_uscita.txt | ch05 no way out at christmas.md | 05. Capitolo 3 — Natale senza via d’uscita | ✅ chapter.sh rc=0（12 块） | 83a1e526d |
| 06 | ch06_capitolo_4_il_mio_ex_come_regalo_di_nata.txt | ch06 my ex as a christmas gift.md | 06. Capitolo 4 — Il mio ex come regalo di Natale? Avrei preferito di no, grazie | ✅ chapter.sh rc=0（14 块） | fbdc91493 |
| 07 | ch07_capitolo_5_l_amore_non_basta_a_natale.txt | ch07 love is not enough at christmas.md | 07. Capitolo 5 — L’amore non basta a Natale | ✅ chapter.sh rc=0（11 块） | fbdc91493 |
| 08 | ch08_capitolo_6_la_sbronza_pi_bella_di_tutti_.txt | ch08 best drunken christmas.md | 08. Capitolo 6 — La sbronza più bella di tutti i Natali | ✅ chapter.sh rc=0（10 块） | fbdc91493 |
| 09 | ch09_capitolo_7_il_prezzo_del_natale.txt | ch09 the price of christmas.md | 09. Capitolo 7 — Il prezzo del Natale | ✅ chapter.sh rc=0（10 块） | 968dab96c |
| 10 | ch10_capitolo_8_natale_al_cimitero_che_bel_pe.txt | ch10 christmas at the cemetery.md | 10. Capitolo 8 — Natale al cimitero, che bel pensiero | ✅ chapter.sh rc=0（10 块） | 968dab96c |
| 11 | ch11_capitolo_9_la_voce_del_natale_passato.txt | ch11 voice of christmas past.md | 11. Capitolo 9 — La voce del Natale passato | ✅ chapter.sh rc=0（10 块） | 968dab96c |
| 12 | ch12_capitolo_10_lo_spirito_del_natale_passat.txt | ch12 spirit of christmas past.md | 12. Capitolo 10 — Lo spirito del Natale passato | ✅ chapter.sh rc=0（10 块） | 421c5a928 |
| 13 | ch13_capitolo_11_fantasmi_di_natale_alla_geor.txt | ch13 christmas ghosts at george ariot.md | 13. Capitolo 11 — Fantasmi di Natale alla George Ariot | ✅ chapter.sh rc=0（10 块） | 0a111a7ac |
| 14 | ch14_capitolo_12_natale_in_trappola.txt | ch14 christmas in a trap.md | 14. Capitolo 12 — Natale in trappola | ✅ chapter.sh rc=0（12 块） | 0a111a7ac |
| 15 | ch15_capitolo_13_il_canto_di_natale.txt | ch15 the christmas carol.md | 15. Capitolo 13 — Il canto di Natale | ✅ chapter.sh rc=0（10 块） | 0a111a7ac |
| 16 | ch16_capitolo_14_la_resa_dei_conti_di_natale.txt | ch16 christmas reckoning.md | 16. Capitolo 14 — La resa dei conti di Natale | ✅ chapter.sh rc=0（13 块） | 3c0c7a390 |
| 17 | ch17_capitolo_15_le_ombre_del_natale_presente.txt | ch17 shadows of christmas present.md | 17. Capitolo 15 — Le ombre del Natale presente | ✅ chapter.sh rc=0（14 块） | 3c0c7a390 |
| 18 | ch18_capitolo_16_lo_spettro_del_natale_presen.txt | ch18 spectre of christmas present.md | 18. Capitolo 16 — Lo Spettro del Natale presente | ✅ chapter.sh rc=0（10 块） | 3c0c7a390 |
| 19 | ch19_capitolo_17_il_natale_delle_bugie.txt | ch19 the christmas of lies.md | 19. Capitolo 17 — Il Natale delle bugie | ✅ chapter.sh rc=0（13 块） | e40707110 |
| 20 | ch20_capitolo_18_come_innamorarsi_di_nuovo_de.txt | ch20 falling for my ex again at christmas.md | 20. Capitolo 18 — Come innamorarsi di nuovo del proprio ex a Natale solo perché ti salva la vita | ✅ chapter.sh rc=0（10 块） | e40707110 |
| 21 | ch21_capitolo_19_confessioni_di_natale.txt | ch21 christmas confessions.md | 21. Capitolo 19 — Confessioni di Natale | ✅ chapter.sh rc=0（10 块） | e40707110 |
| 22 | ch22_capitolo_20_dicevano_il_natale_pi_tranqu.txt | ch22 the quietest christmas ever.md | 22. Capitolo 20 — Dicevano: il Natale più tranquillo di sempre | ✅ chapter.sh rc=0（8 块） | 40b1c06cc |
| 23 | ch23_capitolo_21_un_dolce_natale.txt | ch23 a sweet christmas.md | 23. Capitolo 21 — Un dolce Natale | ✅ chapter.sh rc=0（12 块） | 40b1c06cc |
| 24 | ch24_capitolo_22_natale_sotto_la_luna.txt | ch24 christmas under the moon.md | 24. Capitolo 22 — Natale sotto la luna | ✅ chapter.sh rc=0（13 块） | baae20e16 |
| 25 | ch25_capitolo_23_il_ricordo_del_natale_passat.txt | ch25 memory of christmas past.md | 25. Capitolo 23 — Il ricordo del Natale passato | ✅ chapter.sh rc=0（12 块） | 9df95393a |
| 26 | ch26_capitolo_24_lo_spettro_del_natale_futuro.txt | ch26 spectre of christmas future.md | 26. Capitolo 24 — Lo Spettro del Natale futuro | ✅ chapter.sh rc=0（15 块） | 38ec969e6 |
| 27 | ch27_epilogo_1.txt | ch27 epilogue 1.md | 27. Epilogo 1 | ✅ chapter.sh rc=0（5 块） | 372015517 |
| 28 | ch28_epilogo_2.txt | ch28 epilogue two.md | 28. Epilogo 2 | ✅ chapter.sh rc=0（13 块） | 7649ca64d |
