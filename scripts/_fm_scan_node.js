#!/usr/bin/env node
// 单进程扫描全库 md 的 frontmatter —— 与 Quartz 同源的 yaml 解析器。
// 输出 NDJSON：每行 {file, ok, err?, type?, scalar?}，由 check_frontmatter.py 汇总。
const fs = require("fs");
const path = require("path");
const ROOT = "/Users/jcxs2014/Documents/Works/EnglishRead";
const SITE = path.join(ROOT, "site");
const YAML = require(path.join(SITE, "node_modules/yaml"));

const IGNORE_DIRS = new Set([
  "node_modules", "public", "public1", ".git", ".obsidian",
  "private", "templates", "__pycache__",
]);

const roots = process.argv.slice(2);
if (!roots.length) roots.push(path.join(ROOT, "notes"), path.join(ROOT, "notes1"));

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
