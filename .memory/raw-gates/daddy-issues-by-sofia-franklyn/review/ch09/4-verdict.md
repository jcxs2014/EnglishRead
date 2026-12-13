# ch09 判定表

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 拒绝三人局 Lauren/Taylor/Mia、not made for a trio | text/ch09_chapter_eight.txt:11-14 "We're not made for a trio"（素读 S1 邻近段 Tito's/Beauty & Essex/Mr. Purple 见 :14） | 一致 | 阻断0 |
| 断片后自认 limits push、「how else to be」 | text/ch09_chapter_eight.txt:20 邻近段 "limits are the very thing I like to push up against. I don't know how else to be."（块2 引语逐字） | 一致 | 阻断0 |
| 假 Instagram、expert enablers、Men ain't shit | text/ch09_chapter_eight.txt:26 "make fake Instagram accounts to stalk the entire ecosystem"；块3 "expert enablers… obscure reality to prove right"（同段） | 一致 | 阻断0 |
| Mercer Street 潜伏、Alex 发信号、Noah 侧脸闪光灯 | text/ch09_chapter_eight.txt:66 "While I lurk on Mercer Street… waiting for Alex to give me the signal"；块5 "Noah's profile in full view… I snap the picture and my flash goes off" | 一致 | 阻断0 |
| Muji exception、从不提名、kinship 比较 | text/ch09_chapter_eight.txt:130 邻近段 "Muji's the exception… never invokes his name… even closer than that with her family and Lauren"（块6 引语逐字；好友身份 "best friends since high school" 同段） | 一致（单方推断已在可质疑处标） | 阻断0 |
| SXSW 男方邀住不付票 Austin；LA 段 voice actor、六小时航班后 dropped his phone | text/ch09_chapter_eight.txt:140 "go to SXSW… tickets to Austin"；:143 "flew to LA… billionaire's mansion"；"My guy made good money being a voice actor"；"After the six-hour flight… he 'dropped his phone'"（块7 元数据） | 一致 | 阻断0 |
| Austin bar crawl 夺回全场目光、girlfriend 现身 | text/ch09_chapter_eight.txt:"join the group's bar crawl"；块8 "girlfriend of the guy Alex thought she was in love with… We don't need his gaze; we have everyone else's" | 一致 | 阻断0 |
| 结尾 YouTube 频道提议、共享账号 | text/ch09_chapter_eight.txt:183 "Would you start a YouTube channel with me?"；续 "let her make a new profile for us to share" | 一致 | 阻断0 |

取证命令：/usr/bin/grep -n "tickets to Austin\|flew to LA\|voice actor\|six-hour flight\|bar crawl\|YouTube channel" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch09_chapter_eight.txt" → :140/:143 及旅行段各命中，退出码 0。

逐字：8 块 segment_miss 0。对应：8/8。形态：non-fiction 画像合（H1「09. Chapter Eight」、块数 8 在 [5,12] 内、子项同众数）。断言：阻断 0；提示 1（字数约数）已修；「洛杉矶标签」核毕为正确表述，不作修改。

## 已核实为正确
- 「赴洛杉矶与奥斯汀旅行」与「洛杉矶男方…『dropped his phone』」原文 :140 SXSW/Austin、:143 flew to LA 同页对照，LA 航班后断联直接接在 LA 段落之后，md 标签与施事链正确，不得把 dropped his phone 的主语改成 Austin 男方或 Sofia 自行推断。
- 「三层转述」原文 "Alex's guy told her to tell me he 'dropped his phone'"，块7 句子结构与中文理解正确；不得把借口写成男方直接对 Sofia 说。
- 「Muji exception 系 Sofia 判断」原文块6 "judging by the intensity and length"，md 可质疑处1 已标单方；不得补写 Muji 本人表态或会面情节。
- 字数真值：len=12,440、split=2,297；概览现写 12,440（2,297 词）正确。
