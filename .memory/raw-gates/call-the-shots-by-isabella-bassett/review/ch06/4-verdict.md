# ch06 判定表（R5）

| 断言 | 证据（章:区间） | 结论 | 档位 |
|---|---|---|---|
| 「政府的人也去查了 Beaumont House」 | `text/ch06:92` "another lot of them have gone up to Beaumont House"（转述，非亲见） | md 一句话总结写「Beaumont House 也被查过」——比原文的「听说另一拨人上去了」更实 | 提示（改「据说另一拨人上了 Beaumont House」） |
| 「4:05 的枪声、4:15 的致命一枪」 | `text/ch06:161` "at about 4:05 or 4:10 we heard a shot"；`:167` "Sir Nigel was shot at 4:15" | 一致（4:05 是「4:05 或 4:10」的约数，md 取 4:05 不算错） | 通过 |
| 「Elsie 听见灌木窸窣」 | `text/ch06:167` "Elsie mentioned hearing a rustling in the bushes" | 一致 | 通过 |
| 「警告枪」出自 Ogden | `text/ch06:194` | md 导读归属 Ogden，正确 | 通过 |
| 原句 5「three men in dark suits come out」 | `text/ch06:92` 邻域 | md「下来三个穿深色西装的男人」逐字对应 | 通过 |
| 词汇 9 条例句 | 逐条 `in text/ch06` 9/9（check_vocab FAIL 0） | 成立 | 通过 |

## 已核实为正确
- `text/ch06_chapter_6.txt:92` 是 Miss Garner 转述的「另一拨政府的人」，md 未把它写成夫人亲眼所见，主语处理正确。
- `text/ch06_chapter_6.txt:161` 叙述者把「4:05 或 4:10 听见」与「走到老橡树十余分钟、再到小屋十余分钟 ⇒ 4:30」串成一条链，md 原句 7 只取「至少十五分钟」这一结论，未把 4:30 说成中枪时刻。
- `text/ch06_chapter_6.txt:167` 叙述者推断「凶手等女仆走开才开枪」，md 一句话总结未写入，属细节省略。
