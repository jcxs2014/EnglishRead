# ch23 判定表（T3深审）

覆盖：R1→R2→R3→R4逐块4/4。取证：/usr/bin/grep -n "only option" text/ch23_23.txt → 113行命中，退出码0。

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 安全屋攻不破判断未入块 | text/ch23_23.txt [2978-3115] "too strong for mortar attack, even if we make a direct hit" vs md全文 | 导航概括有据 | 提示 |
| 开场攻击/信号中断未入块 | [20-193] vs md仅导航 | 次要 | 提示 |
| B1为什么引引语外无信号句 | 引语止于 disgust，素读2无信号在次句 | 一句外延 | 提示 |
| B4读者提示only option | text:113 "‘It’s her only option.’" | 有据 | 已核实为正确 |
| B3两百米坦克 | 引语 "Two hundred metres away, a Russian-made lightweight tank from the ageing Sprut series was crawling towards the perimeter." | 数字型号一致 | 已核实为正确 |

四组数：逐字4/4｜对应4/4｜形态5项齐｜断言阻断0、提示3。

## 已核实为正确
- B2定位器失效条件：引语尾 "but not if the mobile network was down"，理解「移动网络断则不可用」方向正确。
- 一句话总结双失效（保险箱电话+鞋内定位器）与素读2/3闭环一致。
