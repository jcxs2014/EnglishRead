#!/usr/bin/env python3
"""Quartz frontmatter 预检 —— 在推送前拦住会让 Workers 构建失败的 md。

三类失败（都曾实测炸过构建）：
  ① YAML 解析抛错：值里含 ': ' 但没加引号（YAML 把它当嵌套映射）
  ② frontmatter 解析成标量/数组而非映射：Quartz 会去设 .title 而抛
     "Cannot create property 'title' on string"
  ③ 日期字段值带中文引号（「」『』“”）或弯引号：yaml 插件认不出 → invalid date 警告

YAML 真解析由 scripts/_fm_scan_node.js 用 **Quartz 同源的 yaml 库**在单进程里完成
（逐文件起 node 进程会慢到跑不动，故批量）。

用法：
  python3 scripts/check_frontmatter.py                 # 扫 notes/ + notes1/ + notes2/ 全库
  python3 scripts/check_frontmatter.py --dir notes     # 只扫一个根
  python3 scripts/check_frontmatter.py --book "<slug>" # 只扫一本书

退出码：0 = 无阻断；1 = 有阻断型（会让构建失败）；2 = 脚本自身出错。
判据见 docs/实测档案/I_Quartz配置红线.md。
"""
import argparse
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCANNER = os.path.join(ROOT, 'scripts', '_fm_scan_node.js')
IGNORE_DIRS = {'node_modules', 'public', 'public1', '.git', '.obsidian',
               'private', 'templates', '__pycache__'}

FM_RE = re.compile(r'^---\s*$')
KEY_RE = re.compile(r'^(modified|created|date):\s*(.+?)\s*$')
# 只查 created-modified-date 插件实际读取的三个字段。
# `published` / `lastmod` 由抓取工具写入（RFC 格式 `Fri, 18 Sep 2026 …`），Quartz 能解析，
# 不属本检查范围——故不列入。
DATE_KEYS = ('modified', 'created', 'date')
CURLY = {'「': '」', '『': '』', '“': '”'}


def scan_yaml(roots):
    """跑单进程 node 扫描器，返回 {相对路径: 解析结果}。"""
    args = ['node', SCANNER] + [os.path.join(ROOT, r) for r in roots]
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f'node 扫描器失败（rc={p.returncode}）：{p.stderr.strip()[:400]}')
    res = {}
    for line in p.stdout.split('\n'):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except Exception:
            continue
        res[rec['file']] = rec
    return res


def iter_md(roots):
    for base in roots:
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
            for fn in filenames:
                if fn.endswith('.md') and not fn.endswith('.src.md'):
                    yield os.path.join(dirpath, fn)


def check_dates(path):
    """日期字段的引号形态检查（纯文本）。"""
    warn = []
    try:
        lines = open(path, encoding='utf-8').read().split('\n')
    except Exception as e:
        return [f'读取失败：{e}']
    if not lines or not FM_RE.match(lines[0]):
        return warn
    end = -1
    for i in range(1, min(len(lines), 60)):
        if FM_RE.match(lines[i]):
            end = i
            break
    if end == -1:
        return warn
    for i, l in enumerate(lines[1:end], 2):
        m = KEY_RE.match(l)
        if not m:
            continue
        key, val = m.group(1), m.group(2)
        if key not in DATE_KEYS:
            continue
        if val.startswith('"') and val.endswith('"') and len(val) > 1:
            continue
        if val and val[0] in CURLY and len(val) > 1 and val[-1] == CURLY[val[0]]:
            warn.append(f'第 {i} 行 `{key}` 用中文引号 `{val}` —— yaml 插件认不出（应写成 "YYYY-MM-DD"）')
        elif re.fullmatch(r'\d{4}-\d{2}-\d{2}([T ].*)?', val):
            pass                                   # 裸日期：yaml 解析为 Date，插件可处理
        else:
            warn.append(f'第 {i} 行 `{key}` 的值 {val} 不是规范日期写法（建议 "YYYY-MM-DD"）')
    return warn


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', help='只扫某个根目录名（notes / notes1）')
    ap.add_argument('--book', help='只扫含此 slug 的书目录')
    ap.add_argument('--quiet', action='store_true', help='只报统计')
    args = ap.parse_args()

    if args.dir:
        roots = [args.dir]
    else:
        roots = [d for d in ('notes', 'notes1', 'notes2')
                 if os.path.isdir(os.path.join(ROOT, d))]

    try:
        yres = scan_yaml(roots)
    except Exception as e:
        print(f'扫描失败：{e}', file=sys.stderr)
        return 2

    nblock = nwarn = 0
    block_files, warn_files = [], []
    for rel, rec in sorted(yres.items()):
        if args.book and args.book not in rel:
            continue
        b = []
        if not rec.get('ok'):
            b.append(f'YAML 解析失败：{rec.get("err")}'
                     f'（值里的 ": " 未加引号会被当成嵌套映射）')
        elif rec.get('type') in ('string', 'number', 'boolean'):
            b.append(f'frontmatter 解析成 {rec["type"]}'
                     f'（{rec.get("scalar")!r}）而非映射 —— Quartz 会抛 '
                     f'"Cannot create property \'title\'"（多半是键用了全角冒号「：」）')
        w = check_dates(os.path.join(ROOT, rel))
        if b:
            nblock += len(b)
            block_files.append((rel, b))
        if w:
            nwarn += len(w)
            warn_files.append((rel, w))

    if not args.quiet:
        for rel, items in block_files:
            print(f'❌ {rel}')
            for x in items:
                print(f'    {x}')
        for rel, items in warn_files:
            print(f'⚠️  {rel}')
            for x in items:
                print(f'    {x}')

    total = len([r for r in yres if not args.book or args.book in r])
    print(f'\n检查 {total} 个 md：阻断 {nblock} 处（{len(block_files)} 文件）'
          f' ｜ 提示 {nwarn} 处（{len(warn_files)} 文件）')
    if nblock:
        print('⇒ 阻断型会让 Cloudflare 构建失败，须先修')
        return 1
    if nwarn:
        print('⇒ 无阻断；提示项不影响构建成功，但会导致日期插件失效')
    else:
        print('⇒ 全部通过')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        print(f'脚本自身出错：{e}', file=sys.stderr)
        sys.exit(2)
