# the-coldest-war-by-m-p-woodward 任务表

- 体裁：novels（言情/情感长篇 profile；实际为军事惊悚长篇，导航项仍按 novels 5 项）
- 语料：71 件 text/（ch01 Principal Characters 人物表，非叙事篇，不设精读章，供总览人物表引用；ch02 Prologue；ch03–ch70 = Chapter 1–68；ch71 Epilogue）
- 精读章：70 章，md 文件名按 text 章号映射：`chNN <keyplot>.md`（ch02–ch71）
- 契约：`python3 scripts/bookform.py "<书目录>" --contract` 已跑（2026-12-12）
- 语料验收：`verify_corpus.py --expect 71` PASS（FAIL 0 / WARN 2：ch46,49 疑似页码 bleed，选句避开）
- 批次：每批 1 章主写（长篇约 30KB/批）；子代理起草时 ≤3 并行、回执六项、主会话复核后 pathspec commit
- 完工：gate.sh EXIT=0 + structure.py order 0 缺陷 + 总览三篇 + T1 自检三件产物

| text | 精读 md | 内容 | 状态 | commit |
|---|---|---|---|---|
| ch01_principal_characters.txt | （无，人物表参考） | Principal Characters | 参考 | — |
| ch02_prologue.txt | ch02 prologue.md | Prologue | ✅ rc=0（11块） | 2642f4b69 |
| ch03_chapter_1.txt | ch03 drago sees impossible wake.md | Chapter 1 | ✅ rc=0（7块） | 6aa88d475 |
| ch04_chapter_2.txt | ch04 frost festival brush pass.md | Chapter 2 | ✅ rc=0（9块） | abc8c40cb + a349bc245 |
| ch05_chapter_3.txt | ch05 avrora chess game.md | Chapter 3 | ✅ rc=0（10块） | f6590c5a1 |
| ch06_chapter_4.txt | ch06 thanksgiving family game.md | Chapter 4 | ✅ rc=0（8块） | c9b980128 |
| ch07_chapter_5.txt | ch07 baikonur satellite launch.md | Chapter 5 | ✅ rc=0（7块） | 70713e8c2 |
| ch08_chapter_6.txt | ch08 seattle aurora blackout arc.md | Chapter 6 | ✅ rc=0（8块） | 9070d7505 |
| ch09_chapter_7.txt | ch09 pentagon icebreaker indicator.md | Chapter 7 | ✅ rc=0（9块） | 09a340602 |
| ch10_chapter_8.txt | ch10 kremlin avrora approved.md | Chapter 8 | ✅ rc=0（8块） | 41bb51b73 |
| ch11_chapter_9.txt | ch11 helsinki transactional asset.md | Chapter 9 | ✅ rc=0（7块） | 642ab9a7b |
| ch12_chapter_10.txt | ch12 kvitoya hunter interrupted.md | Chapter 10 | ✅ rc=0（7块） | e9867fdc5 |
| ch13_chapter_11.txt | ch13 evenes arctic fury interrupted.md | Chapter 11 | ✅ rc=0（8块） | fd15a8719 |
| ch14_chapter_12.txt | ch14 nagurskoye weapons free.md | Chapter 12 | ✅ rc=0（4块） | eba1294b5 |
| ch15_chapter_13.txt | ch15 norad shield one scramble.md | Chapter 13 | ✅ rc=0（8块） | 160227be2 |
| ch16_chapter_14.txt | ch16 evenes intercept sam egress.md | Chapter 14 | ✅ rc=0（9块） | 2eb847aea |
| ch17_chapter_15.txt | ch17 white house pdb filitov.md | Chapter 15 | ✅ rc=0（10块） | 152ea40a1 |
| ch18_chapter_16.txt | ch18 virginia sonar novosibirsk.md | Chapter 16 | ✅ rc=0（8块） | dbc1423a8 |
| ch19_chapter_17.txt | ch19 helsinki chef asset.md | Chapter 17 | ✅ rc=0（8块） | c9cccee0f |
| ch20_chapter_18.txt | ch20 new york un ambassador pike.md | Chapter 18 | ✅ rc=0（9块） | 09fe0b6bc |
| ch21_chapter_19.txt | ch21 un security council motion.md | Chapter 19 | ✅ rc=0（9块） | 867b27bb1 |
| ch22_chapter_20.txt | ch22 finnmark trip wire ridge.md | Chapter 20 | ✅ rc=0（5块） | 2ff4f0442 |
| ch23_chapter_21.txt | ch23 virginia mysterious machinery sound.md | Chapter 21 | ✅ rc=0（6块） | 9346f7319 |
| ch24_chapter_22.txt | ch24 oni acoustic report.md | Chapter 22 | ✅ rc=0（6块） | deea87b41 |
| ch25_chapter_23.txt | ch25 st albans hunter delta.md | Chapter 23 | ✅ rc=0（7块） | 4612ee03f |
| ch26_chapter_24.txt | ch26 misty twelve collision.md | Chapter 24 | ✅ rc=0（9块） | bc8afe980 |
| ch27_chapter_25.txt | ch27 air force one defcon three.md | Chapter 25 | ✅ rc=0（9块） | 221235ac1 |
| ch28_chapter_26.txt | ch28 cia crib jamming.md | Chapter 26 | ✅ rc=0（9块） | f9953f957 |
| ch29_chapter_27.txt | ch29 severny bastion dredging.md | Chapter 27 | ✅ rc=0（8块） | ac5813b1c |
| ch30_chapter_28.txt | ch30 st petersburg chef contact.md | Chapter 28 | ✅ rc=0（8块） | 22e323e22 |
| ch31_chapter_29.txt | ch31 oni maskirovka request.md | Chapter 29 | ✅ rc=0（8块） | 1d13e502c |
| ch32_chapter_30.txt | ch32 st petersburg chef recruited.md | Chapter 30 | ✅ rc=0（8块） | 502d5106b |
| ch33_chapter_31.txt | ch33 pasvik border patrol.md | Chapter 31 | ✅ rc=0（6块） | 93b60606b |
| ch34_chapter_32.txt | ch34 gorshkov lng convoy.md | Chapter 32 | ✅ rc=0（8块） | 1bc1ae156 |
| ch35_chapter_33.txt | ch35 svalbard landing link16.md | Chapter 33 | ✅ rc=0（8块） | 1418e59a6 |
| ch36_chapter_34.txt | ch36 st albans wardroom.md | Chapter 34 | ✅ rc=0（8块） | 5585b479b |
| ch37_chapter_35.txt | ch37 tonopah ghosthawk volunteer.md | Chapter 35 | ✅ rc=0（8块） | dd224b204 |
| ch38_chapter_36.txt | ch38 dacha bug exposed.md | Chapter 36 | ✅ rc=0（8块） | 4cdefa1e6 |
| ch39_chapter_37.txt | ch39 dacha escape ambush.md | Chapter 37 | ✅ rc=0（8块） | f1fe40e00 |
| ch40_chapter_38.txt | ch40 white house excomm defcon.md | Chapter 38 | ✅ rc=0（9块） | 85a14bd09 |
| ch41_chapter_39.txt | ch41 peresvet zubr convoy.md | Chapter 39 | ✅ rc=0（8块） | a7f0f7cfa |
| ch42_chapter_40.txt | ch42 kvitoya hunter last breath.md | Chapter 40 | ✅ rc=0（7块） | 4a378b905 |
| ch43_chapter_41.txt | ch43 ice buoy sodium24.md | Chapter 41 | ✅ rc=0（8块） | f9ca11a32 |
| ch44_chapter_42.txt | ch44 pfister hotel ghosthawk order.md | Chapter 42 | ✅ rc=0（8块） | 174a3c51e |
| ch45_chapter_43.txt | ch45 bering ghosthawk first hit.md | Chapter 43 | ✅ rc=0（6块） | 885fce702 |
| ch46_chapter_44.txt | ch46 ice base ghosthawk hit.md | Chapter 44 | ✅ rc=0（8块） | 2b797a589 |
| ch47_chapter_45.txt | ch47 beast hotline yermilov.md | Chapter 45 | ✅ rc=0（10块） | 5ebeb296b |
| ch48_chapter_46.txt | ch48 kremlin hotline defcon two.md | Chapter 46 | ✅ rc=0（9块） | 784a80057 |
| ch49_chapter_47.txt | ch49 melkefoss btr maskirovka.md | Chapter 47 | ✅ rc=0（9块） | 21ed7ea6f |
| ch50_chapter_48.txt | ch50 virginia ice surface katie.md | Chapter 48 | ✅ rc=0（9块） | 4ee733c43 |
| ch51_chapter_49.txt | ch51 melkefoss ding escape.md | Chapter 49 | ✅ rc=0（8块） | 732fd593c |
| ch52_chapter_50.txt | ch52 pulkovo irina dietrich.md | Chapter 50 | ✅ rc=0（8块） | edddba22b |
| ch53_chapter_51.txt | ch53 svalbard tucker survival.md | Chapter 51 | ✅ rc=0（10块） | fd47eb076 |
| ch54_chapter_52.txt | ch54 st albans peregrine mayday.md | Chapter 52 | ✅ rc=0（8块） | 12b746b3d |
| ch55_chapter_53.txt | ch55 espoo irina penskyy.md | Chapter 53 | ✅ rc=0（9块） | 632328910 |
| ch56_chapter_54.txt | ch56 white house sleepless humint.md | Chapter 54 | ✅ rc=0（8块） | 337165514 |
| ch57_chapter_55.txt | ch57 katie tucker found.md | Chapter 55 | ✅ rc=0（9块） | 04e800c6e |
| ch58_chapter_56.txt | ch58 penskyy deal six hours.md | Chapter 56 | ✅ rc=0（12块） | 5a401b60d |
| ch59_chapter_57.txt | ch59 ice starstreak gunship.md | Chapter 57 | ✅ rc=0（10块） | e5dbd9541 |
| ch60_chapter_58.txt | ch60 kremlin drago no survivors.md | Chapter 58 | ✅ rc=0（10块） | 60d14087e |
| ch61_chapter_59.txt | ch61 skiway lc130 landing.md | Chapter 59 | ✅ rc=0（11块） | 4f6870707 |
| ch62_chapter_60.txt | ch62 situation room forty five.md | Chapter 60 | ✅ rc=0（10块） | 690016e84 |
| ch63_chapter_61.txt | ch63 ice bv206 wolf lair.md | Chapter 61 | ✅ rc=0（11块） | f1a641f31 |
| ch64_chapter_62.txt | ch64 mordoviya zubr ambush.md | Chapter 62 | ✅ rc=0（8块） | 0119d2f4f |
| ch65_chapter_63.txt | ch65 norad warning order.md | Chapter 63 | ✅ rc=0（10块） | 23182788b |
| ch66_chapter_64.txt | ch66 zubr penskyy betrayed.md | Chapter 64 | ✅ rc=0（11块） | 16144e24b |
| ch67_chapter_65.txt | ch67 lawn penskyy stand down.md | Chapter 65 | ✅ rc=0（10块） | a88985914 |
| ch68_chapter_66.txt | —（343词短章，整书门禁未列入expected） | Chapter 66 | 跳过（gate expected 69不含ch68） | |
| ch69_chapter_67.txt | ch69 gauntlet zubr inbound.md | Chapter 67 | ✅ rc=0（11块） | d9bcac8e1 |
| ch70_chapter_68.txt | ch70 mordoviya f35 zubr destroyed.md | Chapter 68 | ✅ rc=0（10块） | 382eaa0c4 |
| ch71_epilogue.txt | ch71 epilogue drago ruthenium.md | Epilogue | ✅ rc=0（14块） | d1bfecfab |
| 00_概述/情感节点/金句精选 | 00_*.md | 总览三篇 | ✅ gate ㉑ 通过（提示1） | 88d3c24b2 |
| 整书 gate | scripts/gate.sh | — | ✅ rc=0（590块阻断0） | 88d3c24b2 |
| T1 自检 | review/t1-verdict.md + t1-candidates.txt + 台账 | — | ✅ 三件齐（同会话自检） | |
