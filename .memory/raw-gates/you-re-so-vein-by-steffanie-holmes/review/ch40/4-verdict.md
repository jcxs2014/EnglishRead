# 4-verdict.md · ch40《a birthday in the village》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch40_chapter_40_augustin.txt`｜受审：`ch40 a birthday in the village.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 7/7（段 7，查无 0） |
| 对应 | 7/7 |
| 形态 | 7 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 3 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Komal 对朋友说 Hannah 是「父母为 Dusk Court Thrall、患罕见皮肤病的人类」 | `text/ch40` 原句 2；md 原句 2 | 谎话三要素齐全 | 相符 |
| V2 | Komal 安排 Hannah 当 Isis 与 Dora 一晚助手 | `text/ch40` 原句 3；md 原句 3 | 相符 | 相符 |
| V3 | Augustin 说「魔法是武器」 | `text/ch40` 原句 5；md 原句 5 | 相符 | 相符 |
| V4 | Dora 预言：监视者/审判/血圈/剑指 Hannah 喉咙 | `text/ch40` 原句 6；md 原句 6 | 四条异象顺序相符 | 相符 |
| V5 | 群聊：Cleopatra 空心发梳的毒、Lilac 可能知情 | `text/ch40` 原句 7；md 原句 7 | 线索方向正确 | 相符 |

## 三、R4 逐块对应（7/7）

逐块核：原句 1 的月光红衣女巫别针、原句 2 的谎话、原句 3 的「学上手」、原句 4 的在别人店里忙、原句 5 的「魔法是武器」、原句 6 的四条预言、原句 7 的 Lilac 两难，全部与中文理解/关键词/为什么对应。施事：Komal 带 Hannah/编谎，Augustin 戒备/心动，Dora 预言，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “whose parents are Thralls at Dusk Court” 是 Komal 编的谎话，中文保留「父母是 Dusk Court 的 Thrall」，未写成事实。
- “Hannah laid out over a large stone … a sword swinging for her throat” 译「Hannah 躺在月光下的一块大石上，一把剑正朝她的喉咙挥下去」，对象与动作正确。
- “magic isn’t hope. It’s a weapon.” 译「魔法不是希望。它是武器。」两句定义未合并。
- “She hasn’t opened the tourist office” 译「她没开自己的旅游办公室」，否定对象正确。
