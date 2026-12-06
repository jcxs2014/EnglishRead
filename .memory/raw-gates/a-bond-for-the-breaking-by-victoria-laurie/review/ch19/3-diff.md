# ch19 对账（R3）

参照：`text/ch19_chapter_19.txt` 与 `review/ch19/1-suread.json`（8 条事实 / 8 条关系 / 12 个数字）。

## 漏（素读有、md 无）

- **阻断**：面具在 Veda 指尖碰到前**消失**（R1 事实 6，`text/ch19:301`）。md 块 9 只说“我就把面具送给你”，未写它随即消失，读者会误以为 Veda 真拿到了信物。已在块 9 读者视角补明“这份礼物从头到尾是假的”。
- **提示**：Gib 在借给 Ursula 的裙子里缝了麦克风，把声音传回停车楼上的 Dovey/Finn（R1 事实 1，`text/ch19:21`）；Falcon 拿走小瓶后瓶子从桌上消失（事实 4）；Dovey 以 Petra 身份要求 Elric 为她的随从降下 wards（事实 5）。md 由“双线监视”与上下文带过，未逐条落块。

## 编（md 有、原文无）

- 无。

## 错（两边都有但不一致）

- **阻断**：块 4 把“she”解成 Ursula：“Ursula 说，Ursula 知道有东西阻止 Falcon…”。原文是 Ursula 转述 **Petra** 的话（`She understands something is preventing you...`，`text/ch19:...`），主体是 Petra，不是 Ursula。已改为“Ursula 转述 Petra 的话：Petra 知道…”。
- 其余核对：两百年、两天前账单、六个宫廷中的三个、6 英寸/50 磅、15 英尺、100 英尺、6 英尺 3、离地两英尺、十枚戒指、几十上百名杀手——均与原文一致。

## 结论

阻断 2（面具消失缺失、Petra/Ursula 主体混淆），均已改；提示 3。修后 `chapter.sh` rc=0。
