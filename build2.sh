#!/bin/bash
# notes2 归档站构建脚本（CF Workers Builds: Worker "englishread2" 专用）
# 2026-12-11 第二次滚动切割后新建：主站语料涨到 194 MB / 14.8k 篇，CF 8GB 构建机
# 在 parse 阶段被 SIGKILL。规则与 build1.sh 完全一致，仅换根：notes2/ → public2/。
# CF 面板配置：
#   Build command  : bash build2.sh
#   Deploy command : npx wrangler deploy -c wrangler.notes2.jsonc
#   Build watch paths: notes2/**   （仅 notes2 变动时构建，其余 push 跳过）
set -e
cd site
npm install --legacy-peer-deps

export NODE_OPTIONS="--max-old-space-size=6144"

# 前置门禁：frontmatter 的 YAML 解析失败会让 Quartz 抛 fatal error 直接终止构建。
cd ..
python3 scripts/check_frontmatter.py --dir notes2
cd site

# 构建机是临时环境：临时把 baseUrl 换成归档站域名（影响 sitemap/RSS/canonical），
# 构建结束立即还原，不污染仓库工作区。
cp quartz.config.yaml quartz.config.yaml.bak
trap 'mv quartz.config.yaml.bak quartz.config.yaml' EXIT
sed -i.bak2 's|englishread\.jcxs2014\.workers\.dev|en2.natoms.dpdns.org|' quartz.config.yaml
rm -f quartz.config.yaml.bak2

# 内容源 notes2/，输出到独立目录 public2/（-o 参数），与主站 public/、public1/ 完全隔离
npx quartz build -d ../notes2 -o public2

# 去掉 contentIndex.json 中的 content 字段（文章全文），避免 Cloudflare Workers 25MB 单文件限制
python3 -c "
import json
with open('public2/static/contentIndex.json') as f:
    data = json.load(f)
slim = {k: {kk: vv for kk, vv in v.items() if kk != 'content'} for k, v in data.items()}
with open('public2/static/contentIndex.json', 'w') as f:
    json.dump(slim, f, ensure_ascii=False)
print(f'contentIndex.json slimmed: {len(slim)} entries, removed content field')
"

# 门禁：Workers 资源文件数上限 20000（Free 计划）。
LIMIT=19000
count=$(find public2 -type f | wc -l | tr -d ' ')
if [ "$count" -gt "$LIMIT" ]; then
  echo "ERROR: public2 有 $count 个文件，超过安全阈值 $LIMIT（Workers 上限 20000）。" >&2
  echo "请从 notes2-MANIFEST.md 尾部移出若干本书回 notes/ 后重试。" >&2
  exit 1
fi
echo "OK: public2 共 $count 个文件（阈值 $LIMIT，Workers 上限 20000）"
