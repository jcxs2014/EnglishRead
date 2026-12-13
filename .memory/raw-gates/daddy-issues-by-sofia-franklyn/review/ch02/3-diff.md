# ch02 R3 对账

素读 8 条复验全命中（anchor[start:end]==anchor）。逐条对 md：

- S1 妈妈与两姐妹抢镜子（text/ch02_chapter_one.txt:11 "fight over the bathroom mirror"）→ 块1。一致。
- S2 Mia 教穿衣系衬衫（:17 "tying up my shirt so it shows my belly"）→ 论证结构证据表行2。一致（选择性精读未单独立块，概览/证据表均写明；扣分见下）。
- S3 打字纸贴墙画画（:20 "tapes sheets of printer paper on the walls"）→ 同行。一致（块外）。
- S4 Sofia 问妈妈能否找到父亲（:23 "ask my mom if we can find him"）→ 块2。一致。
- S5 妈妈移民/20岁旧金山怀孕/搬回外婆家（:39 "emigrated from Argentina... twenty and living in San Francisco... pregnant with me"）→ 块3。一致。
- S6 每周几晚母女睡庇护所（:42 "a couple nights a week my mom and I sleep there"）→ 块4 前置与证据表。一致。
- S7 二年级转 St. Vincent de Paul（:64 "Being transferred to St. Vincent de Paul Parish School in second grade"）→ 块5。一致。
- S8 Tom 手持泵充 floaty 并自报（:73 "handheld pump and introduces himself as Tom"）→ 块6。一致。

- 漏：无阻断。Choices 课/避孕套/家暴小组在 text :44-46 有交代，原 md 论证结构曾写为「母亲的世界不只有家」式概括；现改为「几晚母女俩就住在那儿」+可质疑处3 明写块外保留、年份档案未核——选择性精读取舍已账面化，不算漏。
- 编：原 md 块4 中文理解曾写「男人若想进来『就由他去』」—text :57 全段无此语（已 grep 复查 "He rings the doorbell over and over and over... Men's scary" 无 izin 类表述），系虚构母亲许可。已删，改为「（原文只写妈妈守在前门，未写她对男人的其他许可）」并落可质疑处。无他编。
- 错：无一处主语/数字/时序矛盾。块5「被绑架」比喻、块6 Tom 三步动作（弯身平视→吹气→报名）、块3 childlike/still a child 同源重复，动词主语回原文核过均一致。

R4：6 块逐块人判——块1 三位母性人物、块2 假名与「How can I miss…」反问、块3 移民怀孕链、块4 收容所夜（已补跳过三句「跑到小床怕开门/反复按门铃/睁开眼」的中文对应）、块5 转学贸易账、块6 Tom 平视入场，均「是」在讲这句引语。块4 曾把省略号跳过句直接并入中文、易误读为原文连续句，已在句子结构写明「省略号跳过三句，同一段内句界保留」。

结论：阻断 1（编「就由他去」）已修；修改后 bash scripts/chapter.sh EXIT=0。
