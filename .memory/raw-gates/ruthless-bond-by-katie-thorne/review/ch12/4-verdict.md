# ch12 · T3 判定表

- 章：Chapter Twelve（`ch12 chapter twelve.md`）
- R1：独立子代理，只读 `text/`，8 条，锚点 8/8；本轮全文对账。
- R2：`2-machine.json`；修复后 verdict=ok，13 块、26 片段、查无 0；13 块提示超常见区间但不阻断。
- 覆盖：全章 13 块逐块 R4＋R5；无未审块。

## R4 逐块对应

| 块 | 源文行 | 中文对应引语 | 施事/受事 | 档位 |
|---|---:|---|---|---|
| 1 | 14/17/23/29 | ✓ 无明显变化＋饱足控制＋五秒离开 | ✓ Sophia 感受/Dominic | 通过 |
| 2 | 32 | ✓ 父亲合作者暴力后平静 | ✓ Marco/父亲合作者 | 通过 |
| 3 | 83/86 | ✓ `Not human`＋读三四五次 | ✓ Sophia 破译 | 阻断→已修 |
| 4 | 107 | ✓ 真相的重量 | ✓ Sophia 自述 | 通过 |
| 5 | 113/116 | ✓ 三周/21 天与不信死因 | ✓ Sophia 对照 | 通过 |
| 6 | 143/146/149 | ✓ accounts＋safe plan＋buzz | ✓ Dominic 请求/Sophia 决定 | 通过 |
| 7 | 212/218/224 | ✓ 父亲问答 | ✓ Sophia 问/Dominic 答 | 阻断→已修 |
| 8 | 236 | ✓ 手腕脉搏与热 | ✓ Dominic 触/Sophia 感受 | 通过 |
| 9 | 254 | ✓ 首次亲吻边界越过 | ✓ Dominic 主动/Sophia 回应 | 通过 |
| 10 | 263/266/269 | ✓ 第二次亲吻/脖颈/牙 | ✓ Dominic 主动/Sophia 迎合 | 阻断→已修 |
| 11 | 272 | ✓ 两英尺/金眼闪现 | ✓ Dominic 抽离 | 通过 |
| 12 | 284/296/311 | ✓ not ready/not stop/不可撤销/不追 | ✓ Dominic 宣告/Sophia 不追 | 阻断→已修 |
| 13 | 323/326 | ✓ already undone/irreversible | ✓ Sophia 自述 | 通过 |

## R5 判定表

| 断言 | 证据 | 结论 | 档位 |
|---|---|---|---|
| 父亲 `Not human` 完全缺失 | `:83` `They’re not what they seem. Not human.`；`:86` read three/four/five | 核心认知转折缺失；已补块 | **阻断（已修）** |
| Marco 问答完全缺失 | `:212` `What was my father to you?`；`:218/:224` Marco 回答 | 关键人物证据缺失；已补块 | **阻断（已修）** |
| 第二次亲吻缺失 | `:269` `The second kiss is longer, deeper.` | 关键亲密升级缺失；已补块 | **阻断（已修）** |
| `not ready` / `You become mine` 缺失 | `:284` `you’re not ready`；`:296` `In a way you can’t undo.`；`:311` `I don’t.` | 关系节点缺失；已补块 | **阻断（已修）** |
| 13 块超常见区间 | chapter rc=0，硬限 15 | 非阻断提示 | 提示 |
| already undone | `:326` `I’m already undone.` | 成立 | 已核实为正确 |

## 分组计数

- **逐字**：13/13 块，26 片段，MISS 0。
- **对应**：阻断 4（已修），提示多项，假红 0。
- **形态**：H1/导航/子项/编号全过；13 块，提示 1，不阻断。
- **断言**：阻断 4（已修），提示保留，假红 0。

## 已核实为正确（防误修）

1. `:83` 的 `Not human` 来自 Marco 的笔记，不是 Sophia 凭空猜测。
2. `:296` 的 `You become mine` 是 Dominic 对 Sophia 说，不是 Sophia 的请求。
3. `:311` 的 `I don’t` 是不追回 Dominic，不代表不继续调查。
