# T2 断言全扫 · taking-sides-by-rebecca-jenshak

触发依据：T1 查出 4 条阻断（≥3）⇒ 自动进 T2（`创建卡.md` §6.1）。

扫描范围：`review/t1-candidates.txt` 共 433 行（①11 / ②110 / ③146 / ⑥14 / ⑤26 / ④112）；①②③⑥ 全量逐行读，⑤ 26 行全读，④ 抽 60 行（亲属/身份类重复句式）。修复后终态 `gate.sh` EXIT=0。

## T2 新查出并已修

1. `00_概述.md` 第一段
   改前：Victor 撞倒 Conrad 后丢下一句……
   改后：Victor 一记高杆打中 Conrad 的眉骨后丢下一句……
   依据：`text/ch01_prologue.txt:15-18`（high-sticking me in the face；左眉蝴蝶贴布）。

2. `00_概述.md` 第三段
   改前：D-Low 只问一句「她是不是 Victor Aven 的妹妹」。
   改后：他最后只说出一句「她是 Victor Aven 的妹妹」。
   依据：`text/ch13_chapter_12.txt` 末段（Conrad 自述，非 D-Low 发问）；`text/ch11_chapter_10.txt:1`（Conrad 视角确认）。

3. `00_概述.md` 第三段
   改前：Whitney 在扑克夜被女生们围问，又在「六周」这个数字前承认……
   改后：Conrad 在扑克夜被队友提醒「已经六周」，Whitney 则被女生们围问……
   依据：`text/ch20_chapter_19.txt`（D-Low 对 Conrad 说 Six weeks, at least）；女生审问在 ch31。

4. `00_概述.md` 主题二
   改前：划界——「我爱你，但我在生你的气」「你不能每次挑衅就把我男朋友拉到你的水平」。
   改后：她可以一边说爱他，一边说自己在生他的气；也可以要求 Conrad 不要每次被挑衅就降到哥哥的水平。
   依据：`text/ch33_chapter_32.txt`（And I love you. But I’m mad at you too.）；`text/ch31_chapter_30.txt`（stoop to his level）；原写法用引号冒充逐字引语。

5. `ch34 chapter 33.md` 叙事手法
   改前：结尾停在第三个人的脚步声上。
   改后：结尾停在 Whitney 出声的那一刻。
   依据：`text/ch34_chapter_33.txt` 末段（“Conrad?” I whirl around to find Whitney standing next to her car）；无脚步声。

6. `ch14 chapter 13.md` 一句话概括
   改前：客场途中 D-Low 点破两人从没真正约会过。
   改后：公寓里 D-Low 点破两人除了那场灾难约会，其实从没真正约会过。
   依据：`text/ch14_chapter_13.txt:150`（Have you gone on an actual date? Aside from the disaster one）；场景是赛后公寓（:19）。

7. `ch18 chapter 17.md` 一句话概括
   改前：Moonshot JV 以 0:6 惨败。
   改后：Moonshot JV 以 0–6 惨败。
   依据：`text/ch18_chapter_17.txt:49`（the JV game comes to an end 6–0）；keeper 在前。

8. `00_概述.md` 人物速查重复短语
   改前：母亲留给她和哥哥、哥哥让给她的老房子。
   改后：母亲留给她和哥哥、由哥哥让给她的老房子。
   依据：总览轻量体检「重复短语」提示；语义同 `text/ch12_chapter_11.txt`。

## 复核

- 修后逐章：ch01 / ch05 / ch14 / ch18 / ch34 `chapter.sh` 全 rc=0。
- 终态：`gate.sh` EXIT=0；总览三篇 0 阻断 0 提示；章号 39/39 偏移 +0。
- 未做 T3 深审（按规则不自行启动）。
