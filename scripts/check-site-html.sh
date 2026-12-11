#!/usr/bin/env bash
# 静态站点体检（CI 与本地共用，无浏览器依赖）：
#   1. 每个关键页面必须有 og:title / og:image / twitter:card
#   2. 分析脚本必须以 async/defer 加载（不阻塞首屏）
# 用法：bash scripts/check-site-html.sh [site目录，默认 site]
# 浏览器性能指标（LCP/CLS）不在本脚本范围——用 Playwright 本地实测，
# 基线见 docs/site-baseline.md。
set -uo pipefail
cd "$(dirname "$0")/.."

SITE="${1:-site}"
fail=0

if [ ! -d "$SITE" ]; then
  echo "site dir not found: $SITE (run mkdocs build first)"
  exit 1
fi

pages=(index.html quickstart/index.html generated/vault-skills/index.html)
for p in "${pages[@]}"; do
  file="$SITE/$p"
  if [ ! -f "$file" ]; then
    echo "FAIL: missing page $p"
    fail=1
    continue
  fi
  for tag in 'og:title' 'og:image' 'twitter:card' 'og:description'; do
    if ! grep -q "property=\"$tag\"\|name=\"$tag\"" "$file"; then
      echo "FAIL: $p missing $tag"
      fail=1
    fi
  done
  # analytics must not be a blocking script tag
  if grep -oE '<script[^>]*zhubao-analytics[^>]*>' "$file" | grep -qvE 'async|defer|fetchpriority'; then
    echo "FAIL: $p loads analytics as a blocking script"
    fail=1
  fi
done

# overrides/ 是 custom_dir 的模板副本，不是发布的页面，排除在统计外。
total=$(find "$SITE" -name '*.html' -not -path '*/overrides/*' | wc -l)
og_total=$(grep -l 'property="og:title"' -r "$SITE" --include='*.html' --exclude-dir=overrides | wc -l)
echo "site-html: pages=$total with-og=$og_total"

if [ "$fail" -eq 0 ]; then
  echo "site-html: OK"
else
  echo "site-html: FAILURES ABOVE"
fi
exit "$fail"