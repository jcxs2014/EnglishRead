#!/usr/bin/env python3
"""raw-gates 过程件动态白名单（只读）。

问题：2026-12-25 起 `.memory/raw-gates/` 的过程件（素读/机器判读 JSON、production/、
候选清单、逐次门禁日志等）**不进 git**，只留本地磁盘——见 docs/rules/审查表.md
「落盘纪律」节。但审查表「唯一例外」规定：被 docs/、.memory/daily/、COLLABORATION.md
按路径点名的过程件是证据，必须入库（引用即证据）。点名会随每轮审查新增，静态清单
必然腐化 ⇒ 本脚本每次**现扫引用**，把「已跟踪且被点名」的过程件重新划为保留。

只读：不写仓库任何文件。产物写到 --out 指定的目录（默认 /tmp/rg_audit/）：
  keep_process_named.tsv  被跟踪的结论层 + 被点名过程件（path / family / bytes / refs）
  refs_detail.tsv         每条引用的 (file, line, token, kind, 绑定的路径)
  summary.json            语料数、引用计数与输出字节数

--emit PATH：从磁盘全量（**要求完整工作树**）算 keep：结论层 classify + 被点名**且已跟踪** +
  README，生成 .gitignore 白名单块（通配 WILDCARD_RULES + 逐条 = keep − 通配）写到 PATH（仓外）。
  逐条先验为具体文件（目录/通配形态/不存在一律拒——目录 `!` 会让通配放行失效）。
  被点名但从未 git add 的本地过程件**不自动纳入**（refs_detail.tsv 里「在盘未跟踪」）。
--check：回归门禁（退出码 0/1；**范围仅 `.memory/raw-gates`**，全仓残留另查）。
  放行效果 == 应保留集；tracked == keep；raw-gates 无未跟踪未忽略；
  .gitignore 白名单行 == 生成结果；check-ignore rc∉{0,1} 报错。
  ⚠️ **要求完整工作树**（已跟踪文件必须都在磁盘：文档正文与 `.gitignore` 均从工作树读）
  —— 不能当对象库/未检出副本的检查器；未完整检出时直接报错，不冒充通过。

判据口径：
1. 结论层（不依赖扫描）：`classify()` 是判据源（--emit 由它决定白名单）；
   `.gitignore` 的通配放行须与 `WILDCARD_RULES` 一致（--check 校验）。
2. 过程层：素读/机器判读 JSON、production/、候选清单、逐次门禁与临时脚本等。
3. 动态白名单 = 过程层 ∩ { 本脚本语料中被引用且**已跟踪**的具体文件 }；
   .memory/raw-gates/README.md 独立硬编码保留，不靠引用扫描。
4. 被点名但尚未入库的路径记在 refs_detail.tsv（具体文件-在盘未跟踪 / 路径不存在），
   补白名单须显式 git add，不能把目录级引用或同名文件当作点名证据。
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ".memory/raw-gates"
README = f"{RAW}/README.md"

VERDICT_PAT = re.compile(r"指令|判定|复核报告|复核与修复|汇总|回执|handoff", re.I)
BASE_PAT = re.compile(r"baseline", re.I)
FINAL_PAT = re.compile(r"完工|final", re.I)

# 标准形态通配放行（与 .gitignore 白名单段逐字一致；改这里须同步改 .gitignore）
WILDCARD_RULES = [
    "!.memory/raw-gates/*/review/**/3-diff.md",
    "!.memory/raw-gates/*/review/**/4-verdict.md",
    "!.memory/raw-gates/*/review/**/t*-verdict.md",
    "!.memory/raw-gates/*/t*-verdict.md",
    "!.memory/raw-gates/*/review/**/t*-review*.md",
    "!.memory/raw-gates/**/*复核与修复*.md",
    "!.memory/raw-gates/README.md",
]


def _glob_to_re(pat: str) -> re.Pattern:
    """gitignore 语义：`*`/`?` 不跨 `/`，`**` 跨；`**/` 匹配零或多层目录。"""
    out, i = [], 0
    while i < len(pat):
        if pat.startswith("**/", i):
            out.append("(?:.*/)?"); i += 3
        elif pat.startswith("**", i):
            out.append(".*"); i += 2
        elif pat[i] == "*":
            out.append("[^/]*"); i += 1
        elif pat[i] == "?":
            out.append("[^/]"); i += 1
        else:
            out.append(re.escape(pat[i])); i += 1
    return re.compile("^" + "".join(out) + r"(?:/.*)?$")


_WILD_RE: list[re.Pattern] | None = None


def wildcard_allowed(path: str) -> bool:
    """标准形态是否由 WILDCARD_RULES 放行（通配放行，无需逐条白名单）。"""
    global _WILD_RE
    if _WILD_RE is None:
        _WILD_RE = [_glob_to_re(r[1:]) for r in WILDCARD_RULES]
    return any(rx.match(path) for rx in _WILD_RE)

# 引用扫描语料（只读；去重并打印覆盖文档数）
CORPUS_PATTERNS = [
    "COLLABORATION.md",
    "docs/COLLABORATION_ARCHIVE_*.md",
    ".memory/daily/*.md",
    "docs/新书启动模板.md",
    "docs/rules/*.md",
    ".memory/AGENTS.md",
    ".memory/handoff.md",
    ".memory/log/*.md",
    ".memory/*.md",
    "docs/**/*.md",
]
TOK = re.compile(r"raw-gates[/\\]+([^\s`'\")\]|,，。；;：:（）()]+)")


def git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} 失败：{r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout.decode("utf-8", "replace")


def load_tracked() -> list[str]:
    out = git("-c", "core.quotepath=false", "ls-files", "-z", RAW)
    return [x for x in out.split("\0") if x]


def load_sizes() -> dict[str, int]:
    """所有跟踪 blob 的字节数（只查 .memory/raw-gates）。"""
    out = git("-c", "core.quotepath=false", "ls-files", "-s", "-z", RAW)
    shas = sorted({ln.split("\t", 1)[0].split()[1] for ln in out.split("\0") if ln})
    size: dict[str, int] = {}
    for i in range(0, len(shas), 20000):
        chunk = "\n".join(shas[i:i + 20000]).encode()
        res = subprocess.run(["git", "-C", str(ROOT), "cat-file", "--batch-check=%(objectname) %(objectsize)"],
                             input=chunk, capture_output=True)
        for line in res.stdout.decode().splitlines():
            a, b = line.split()
            size[a] = int(b)
    return size


def classify(path: str) -> tuple[str, str]:
    """与 .gitignore 规则同口径。返回 (family, detail)。"""
    rel = path[len(RAW) + 1:]
    parts = rel.split("/")
    nm = parts[-1]
    in_review = "review" in parts[:-1]
    in_prod = "production" in parts[:-1]
    in_batches = "batches" in parts[:-1]
    if in_review and nm in ("1-suread.json", "2-machine.json"):
        return ("过程-素读/机器判读", nm)
    if in_review and nm in ("3-diff.md", "4-verdict.md"):
        return ("结论-md", nm)
    if in_review and re.match(r"^t\d+-(verdict|review|summar|report).*\.md$", nm, re.I):
        return ("结论-md", nm)
    # 根级 R3 台账（<slug>/t3-verdict.md，如 taking-sides）与 review 下同属结论层；
    # production/ batches/ 里的同名文件仍是过程件（非结论位置）。
    if re.match(r"^t\d+-verdict\.md$", nm, re.I) and not (in_prod or in_batches):
        return ("结论-md", nm)
    if in_review and nm.endswith(".md") and re.search(r"review|diff|verdict", nm, re.I):
        return ("结论-md", nm)
    if in_prod:
        return ("过程-production", nm)
    if VERDICT_PAT.search(nm) and nm.endswith(".md"):
        return ("结论-md", nm)
    if BASE_PAT.search(nm):
        return ("结论-基线", nm)
    if FINAL_PAT.search(nm) and ("gate" in nm.lower() or "门禁" in nm or "check" in nm.lower()):
        return ("结论-完工门禁", nm)
    if in_review:
        return ("过程-其他(review)", nm)
    return ("过程-其他(根级/散件)", nm)


def bind_paths(tok: str, tracked: set[str], disk: set[str], dirs: set[str]) -> tuple[str, str | None]:
    """把引用 token 绑到跟踪路径。返回 (kind, path|None)。"""
    tok = tok.rstrip("`'\".,，。；;：:)）").rstrip("/\\")
    if not tok:
        return ("空", None)
    parts = [p for p in tok.split("/") if p]
    first = parts[0]
    if first.startswith("<") or first.startswith("{") or "{" in first:
        return ("模板占位", None)
    if "*" in tok or "?" in tok:
        return ("通配", None)
    full = f"{RAW}/{tok}"
    if full in tracked:
        return ("具体文件-已跟踪", full)
    if full in disk:
        return ("具体文件-在盘未跟踪", full)
    pref = full + "/"
    if any(x.startswith(pref) for x in tracked):
        return ("目录级-已跟踪", full)
    if full in dirs:
        return ("目录级-仅未跟踪", full)
    if "/" not in tok:
        if first in ("README.md", "_tasks", "_refactor-review-20261020"):
            return ("目录级-已跟踪", full) if any(x.startswith(pref) for x in tracked) else ("路径不存在", None)
        return ("文件名(未带slug)", None)
    if len(parts) >= 2:
        base = parts[-1]
        if base.endswith((".md", ".txt", ".json", ".py", ".sh", ".out", ".err", ".stderr")):
            hits = [x for x in tracked if x.endswith("/" + base)]
            if hits:
                return ("具体文件-同名他处", full)
            return ("路径不存在", None)
    if first in ("review", "production", "batches") or regex_chapter_range(tok):
        return ("泛目录/范围", None)
    return ("路径不存在", None)


def regex_chapter_range(tok: str) -> bool:
    return bool(re.search(r"ch(?:NN|N|\d+[–-](?:ch)?\d+)$", tok))


def corpus_files() -> list[str]:
    seen: list[str] = []
    for pat in CORPUS_PATTERNS:
        for f in sorted(glob.glob(str(ROOT / pat), recursive=True)):
            rel = str(Path(f).relative_to(ROOT))
            if rel in seen or "raw-gates" in rel:
                continue
            if pat == "docs/**/*.md" and rel.startswith(("docs/rules/", "docs/COLLABORATION_ARCHIVE_")):
                continue
            seen.append(rel)
    return seen


def _scan_disk() -> tuple[set[str], set[str]]:
    """磁盘全量的 raw-gates 文件与目录集合（不读 git 索引）。"""
    disk: set[str] = set()
    dirs: set[str] = set()
    for root, dirs_, files_ in os.walk(ROOT / RAW):
        if Path(root, ".git").exists():
            dirs_.clear()
            continue
        for d in dirs_:
            dirs.add(str(Path(root, d).relative_to(ROOT)).replace("\\", "/"))
        for f in files_:
            disk.add(str(Path(root, f).relative_to(ROOT)).replace("\\", "/"))
    return disk, dirs


def _scan_ref_paths(disk: set[str], dirs: set[str], tset: set[str]) -> set[str]:
    """引用扫描 → 被点名且**已跟踪**的具体文件。

    ⚠️ 只认「具体文件-已跟踪」——被点名但从未 git add 的本地过程件**不自动纳入**
    （否则 --emit 会把新书所有本地过程件一次性放开）；这类在 refs_detail.tsv 里记作
    「具体文件-在盘未跟踪」，需人确认后显式 git add。
    """
    refs: set[str] = set()
    for rel in corpus_files():
        try:
            lines = (ROOT / rel).read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for ln in lines:
            if "raw-gates" not in ln:
                continue
            for m in TOK.finditer(ln):
                kind, path = bind_paths(m.group(1), tset, disk, dirs)
                if kind == "具体文件-已跟踪" and path:
                    refs.add(path)
    return refs


def disk_keep() -> tuple[set[str], set[str], set[str]]:
    """算应保留集（--emit 重建 / --check 门禁用；**要求完整工作树**）。

    保留 = 结论层（classify，磁盘全量）+ 被点名且已跟踪 + README.md。
    返回 (disk, tset, keep)。
    """
    tset = set(load_tracked())
    disk, dirs = _scan_disk()
    refs = _scan_ref_paths(disk, dirs, tset)
    keep = {f for f in disk if classify(f)[0].startswith("结论")} | (refs & disk) | {README}
    return disk, tset, keep


def _incomplete_tree_err(disk: set[str], tset: set[str]) -> str | None:
    """工作树完整性：已跟踪但不在磁盘 → 不能当回归门禁（文档/.gitignore 也读工作树）。"""
    missing = sorted(tset - disk)
    if missing:
        return (f"工作树不完整：{len(missing)} 个已跟踪 raw-gates 文件不在磁盘"
                f"（例：{missing[:3]}）—— --check/--emit 要求完整工作树，"
                f"请在已检出的仓库副本里跑")
    return None


def _residual(keep: set[str]) -> list[str]:
    return sorted(p for p in keep if not wildcard_allowed(p))


def _bad_rule_paths(paths: list[str], tset: set[str]) -> list[str]:
    """|! 规则路径校验：必须是磁盘上的具体文件；目录、通配形态、不存在一律拒。"""
    bad: list[str] = []
    for p in paths:
        if p.endswith("/") or "*" in p or "?" in p or "[" in p:
            bad.append(p)
            continue
        if not (ROOT / p).is_file():
            bad.append(p)
    return bad


def emit_block(path: str) -> int:
    """生成 .gitignore 白名单块（通配放行 + 逐条放行）到指定路径（仓外）；只读仓库。

    ⚠️ 要求**完整工作树**（已跟踪文件全部检出到磁盘）。
    """
    disk, tset, keep = disk_keep()
    inc = _incomplete_tree_err(disk, tset)
    if inc:
        print(f"❌ {inc}")
        return 1
    residual = _residual(keep)
    bad = _bad_rule_paths(residual, tset)
    if bad:
        print(f"❌ 有 {len(bad)} 个逐条路径不是具体文件（目录/通配/不存在，不能写 ! 行）：")
        for b in bad[:10]:
            print("   ", b)
        return 1
    lines = [
        "# 结论层与点名过程件：通配放行（标准形态，新书自动入库）",
        *WILDCARD_RULES,
        "",
        f"# 逐条放行 {len(residual)} 条（由 scripts/raw_gates_whitelist.py --emit 生成；"
        f"keep {len(keep)} − 通配 {len(keep) - len(residual)}）",
        *[f"!{p}" for p in residual],
        "",
    ]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"keep {len(keep)} → 通配覆盖 {len(keep) - len(residual)}，逐条 {len(residual)}；写入 {path}")
    return 0


def run_check() -> int:
    """回归门禁（范围：仅 `.memory/raw-gates`；**要求完整工作树**）。

    放行效果 == 应保留集；tracked == keep；raw-gates 无未跟踪未忽略；
    .gitignore 白名单行 == 生成结果；check-ignore 失败（rc∉{0,1}）也报错，
    不把工具失败当成「没漏」。
    """
    disk, tset, keep = disk_keep()
    inc = _incomplete_tree_err(disk, tset)
    if inc:
        print(f"❌ raw-gates 白名单回归门禁失败：{inc}")
        return 1

    errs: list[str] = []

    p = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "--no-index", "--stdin", "-z"],
                       input="\0".join(sorted(disk)).encode(), capture_output=True)
    if p.returncode not in (0, 1):
        errs.append(f"git check-ignore 失败（rc={p.returncode}）："
                    f"{p.stderr.decode('utf-8', 'replace').strip()[:200]}")
    ignored = {x for x in p.stdout.decode("utf-8", "replace").split("\0") if x}
    actual = disk - ignored
    if actual != keep:
        errs.append(f"放行效果 != 应保留集：多放 {len(actual - keep)} / 少放 {len(keep - actual)}")
        errs += [f"   unexpected-keep: {x}" for x in sorted(actual - keep)[:5]]
        errs += [f"   unexpected-ignore: {x}" for x in sorted(keep - actual)[:5]]
    if tset != keep:
        errs.append(f"git 索引 != 应保留集：多跟踪 {len(tset - keep)} / 未跟踪 {len(keep - tset)}")

    q = subprocess.run(["git", "-C", str(ROOT), "ls-files", "--others", "--exclude-standard", "-z", RAW],
                       capture_output=True)
    others = [x for x in q.stdout.decode("utf-8", "replace").split("\0") if x]
    if others:
        errs.append(f"raw-gates 范围有 {len(others)} 个未跟踪且未忽略的文件：{others[:5]}")

    gi_file = ROOT / ".gitignore"
    if not gi_file.is_file():
        errs.append("缺 .gitignore（无法校验白名单行）")
        gi = []
    else:
        gi = gi_file.read_text(encoding="utf-8").splitlines()
    allows = [l[1:] for l in gi if l.startswith("!") and RAW in l]
    dir_allows = {a for a in allows if a.endswith("/")}
    file_allows = sorted(a for a in allows if not a.endswith("/"))
    expect_allows = sorted(set(r[1:] for r in WILDCARD_RULES) | set(_residual(keep)))
    if file_allows != expect_allows:
        missing = set(expect_allows) - set(file_allows)
        extra = set(file_allows) - set(expect_allows)
        errs.append(f".gitignore 白名单行 != 生成结果：缺 {len(missing)} / 多 {len(extra)}（重跑 --emit）")
        errs += [f"   missing: {x}" for x in sorted(missing)[:5]]
        errs += [f"   extra: {x}" for x in sorted(extra)[:5]]
    if dir_allows - {".memory/raw-gates/*/review/", ".memory/raw-gates/*/review/**/"}:
        errs.append(f".gitignore 有未知目录级 ! 行：{sorted(dir_allows)[:5]}")
    # 每条逐条规则必须是具体文件（目录/通配形态/不存在 拒收）；通配规则只允许 WILDCARD_RULES 那几条
    wild_expected = {r[1:] for r in WILDCARD_RULES}
    bad = [p for p in file_allows if p not in wild_expected and p in _bad_rule_paths([p], tset)]
    if bad:
        errs.append(f"白名单规则含非具体文件（目录/通配/不存在）：{bad[:5]}")

    if errs:
        print("❌ raw-gates 白名单回归门禁失败：")
        for e in errs:
            print("  ", e)
        return 1
    print(f"✅ raw-gates 白名单回归门禁通过（范围 .memory/raw-gates）：disk {len(disk)} · keep {len(keep)} · "
          f"通配覆盖 {len(keep) - len(_residual(keep))} + 逐条 {len(_residual(keep))} · "
          f"tracked {len(tset)} · untracked-not-ignored 0")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="/tmp/rg_audit", help="输出目录（仓库外；默认 /tmp/rg_audit）")
    ap.add_argument("--json", action="store_true", help="打印 JSON 摘要")
    ap.add_argument("--emit", metavar="PATH", help="生成 .gitignore 白名单块到 PATH（仓库外）")
    ap.add_argument("--check", action="store_true", help="回归门禁：放行效果 == 磁盘应保留集")
    args = ap.parse_args()
    if args.emit:
        return emit_block(args.emit)
    if args.check:
        return run_check()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    tracked = load_tracked()
    tset = set(tracked)
    disk: set[str] = set()
    dirs: set[str] = set()
    for root, dirs_, files_ in os.walk(ROOT / RAW):
        if Path(root, ".git").exists():
            dirs_.clear()
            continue
        for d in dirs_:
            dirs.add(str(Path(root, d).relative_to(ROOT)).replace("\\", "/"))
        for f in files_:
            disk.add(str(Path(root, f).relative_to(ROOT)).replace("\\", "/"))
    sha_of = {}
    for ln in git("-c", "core.quotepath=false", "ls-files", "-s", "-z", RAW).split("\0"):
        if ln:
            meta, p = ln.split("\t", 1)
            sha_of[p] = meta.split()[1]
    sizes = load_sizes()

    docs = corpus_files()
    claims = []
    kind_cnt = collections.Counter()
    refs_by_path: dict[str, int] = collections.Counter()
    for rel in docs:
        try:
            lines = (ROOT / rel).read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for i, ln in enumerate(lines, 1):
            if "raw-gates" not in ln:
                continue
            for m in TOK.finditer(ln):
                kind, path = bind_paths(m.group(1), tset, disk, dirs)
                kind_cnt[kind] += 1
                claims.append((rel, i, m.group(1).rstrip("`'\".,，。；;：:)）").rstrip("/\\"), kind, path))
                if kind == "具体文件-已跟踪" and path:
                    refs_by_path[path] += 1

    # 统计沿用入库时的已跟踪快照；之后改动的只查磁盘是否真有对应文件
    keep_path = out / "keep_process_named.tsv"
    if keep_path.exists():
        baseline = {ln.split("\t", 1)[0] for ln in keep_path.read_text(encoding="utf-8").splitlines()[1:] if ln}
    else:
        baseline = tset
    keep = []
    for p in sorted(baseline):
        fam, _detail = classify(p)
        is_concl = fam.startswith("结论")
        named = p in refs_by_path
        hard = p == README
        if p == README or hard:
            keep.append((p, "保留-README.md", sizes.get(sha_of.get(p, ""), 0), refs_by_path.get(p, 0)))
        elif is_concl:
            keep.append((p, fam, sizes.get(sha_of.get(p, ""), 0), refs_by_path.get(p, 0)))
        elif named:
            keep.append((p, fam + "|被点名", sizes.get(sha_of.get(p, ""), 0), refs_by_path.get(p, 0)))

    keep_set = {k[0] for k in keep}
    drop = [p for p in sorted(baseline) if p not in keep_set]
    moved = out / "keep_process_named.prev.tsv"
    if keep_path.exists() and moved.exists() is False:
        keep_path.replace(moved)
    elif keep_path.exists():
        keep_path.unlink()

    with open(out / "keep_process_named.tsv", "w", encoding="utf-8") as fh:
        fh.write("path\tfamily\tbytes\trefs\n")
        for p, fam, b, n in keep:
            fh.write(f"{p}\t{fam}\t{b}\t{n}\n")
    with open(out / "refs_detail.tsv", "w", encoding="utf-8") as fh:
        fh.write("file\tline\ttoken\tkind\tpath\n")
        for rel, i, tok, kind, path in claims:
            fh.write(f"{rel}\t{i}\t{tok}\t{kind}\t{path or ''}\n")

    summary = {
        "corpus_files": len(docs),
        "claims": len(claims),
        "tracked": len(tracked),
        "keep": len(keep),
        "drop": len(drop),
        "keep_bytes": sum(k[2] for k in keep),
        "drop_bytes": sum(sizes[sha_of[p]] for p in drop),
        "kinds": dict(kind_cnt),
        "named_process": len([k for k in keep if "被点名" in k[1]]),
        "readme_kept": README in keep_set,
        "keep_missing_on_disk": sorted(keep_set - disk),
        "tracked_not_in_keep": sorted(tset - keep_set),
        "refs_tracked": refs_by_path,
        "ref_targets": sorted({p for _, _, _, k, p in claims if k == "具体文件-已跟踪" and p}),
        "docs_list": docs,
    }
    (out / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")

    print(f"扫描语料 {len(docs)} 个文档，共 {len(claims)} 处 raw-gates 引用")
    for k, v in kind_cnt.most_common():
        print(f"  {k:<24} {v:>5}")
    print(f"基线 {len(baseline)} → 当前应保留 {len(keep)}（结论层 {len([k for k in keep if k[1].startswith('结论')])} + 被点名过程 "
          f"{summary['named_process']} + README.md {int(summary['readme_kept'])}）")
    print(f"基线快照 {summary['keep_bytes']/1048576:.1f} MB；当前工作树已跟踪 raw-gates {len(tracked)} 个")
    if baseline != tset:
        print(f"基线未跟踪 {len(set(baseline) - tset)} 个；当前多跟踪 {len(tset - set(baseline))} 个（需补白名单或核对）")
    if summary["keep_missing_on_disk"]:
        print(f"⚠️ 基线有 {len(summary['keep_missing_on_disk'])} 个磁盘缺失")
    print(f"输出目录：{out}")
    if args.json:
        print(json.dumps({k: v for k, v in summary.items() if k != "docs_list"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
