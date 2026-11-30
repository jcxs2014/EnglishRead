# Quartz 配置红线（从 AGENTS.md 迁出，2026-09-27）

> 这些是**站点/CSS/frontmatter 配置**规则，与精读执行流程无关，每本书开工都用不到。
> 迁出是为把 AGENTS.md 压回 harness 指令注入预算（65,536 B）以内。
> **改 Quartz 配置时才读本文件**；`/quartz.config.yaml`、`site/custom.scss` 相关改动以本文件为准。

## Quartz 配置红线

### 排序规则
- 章节书籍（chXX / 01-XX 命名）+ 有编号的文档，frontmatter 必须加 `modified:"YYYY-MM-DD"`（首 commit 日期）
- 使 created-modified-date 插件读 frontmatter，所有章节同日期 → alphabetical 正序
- 双套独立排序：Explorer（侧边栏）按 displayName localeCompare；PageList（文件夹页）按 modified date desc → alphabetical fallback

### typography 规则
- **css2 的 `family=` 参数永远单一字体名**，组合栈放 `custom.scss` 的 `:root` 变量
- 如 `quartz.config.yaml` typography.body 写成 CSS 栈 `"Lora, Noto Serif SC"` 会导致 Google Fonts 400

### 前端定制哲学
- 不模拟原生行为，变量层组合字体，砍无引用装饰系统
- 给 Quartz 加行为前先读插件 dist 确认原生是否覆盖
- 每个 CSS 自定义规则都针对真实 class 名，发明的新类名不会生效

### YAML 炸弹模式
- frontmatter title 含 `: `（冒号空格）或斜杠 `/` 时需加引号，否则 Quartz 解析失败
- 预防规则：所有 frontmatter 值含 `: ` / `,` / `?` / `"` / `'` 都应加引号
- ⚠️ **加引号必须用直双引号 `"…"`——中文引号 `「」` `『』` `“”` 不是 YAML 引号**：
  YAML 不认它们，`: ` 照样泄漏成嵌套映射 ⇒ `bad indentation of a mapping entry (2:18)`（2026-11-28 CF 构建失败实证）
- ⚠️ **键值之间的冒号必须是半角 `:`——全角 `：` 会让整条 frontmatter 被解析成一个字符串标量**：
  Quartz 随后去设 `.title` 属性 ⇒ `Cannot create property 'title' on string '状态：未读'`（同次构建的第二个失败点）
- ⚠️ **日期字段的值同样要直双引号**：`modified: 「2026-10-24」` 能通过 YAML 解析，但 created-modified-date 插件认不出 → 构建时刷 `Warning: found invalid date`（不致命，但排序规则失效）。规范写法 `modified: "2026-10-24"`（全库 11363 处都是这个形态）
- **前置门禁**：`bash build.sh` / `bash build1.sh` 在 `npx quartz build` 之前会跑
  `python3 scripts/check_frontmatter.py --dir notes|notes1`（约 9 秒扫全库），
  阻断型退出码 1 ⇒ 构建前就报出**可定位的文件路径**，而不是 Quartz 的笼统 fatal error。
  三类判据：YAML 解析抛错 / frontmatter 解析成标量 / 日期字段用中文引号。详见 `docs/rules/工具登记.md`
