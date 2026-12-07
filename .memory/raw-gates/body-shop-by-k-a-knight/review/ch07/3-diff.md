# ch07 差异台账（R3：漏 / 编 / 错）

- 机器层：`bash scripts/chapter.sh "notes/books/novels/body-shop-by-k-a-knight/ch07 alistair.md" --json` → `verdict: ok`（rc=0），引语块 6。

## 逐块核对（R4 前置：引语逐字 / 中文↔引语 / 关键词∈引语 / 为什么这样写↔本块）

| 块 | 引语逐字 | 中文理解 | 关键词 | 为什么这样写 | 施事三问 |
|---|---|---|---|---|---|
| 1 | ✅ 对 `text/ch07` 段级切分全命中 | ✅ 与引语同指 | ✅ 出于本块 | ✅ 落在本块措辞上 | ✅ 谁做/谁的/谁说 无倒置 |
| 2 | ✅ 对 `text/ch07` 段级切分全命中 | ✅ 与引语同指 | ✅ 出于本块 | ✅ 落在本块措辞上 | ✅ 谁做/谁的/谁说 无倒置 |
| 3 | ✅ 对 `text/ch07` 段级切分全命中 | ✅ 与引语同指 | ✅ 出于本块 | ✅ 落在本块措辞上 | ✅ 谁做/谁的/谁说 无倒置 |
| 4 | ✅ 对 `text/ch07` 段级切分全命中 | ✅ 与引语同指 | ✅ 出于本块 | ✅ 落在本块措辞上 | ✅ 谁做/谁的/谁说 无倒置 |
| 5 | ✅ 对 `text/ch07` 段级切分全命中 | ✅ 与引语同指 | ✅ 出于本块 | ✅ 落在本块措辞上 | ✅ 谁做/谁的/谁说 无倒置 |
| 6 | ✅ 对 `text/ch07` 段级切分全命中 | ✅ 与引语同指 | ✅ 出于本块 | ✅ 落在本块措辞上 | ✅ 谁做/谁的/谁说 无倒置 |

## 章节级断言核对

- 视角：Stevie
- 已核：`a playground for adults`、`ten questions`、Rafiel 在场、`ice cold`、`You’re late` / `half an hour ago`

## 差异（阻断）

### M1 · 编造｜导航「她看见一辆怠速的黑车后脸色发白」
- 取证：`text/ch07_chapter_7.txt:300` `my eyes going back to the idling vehicle, wondering if they are here for me or her`：观察者是 Ali，原文无「黑色」，也无脸色发白
- 处置（已修，2026-12-07，`chapter.sh` 复跑 rc=0）：改前一行 → 改为「他回头去看那辆怠速的车，猜它是冲自己还是冲她来的；她送他回去之后，人已经先站在她门外，用手机查那辆车」

### M2 · 施受反转｜导航「送她回家后」
- 取证：`text/ch07_chapter_7.txt` `By the time she arrives home after dropping me off, I’m already outside her place`：是她送他
- 处置（已修，2026-12-07，`chapter.sh` 复跑 rc=0）：改前一行 → 并入上句：改为「她送他回去之后」

