# ch13 · the tunnel · R3 差异清单（漏 / 编 / 错）

- R1 素读：12 条事实（锚点均经 suread 命中）。
- R2 机器层：chapter.sh verdict=`ok`；13 块 / 5661 词；块序 struct_bad=0。
- **漏**：逐块核对未发现漏情节（导语/总结/人物弧线所指情节均在引语或分析中落地）。
- **编**：
  - **阻断** B10 读者视角提示：写「第九章她承认想靠 Cyra 进红碧玉会」；第九章原文是她拿到邀请后问 Cyra 有没有帮忙。 证据：text/ch09_9_friends_along_the_way.txt:327「if you helped make this happen, thank you!」
- **错**：
  - **阻断** B7 读者视角提示（跨章）：写告白「下一章会被人亲口推翻」；推翻发生在同一章 B9 的幻境里，下一章 ch14 Finn 反而重申喜欢她。 证据：text/ch14_14_nation_of_clovia.txt:72「I tell you that I like you…」；推翻句在 text/ch13_13_the_tunnel.txt:73（同章幻境）
- 跨章/数字/施事专项：
  - 读者视角提示（跨章）：写告白「下一章会被人亲口推翻」；推翻发生在同一章 B9 的幻境里，下一章 ch14 Finn 反而重申喜欢她。
- 处置：全部已在工作树修复；chapter.sh 复跑 rc=0。
