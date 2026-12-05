# ch34 The Pitcher Plant’s Tale · R4 逐块裁定

方法：每块核「引语 ↔ 中文理解 ↔ 关键词 ↔ 为什么这样写」，每块过施事三问；数字/专名回 `text/ch34_33_the_pitcher_plant_s_tale.txt` 取证。

| 块 | 引语要点 | 中文理解 | 关键词 | 为什么 | 施事三问 | 裁定 |
|---|---|---|---|---|---|---|
| 1 | 食物链每环损耗，所谓 10% 规则；食草生物量约为食肉十倍 | 对：能量账 | 均在引语内 | “数字为建立反常尺度”判断准确 | 主语 energy/herbivores；carnivores 为捕食者 | 正确 |
| 2 | 有些植物翻盘、反转能量流；吃昆虫，哪怕只是光合补充 | 对：全章转折 | 均在引语内 | “turn the tables 把生态写成博弈”判断准确 | 主语 plants；insects 为猎物 | 正确 |
| 3 | 捕虫瓶习性至少在三个科独立演化：新大陆 Sarraceniaceae、旧大陆 Nepenthaceae；海克尔画 Nepenthes | 对：趋同+图像来源 | 均在引语内 | “同一方案被反复发明”判断准确 | 施事=自然选择/演化；Haeckel 为绘图者 | 正确 |
| 4 | 花蜜在 peristome；唇滑→昆虫落水淹死→酶消化；滑壁防逃 | 对：陷阱四步 | 均在引语内 | “引—滑—淹—消化—防逃”判断准确 | 主语 nectar/peristome；insects 为受害者 | 正确 |
| 5 | 瓶子草借动物颚切碎食物；不只抓野物，还养 nepenthephiles | 对：借牙+家畜 | 均在引语内 | “wild/domestic 把生态写成农业”判断准确 | 施事=plant 养；nepenthephiles 为住客 | 正确 |
| 6 | 瓶内 motley infauna（蛆/螨/蜘蛛）免疫消化酶；用颚嚼碎猎物扩大酶接触面 | 对：借牙的具体做法 | 均在引语内 | “住客替植物做咀嚼工作”判断准确 | 施事=infauna 咀嚼；enzymes 为消化者 | 正确 |
| 7 | 瓶水不臭、富氧；内壁叶绿素多于外壁——反常，除非有特殊原因 | 对：报酬假说 | 均在引语内 | “三个反常指向供氧报酬”判断准确 | 主语 water/cells；plant 为可能供氧者 | 正确 |
| 8 | 想象你是工蚁：唇湿→落瓶不回；唇干→回巢留化学踪迹招募 | 对：干湿两种命运 | 均在引语内 | “让读者体验选择”判断准确 | 施事=worker ant 招募；nectar 为诱饵 | 正确 |
| 9 | Bauer 用滴灌控制 N. rafflesiana 单瓶干湿；间歇干湿比持续湿滑抓到更多蚂蚁 | 对：实验检验 | 均在引语内 | “控制干湿、三组交代清楚”判断准确 | 施事=Bauer 等操控；pitchers 为处理对象 | 正确 |
| 10 | 植物界自然选择也马基雅维利；下一则不会反对 | 对：格言收束 | 均在引语内 | “Machiavellian 概括操纵/利用”判断准确 | 说话人=Dawkins；next Tale 指 ch35 | 正确 |

## 汇总

- **阻断 0**。
- **提示 2（不修）**：茅膏菜/捕蝇草等前置例子、瓶盖功能未明，均为取舍；依据见 `3-diff.md`。
- **假红 0**。

## 已核实为正确

- 10/10 块引语逐字命中 `text/ch34_33_the_pitcher_plant_s_tale.txt`（`chapter.sh` rc=0；`quotes.py verbatim --full` 全书 410/410）。
- 10/10 块四对语义对位；施事三问无倒置、无错挂；三组处理（间歇/持续湿/持续干）未混。
- 概览字符数 8,225 与 `wc -m` 一致；论证结构 8 条证据全部可回原文（Machiavellian、ingenious hypothesis、so-called、Nepenthes rafflesiana、peristome 各命中）；可质疑处 4 条均有原文依据。
- 词汇三档 14 条例句逐条 `grep -c` 命中本章 text。
- 章末“下一则 Tale”指 ch35 兰花，顺序正确。
