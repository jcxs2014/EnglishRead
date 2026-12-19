# ch02 R3 对账 / R4 逐块

- 语料：`text/ch02_novel_kick.txt`（530 字符）
- R1 素读：`1-suread.json` 7 条事实，锚点 7/7（range 校验通过）
- 机器：`2-machine.json` verdict=ok；`chapter.sh` rc=0

## R3 三张单子

### 漏
- 无。R1 的 7 条（要读者参与、朗读字体样式、无论在哪都要照做、作者相信读者会照做、两次示范、第一句被嫌 lacklustre、第二句受夸后宣布开读、落款 2026 年 2 月）由 2 块覆盖。

### 编
- 无。md 未引入原文没有的人物、书名或数字。

### 错
- 无。原句 2 落款 `Feb 2026`（text/ch02:39 附近）与 md「2026 年 2 月」一致。

## R4 逐块（2 块）

- Q1：引语（要读者 join in、展示朗读字体、公交/床/咖啡馆/火车）↔ 分析逐项对应；`Read aloud now.`、`Bus, bed, coffee shop, train.` 均逐字。
- Q2：引语（两句示范＋作者点评＋署名）↔ 分析准确复述两句示范的中文意思与「先失败后满意」的喜剧结构；`lacklustre` / `Much better` / `get stuck in` 均逐字。

## 机器层复跑
- `bash scripts/chapter.sh "<ch02 md>"` → rc=0
- `python3 scripts/verify_fragments_indep.py "<book>"` → ch02 片段全命中
