# ch04 判定（R4/R5）

| 块 | 引语↔中文理解 | 关键词 | 为什么这样写 | 施事三问 | 结论 | 档位 |
|---|---|---|---|---|---|---|
| 原句1 | 愿望成真，两人同乘公交去派对 | fieldwork / public bus / parties | 压掉等待，直接上车 | 同乘的是两人；愿望属于他 ✓ | 跨章改 ch02 | 阻断（已修） |
| 原句2 | 他催她入席；她抗议绰号 | French Fries / reports / made a face | 绰号成开场仪式 | 催的是他；抗议的是她 ✓ | 「一次也没要求」改「没有坚持」 | 提示（已修） |
| 原句3 | 她踉跄，他闻到香水 | whiff / delicate and floral / first rain | 嗅觉先于理智；两个「等待」比喻 | 踉跄的是她；闻的是他 ✓ | 通过 | — |
| 原句4 | 她说「这是我的热情」，笑像摆的 | my passion / staged / raised an eyebrow | 标题句被 staged 拆穿 | 答的是她；追问的是他 ✓ | 通过 | — |
| 原句5 | 她讲 Makati 易涝、等停课、准备撤离 | flood-prone / tuned in / evacuate | 答案从童年开始，长出职业选择 | 讲的是她；分饼干的是他 ✓ | 「小孩」→删年龄推断 | 提示（已修） |
| 原句6（新） | 她做过一年科技公司、学位对口却不合群 | international tech firm / one year / fit in | 从「有热情」变成「走过弯路」 | 工作的是她；认出品牌的是他 ✓ | 新增，补她的来路 | 阻断（已补） |
| 原句7（新） | 他爱历史、在 Iloilo 教书、去 Manila 读研 | history / Philippine history / Iloilo / grad school | 与她的天气故事镜像 | 讲的是他；听的是她 ✓ | 新增，补他的来路 | 阻断（已补） |
| 原句8 | 他问网上看的男人是谁；她受伤反问 | enough courage / hurt / guards up | 勇气与受伤贴在一起 | 问的是他；受伤的是她 ✓ | 通过 | — |
| 原句9 | 他想知道她，但得翻过前任的墙 | so much / fence—or wall / her ex | 篱笆→墙的自我修正 | 想靠近的是他；筑墙的是前任 ✓ | 通过 | — |
| 原句10 | 他认输，两人都笑，他心跳 | You win / smiling / heart jumped / patient | 僵局变游戏；耐心是主动选择 | 认输的是他；笑回来的是她 ✓ | 「第三次心跳」→「唯一一次」 | 提示（已修） |

## 跨章 / 断言
- 「ch02 他还在遗憾周六没能一起出勤」：ch02 text:65 April 拒绝 → 成立。
- 「ch03 结尾他刚给她起绰号」：ch03 text:592–597 → 成立。
- 「后面还会从 Nico 嘴里再说一次」：text:182 `It’s my passion.` → 成立。
- 「全章唯一一次直接写他的心跳」：`grep -n heart` → text:289（her heart）、text:399（His heart jumped），仅一处 his → 成立。

## 已核实为正确
- **她问的是「你笑什么」，不是他先笑她**：text:141 `Why are you laughing?` — 笑的人是他，发问的是她。
- **「这是我的热情」第一次由她说**：text:80；Nico 的重复在 text:182 — 方向正确。
- **饼干是 Nico 递给她、她摇头拒绝**：text:121 `shaking her head when Nico offered the cookies back to her` — 施事/受事正确。
- **他说「我们都有热情」不是否定她**：text:86 `I think none of us would be here if we weren’t passionate about the cause` — 先承认再追问。
- **她的 IT 学位与科技公司一年**：text:141 — 不是「一直做非营利」。
- **他在 Iloilo 教菲律宾史**：text:229 — 不是「在 Manila 教书」；读研才去 Manila。
