# 4-verdict.md · ch14《the date i ruined》

审查方：T3 深审（本会话执行）｜底稿：`1-suread.json` → `2-machine.json` → `3-diff.md`
源：`text/ch14_chapter_14_augustin.txt`｜受审：`ch14 the date i ruined.md`

## 一、四组计数

| 组 | 计数 |
|---|---|
| 逐字 | 9/9（段 9，查无 0） |
| 对应 | 9/9 |
| 形态 | 9 块（本书建议 7–12）；H1/导航/子项齐全 |
| 断言 | 共核 7 条：相符 7 / 提示 0 / 阻断 0 / 跳过 0 |

## 二、判定表

| # | 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|---|
| V1 | Hannah 的生日补货清单、Sambucus nigra（接骨木） | `text/ch14:1` 一带；md 原句 1 | 植物名与中文「接骨木苗」相符 | 相符 |
| V2 | Beth 的钢管舞教室烧毁、重建审批旧怨 | `text/ch14` 原句 2；md 原句 2 | 相符 | 相符 |
| V3 | 海报标语 STAKE YOUR VOTE ON KOMAL 的双关 | `text/ch14` 原句 3；md 原句 3 | 标语与园艺桩细节相符 | 相符 |
| V4 | 相亲对象 Joe，Komal 接住被扫落的模型飞机 | `text/ch14` 原句 4；md 原句 4 | 施事为 Komal 接住，未反转 | 相符 |
| V5 | Augustin 否认 husker，并说「被当成凶手」让他受伤 | `text/ch14` 原句 6–7；md 原句 6–7 | 相符 | 相符 |
| V6 | Gideon/Alaric 把他的症状判成恋爱 | `text/ch14` 原句 8；md 原句 8 | 相符 | 相符 |

## 三、R4 逐块对应（9/9）

逐块核：原句 1 的生日清单与拒绝、原句 2 的监视与旧怨、原句 3 的海报双关、原句 4 的相亲动作、原句 5 的三小时打坐/静修营、原句 6 的「问 Gideon」、原句 7 的「吸血鬼听不见的音量」、原句 8 的「head-over-fangs」、原句 9 的全大写否认，全部与中文理解/关键词/为什么对应。施事：Joe 扫落模型、Komal 接住、Augustin 露獠牙/否认、Gideon 下诊断，无颠倒。

## 四、机器层

`chapter.sh --json`：rc=0、verdict ok；逐字查无 0、keyword_bad 0、cjk_low 0、template 0、hole 0；块数在本书建议区间。

## 五、已核实为正确

- “Sambucus nigra” 译「接骨木」正确（elderberry 的学名），未误译成「桑葚」。
- “head-over-fangs in love” 是 head-over-heels 的吸血鬼化改写，中文「一头獠牙地爱上了」保留造词，未还原成普通「神魂颠倒」。
- “I have not. I’m NOT falling for him” 的全大写否定在中文用「我没有…我没有爱上他」保留双重否认，未合成一句。
- “little outburst” 的 little 在中文「那次失控」中未译出，但为什么栏已说明「往轻里走」；属可接受的省译，不是事实错误。
