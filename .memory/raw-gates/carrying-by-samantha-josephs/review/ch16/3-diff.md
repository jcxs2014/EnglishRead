# ch16 三张单子（R3）

- 原文：`text/ch16_chapter_16.txt`（7,339 字符）
- md：`ch16 our baby.md`
- R1：7 条事实，锚点全部命中。
- 修复：交换原 block 1/2（原文 false-positive 在前、第二次验孕在后）；新增 block 4（茶杯摔碎/Leon 当众欢呼），旧 4–5 顺延为 5–6。

## 漏（素读有、md 无）

| # | 素读事实 | 原文 | md 状态 | 判定 |
|---|---|---|---|---|
| 1 | 护士抽血，Leon 在场，Roger 被迫参与并明显不快 | `text/ch16_chapter_16.txt:11` "One of the nurses... draws Martha’s blood." | 无块覆盖 | 提示（场景背景） |
| 3 | Leon 请半天假、以家庭急事为由陪她拿结果 | `text/ch16:18` "He said that was a great idea..." | block 2 只写第二次验孕，未写请假 | 提示（行动细节） |
| 5 | Roger 私人手机告知结果，她震惊摔碎茶杯，全餐厅看向她 | `text/ch16:67` "She drops the teacup..." | 原 md 无块覆盖 | **阻断（已补 block 4）** |
| 6 | Leon 站起挥拳欢呼「我要当爸爸了」，全餐厅欢呼 | `text/ch16:69` "Leon stands up, celebrating..." | 原 md 无块覆盖 | **阻断（同一块已补）** |

覆盖：2（第二次验孕）→ block 2；4（假阳性/流产）→ block 1；7（卵巢/子宫/晕倒）→ block 5/6。

## 编（md 有、原文无）

无。新增 block 4 的引语逐字取自 `ch16:67–73`。

## 错（两边都有但不一致）

| 断言 | 原文 | 判定 |
|---|---|---|
| 原块序：false-positive 段在原文中先于第二次验孕段 | `ch16:15` vs `ch16:18` | 块序倒置，已交换并重编号；`structure order` 复跑归零 |
