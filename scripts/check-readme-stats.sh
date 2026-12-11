#!/usr/bin/env bash
# 校验 README 中引用的数量与实测一致。不一致则退出码 1 并打印差异。
# README 中的标记：<!-- uskill-stats:skills --> 与 <!-- uskill-stats:vault -->。
set -euo pipefail
cd "$(dirname "$0")/.."

STATS=$(bash scripts/readme-stats.sh)
fail=0

check() {
  local key="$1" pattern="$2"
  local actual expected_line
  actual=$(echo "$STATS" | grep "^$key=" | cut -d= -f2)
  expected_line=$(grep -oE "$pattern" README.md | head -1)
  if [ -z "$expected_line" ]; then
    echo "FAIL: README 缺少 $key 的统计标记（模式: $pattern）"
    fail=1
  elif ! echo "$expected_line" | grep -q "$actual"; then
    echo "FAIL: README $key 声明与实际不符 —— 实际 $actual，README 行为: $expected_line"
    fail=1
  else
    echo "OK: $key=$actual"
  fi
}

check skills '仓库自带 \*\*[0-9]+\*\* 项技能资产'
check vault '当前 \*\*[0-9]+\*\* 项'

# tests 数量只在 docs/index.md 出现且带日期口径，不做硬校验，仅打印。
echo "tests=$(echo "$STATS" | grep '^tests=' | cut -d= -f2) (仅打印，docs 中为带日期的历史实测口径)"

exit $fail