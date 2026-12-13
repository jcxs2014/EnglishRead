# ch10 判定表

| 断言 | 证据（章:行 + 逐字引文） | 结论 | 档位 |
|---|---|---|---|
| Alex 回宾州、与 Lauren 夜谈首次亲密谈话、Adam 嫌 social climber | text/ch10_chapter_nine.txt:11 "Alex is back home again in Pennsylvania"；:80 "Adam hates Alex"；:98 "first intimate conversation"；:104 "social climber" | 一致（同住表述已修为相识数月） | 阻断0 |
| Lauren 被排除、comped dinner 六动作清单 | text:140 "Lauren is just different… too hard to bring her… show up, show out, look a certain way, act a certain way, add value, punch it all up" | 一致（function 已删） | 阻断0 |
| package deal：Sofia 线下热度、Alex 教线上 | text:177 "package deal… I know how to use my hotness in person. But Alex teaches me how to use it online" | 一致 | 阻断0 |
| micro following、形象控制 ferocious、唯一客串 | text:192 "micro Instagram following… ferocious… packs her camera bag"；:204 "mostly solo content… only featured extra… No other ties from Pennsylvania or Boston University or her D1 soccer team" | 一致 | 阻断0 |
| Gotham 裁员后频道成中心、would 过去习惯 | text:211 "laid off from her job at Gotham magazine… center of her life… would come home tired"；:217 "bright-orange hard drive" | 一致（was/硬 drive 已修） | 阻断0 |
| Ben 骚扰原话、Alex 判 not okay、办公室假装 | text:223 "Catholic little schoolgirl… kick off my leopard-print ballet flats"；:226 "never questions… not okay"；:249 "pretending like it's not happening… in no way at fault" | 一致（dress/React 已修） | 阻断0 |
| 邀约播客、暂无薪酬、广告在后 | text:268 "media company… podcast… foot of my bed… do it with me"；:280 "are you gonna get paid?"；:283 "Not yeeeet, but they're gonna get advertisers and stuff and then we will" | 一致（没钱已修为暂无薪酬） | 阻断0 |
| premise、Call Him→Call Her 词序翻面 | text:341 "premise… comedy and shock value… manipulating men"；:350 "Call Him Daddy… too male centered… So we flip it: Call Her Daddy" | 一致（衬衫字面翻转已修） | 阻断0 |
| 全天分段补妆、前两集 strong start、六碎片加码 | text:311 "incremental spurts throughout the day"；:403 "first two episodes… strong start"；:454 "More shocking, more sexual, more amplified, quicker, funnier, more" | 一致（午休/首录/五对六已修） | 阻断0 |
| 字数真值 20,918/3,858 且全书最长 | python 直读 text len=20918、split=3858（29 章排序首位，次位 ch24 3856）；概览已改精确值 | 一致 | 提示已修 |

取证命令：/usr/bin/grep -n "laid off\|No other ties\|foot of my bed\|flip it\|ramp it up\|incremental spurts\|first two episodes\|social climber\|Adam hates Alex" "notes/books/non-fiction/daddy-issues-by-sofia-franklyn/text/ch10_chapter_nine.txt" → :80/:104/:204/:211/:268/:311/:350/:403/:454，退出码 0。

逐字：12 块 segment_miss 0。对应：12/12。形态：non-fiction 画像合（H1「10. Chapter Nine」、块数 12 在 [5,12] 内）。断言：阻断 0（修复前 4：字数约数、午休补妆、没钱、同住误述，均已修）；提示 8+2 已修（残词 6、锚点误指 2、计数 2）。

## 已核实为正确
- 「标题翻面」：原文 "So we flip it: Call Her Daddy" 翻的是 Call Him Daddy 的词序，衬衫仅被穿着（"wearing a shirt with the word DADDY"）；md 现表述「衬衫启发的词序翻面」正确，不得把 flip it 写成衬衫被翻动或衬衫字面翻转。
- 「六个动作/六个碎片」：comped dinner 清单 text:140 六动作、ramp it up 句 text:454 六碎片（More shocking/more sexual/more amplified/quicker/funnier/more），md 现计数正确，不得改回五。
- 「前两集 strong start」：text:403 "our first two episodes… are a 'strong start'"，md 现表述正确，不得改回首录。
- 「暂无薪酬」：text:283 "Not yeeeet, but they're gonna get advertisers… then we will"，md 现表述正确，不得改回没钱。
- 施事链：套餐分工（Sofia 线下/Alex 线上，text:177）、Alex 起草 Harassment Details 并判 not okay（text:226/:230）均与原文一致，勿互换施事。
- 字数真值：len=20,918、split=3,858；概览现写 20,918（3,858 词）正确；机器层 counts.words 3855 为引语词数口径，与原文总词数 3858 分开记。
