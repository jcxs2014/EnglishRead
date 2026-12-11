#!/usr/bin/env python3
"""整书切割：把「已完成」的书整本从主根搬到归档分站根（默认 notes → notes2）。

规则沿用 notes1-MANIFEST.md（2026-10-14 第一次切割）+ 2026-12-11 notes2 决策：
  · 整书为单位，绝不拆书
  · 只切「已完成」：非短篇合集必须有 00_*.md（概述类标记）
  · 跳过：整书无 md（未开始）· 工作区有未提交改动 · 最近 N 天有提交（在制）
  · 分层随机：按体裁在候选池内按可切字节占比分配配额，seed 固定可复现
  · 预算：篇数与字节两个目标都要满足才停

用法：
  python3 scripts/cut_archive.py --dry-run            # 只出计划，不动文件
  python3 scripts/cut_archive.py --apply              # 执行 git mv + 写清单 + 重生成书单
  python3 scripts/cut_archive.py --dry-run --target-files 3800 --target-mb 64 --seed 20261211
"""
from __future__ import annotations

import argparse
import os
import random
import re
import subprocess
import sys
from pathlib import Path

GENRES = {
    "novels": "长篇小说",
    "mystery-thriller": "推理 / 悬疑",
    "non-fiction": "非虚构",
    "short-story-anthologies": "短篇合集",
}


def sh(cmd: str) -> str:
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout


def git_mv(src: Path, dst: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["git", "mv", str(src), str(dst)], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"git mv 失败: {src} -> {dst}\n{r.stderr}")


def book_stats(d: Path) -> tuple[int, int]:
    n = b = 0
    for root, _dirs, files in os.walk(d):
        for f in files:
            if f.endswith(".md"):
                n += 1
                b += os.path.getsize(os.path.join(root, f))
    return n, b


def scan(src_root: Path) -> list[dict]:
    books = []
    for genre in GENRES:
        for d in sorted((src_root / "books" / genre).glob("*/")):
            if not d.is_dir():
                continue
            n, b = book_stats(d)
            books.append({"genre": genre, "slug": d.name, "dir": d, "files": n, "bytes": b,
                          "has_overview": bool(list(d.glob("00_*.md")))})
    return books


def dirty_set(src_root: Path) -> set[str]:
    out = sh(f"git status --porcelain -- {src_root}")
    paths = set()
    for line in out.splitlines():
        if len(line) < 4:
            continue
        paths.add(line[3:].strip().strip('"').split(" -> ")[-1])
    return paths


def recent_dirs(src_root: Path, days: int) -> set[str]:
    out = sh(f'git log --since="{days} days ago" --name-only --pretty=format: -- {src_root}/books')
    dirs = set()
    for line in out.splitlines():
        parts = line.split("/")
        if len(parts) >= 4:
            dirs.add("/".join(parts[:4]))
    return dirs


def pick(books, target_files, target_mb, seed):
    total_b = sum(x["bytes"] for x in books)
    target_b = target_mb * 1024 * 1024
    chosen = []
    for genre in GENRES:
        pool = [x for x in books if x["genre"] == genre]
        if not pool:
            continue
        quota = target_b * sum(x["bytes"] for x in pool) / total_b if total_b else 0
        rng = random.Random(f"{seed}-{genre}")
        rng.shuffle(pool)
        acc = 0
        for x in pool:
            if acc >= quota:
                break
            chosen.append(x)
            acc += x["bytes"]
    chosen_ids = {id(x) for x in chosen}
    rest = [x for x in books if id(x) not in chosen_ids]
    random.Random(seed).shuffle(rest)
    for x in rest:
        if sum(c["bytes"] for c in chosen) >= target_b and sum(c["files"] for c in chosen) >= target_files:
            break
        chosen.append(x)
    return chosen


def parse_index(path: Path):
    """解析现有书单，返回 [(section_title, [(title, link, author)])] 与头部行。"""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    sections, cur = [], None
    head = []
    for line in lines:
        m = re.match(r"^## (.+)$", line)
        if m:
            cur = (m.group(1), [])
            sections.append(cur)
            continue
        m = re.match(r"^\| \[(.+?)\]\((.+?)\) \| (.+?) \|$", line)
        if m and cur is not None:
            cur[1].append((m.group(1), m.group(2), m.group(3)))
        elif cur is None:
            head.append(line)
    return head, sections


def write_index(path: Path, header: list[str], sections, note_lines: list[str]):
    out = []
    for line in header:
        if line.startswith("主站精读库书籍清单") or line.startswith("每本书的精读内容"):
            continue  # 旧介绍行由 note_lines 重建，避免重复
        out.append(line)
    while out and out[-1] == "":
        out.pop()
    if note_lines:
        out.append("")
    out.extend(note_lines)
    for title, rows in sections:
        if not rows:
            continue
        out.append("")
        out.append(f"## {title}")
        out.append(f"共 {len(rows)} 本")
        out.append("| 书名 | 作者 |")
        out.append("|------|------|")
        for t, link, a in rows:
            out.append(f"| [{t}]({link}) | {a} |")
    path.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="notes")
    ap.add_argument("--dest", default="notes2")
    ap.add_argument("--target-files", type=int, default=3800)
    ap.add_argument("--target-mb", type=float, default=64.0)
    ap.add_argument("--seed", default="20261211")
    ap.add_argument("--min-age-days", type=int, default=7)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    if not (args.dry_run or args.apply):
        ap.error("必须指定 --dry-run 或 --apply")

    src_root, dst_root = Path(args.src), Path(args.dest)
    books = scan(src_root)
    dirty = dirty_set(src_root)
    recent = recent_dirs(src_root, args.min_age_days)

    eligible, skipped = [], {"无 md": 0, "无 00_ 概述": 0, "工作区脏": 0, "近期在制": 0}
    for b in books:
        if b["files"] == 0:
            skipped["无 md"] += 1
            continue
        if not b["has_overview"] and b["genre"] != "short-story-anthologies":
            skipped["无 00_ 概述"] += 1
            continue
        if any(p.startswith(str(b["dir"])) for p in dirty):
            skipped["工作区脏"] += 1
            continue
        if str(b["dir"]).rstrip("/") in recent:
            skipped["近期在制"] += 1
            continue
        eligible.append(b)

    chosen = pick(eligible, args.target_files, args.target_mb, args.seed)
    chosen.sort(key=lambda x: (list(GENRES).index(x["genre"]), x["slug"]))

    mv_files = sum(x["files"] for x in chosen)
    mv_bytes = sum(x["bytes"] for x in chosen)
    rem_files = sum(x["files"] for x in books) - mv_files
    rem_bytes = sum(x["bytes"] for x in books) - mv_bytes

    print(f"候选池 {len(eligible)} 本 / {sum(x['files'] for x in eligible)} 篇 / "
          f"{sum(x['bytes'] for x in eligible)/1048576:.1f} MB；跳过 {skipped}")
    print(f"计划切出 {len(chosen)} 本 / {mv_files} 篇 / {mv_bytes/1048576:.1f} MB")
    print(f"切割后主站 {rem_files} 篇 / {rem_bytes/1048576:.1f} MB；分站 {mv_files} 篇 / {mv_bytes/1048576:.1f} MB\n")
    for g in GENRES:
        rows = [x for x in chosen if x["genre"] == g]
        if rows:
            print(f"  {GENRES[g]:10} {len(rows):4d} 本 / {sum(r['files'] for r in rows):5d} 篇 / "
                  f"{sum(r['bytes'] for r in rows)/1048576:6.1f} MB")
    if args.dry_run:
        return 0

    # ---- apply ----
    for x in chosen:
        git_mv(x["dir"], dst_root / "books" / x["genre"] / x["slug"])

    # 清单
    mp = Path(f"{args.dest}-MANIFEST.md")
    lines = [f"# {args.dest}-MANIFEST — 滚动切割记录", "",
             f"- 切割日期: {__import__('datetime').date.today()}",
             f"- 源: `{args.src}/books/` → 目标: `{args.dest}/books/`",
             f"- 规则: 分层随机（按体裁可切字节占比分配配额，seed={args.seed}），整书为单位",
             f"- 跳过: 整书无 md · 无 00_ 概述（非短篇）· 工作区有变动 · 最近 {args.min_age_days} 天有提交",
             f"- 本次切出: {len(chosen)} 本 / {mv_files} 篇 / {mv_bytes/1048576:.1f} MB", "",
             "## SELECTED", ""]
    for g in GENRES:
        rows = [x for x in chosen if x["genre"] == g]
        if not rows:
            continue
        lines.append(f"### {GENRES[g]}（{len(rows)} 本 / {sum(r['files'] for r in rows)} 篇）")
        lines.append("")
        for r in rows:
            lines.append(f"- {r['slug']} ({r['files']} md)")
        lines.append("")
    block = "\n".join(lines)
    if mp.exists():
        prev = mp.read_text(encoding="utf-8").rstrip()
        block = (prev + "\n\n## 追加批次（" + __import__('datetime').date.today().isoformat() + "）\n"
                 + block.split("\n", 1)[1])
    mp.write_text(block + "\n", encoding="utf-8")

    # 书单：主站剔除、分站新建
    main_idx = src_root / "books" / "index.md"
    header, sections = parse_index(main_idx)
    moved_slugs = {x["slug"] for x in chosen}
    kept_sections, moved_sections = [], []
    for title, rows in sections:
        kept, moved = [], []
        for row in rows:
            slug = row[1].rstrip("/").split("/")[-1]
            (moved if slug in moved_slugs else kept).append(row)
        kept_sections.append((title, kept))
        moved_sections.append((title, moved))
    n_notes1 = 302
    note = [f"主站精读库书籍清单，共 **{sum(len(r) for _, r in kept_sections)}** 本，按体裁分类。"
            f"整书精读另有 {n_notes1} 本存于 notes1 分站、{sum(len(r) for _, r in moved_sections)} 本存于 notes2 分站，不在此列。",
            "每本书的精读内容在对应目录下，以 `ch*.md` 逐章呈现。"]
    write_index(main_idx, header, kept_sections, note)

    dst_idx = dst_root / "books" / "index.md"
    dst_idx.parent.mkdir(parents=True, exist_ok=True)
    prev_by_title = {}
    if dst_idx.exists():
        _, prev = parse_index(dst_idx)
        prev_by_title = {t: rows for t, rows in prev}
    all_sections = [(t, prev_by_title.get(t, []) + rows) for t, rows in moved_sections]
    total_dst = sum(len(r) for _, r in all_sections)
    dst_header = ["---", f"title: 书单（{args.dest}）", "---", "", "# 书单", "",
                  f"{args.dest} 分站书籍清单，共 **{total_dst}** 本，按体裁分类。",
                  "主站书单见 englishread.jcxs2014.workers.dev。",
                  "每个条目链接到本站对应书籍目录，精读内容以 `ch*.md` 逐章呈现。"]
    write_index(dst_idx, dst_header, all_sections, [])

    # 分站首页
    counts = {t: len(rows) for t, rows in all_sections}
    nav = [f"- [{t}](books/{g}/)（{counts.get(t, 0)} 本）" for g, t in GENRES.items() if counts.get(t)]
    home = ["---", "title: EnglishRead 书籍分站 2", "---", "", f"# EnglishRead 书籍分站（{args.dest}）", "",
            "主站（englishread.jcxs2014.workers.dev）的**整书精读归档分站**。主站保留期刊类与最新在制书目；"
            f"本站收录滚动切割迁出的 **{total_dst} 本**整书精读。", "",
            "## 分类导航", ""] + nav + ["", "完整书单见 [书单](books/index)。", "", "## 说明", "",
            "- 精读内容以 `ch*.md` 逐章呈现，每本书目录下含 `00_概述` 等概述类文件",
            "- 本站与主站同源仓库、同构 Quartz 构建，由 Cloudflare Workers 独立部署（englishread2）",
            "- 主站与分站的搜索索引、书单各自独立维护"]
    (dst_root / "index.md").write_text("\n".join(home) + "\n", encoding="utf-8")

    print(f"\n已写 {mp}、{dst_idx}、{dst_root/'index.md'}；主站书单已剔除 {len(moved_slugs)} 本")
    return 0


if __name__ == "__main__":
    sys.exit(main())
