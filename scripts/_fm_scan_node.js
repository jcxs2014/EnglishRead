#!/usr/bin/env node
// 单进程扫描全库 md 的 frontmatter —— 与 Quartz 同源的 yaml 解析器。
// 输出 NDJSON：每行 {file, ok, err?, type?, scalar?}，由 check_frontmatter.py 汇总。
const fs = require("fs");
const path = require("path");
// ⚠️ 根目录必须从脚本位置推导，不能写死本机绝对路径（2026-12-11 云构建失败实证：
//    CI 上仓库在 /opt/buildhome/repo，写死的 /Users/... ⇒ Cannot find module …/site/node_modules/yaml）。
const ROOT = path.resolve(__dirname, "..");
const SITE = path.join(ROOT, "site");
// yaml 装的是 site/ 的依赖（build.sh 先 `cd site && npm install`），而本脚本在 scripts/，
// 默认模块解析找不到它 ⇒ 显式按 SITE 解析，最后再兜底一次 Node 常规解析。
function loadYaml() {
  const candidates = [path.join(SITE, "node_modules", "yaml"),
                      path.join(ROOT, "node_modules", "yaml"),
                      "yaml"];
  for (const c of candidates) {
    try { return require(c); } catch (e) { /* 试下一个 */ }
  }
  throw new Error("找不到 yaml 解析器：先在 site/ 跑 npm install（试过 " + candidates.join(" / ") + "）");
}
const YAML = loadYaml();

const IGNORE_DIRS = new Set([
  "node_modules", "public", "public1", ".git", ".obsidian",
  "private", "templates", "__pycache__",
]);

const roots = process.argv.slice(2);
if (!roots.length) roots.push(path.join(ROOT, "notes"), path.join(ROOT, "notes1"), path.join(ROOT, "notes2"));

const out = [];
for (const base of roots) {
  if (!fs.existsSync(base)) continue;
  const stack = [base];
  while (stack.length) {
    const dir = stack.pop();
    let ents;
    try { ents = fs.readdirSync(dir, { withFileTypes: true }); } catch { continue; }
    for (const e of ents) {
      const p = path.join(dir, e.name);
      if (e.isDirectory()) {
        if (IGNORE_DIRS.has(e.name)) continue;
        stack.push(p);
        continue;
      }
      if (!e.name.endsWith(".md") || e.name.endsWith(".src.md")) continue;
      let lines;
      try { lines = fs.readFileSync(p, "utf8").split("\n"); } catch { continue; }
      if (lines[0]?.trim() !== "---") continue;
      let end = -1;
      for (let i = 1; i < Math.min(lines.length, 60); i++) {
        if (lines[i].trim() === "---") { end = i; break; }
      }
      if (end === -1) continue;
      const fm = lines.slice(1, end).join("\n");
      const rec = { file: path.relative(ROOT, p) };
      try {
        const r = YAML.parse(fm);
        rec.ok = true;
        rec.type = r === null ? "null" : Array.isArray(r) ? "array" : typeof r;
        if (typeof r === "string") rec.scalar = r;
      } catch (err) {
        rec.ok = false;
        rec.err = err.message.split("\n")[0];
      }
      out.push(rec);
    }
  }
}
process.stdout.write(out.map((r) => JSON.stringify(r)).join("\n") + "\n");
