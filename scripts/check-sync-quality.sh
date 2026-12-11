#!/usr/bin/env bash
# 同步质量门禁（本地与 CI 共用）：
#   1. docs/skills-from-vault 全部 SKILL.md 包的批量结构校验
#   2. 环境体检（uskills doctor）
# 输出：stdout 摘要 + evals/reports/vault-quality.json；退出码 0 = 通过。
# 设计：只报告，不修复、不推送——修复动作由维护者决定。
set -uo pipefail
cd "$(dirname "$0")/.."

if [ -n "${PYTHONPATH:-}" ]; then export PYTHONPATH=".:$PYTHONPATH"; else export PYTHONPATH="."; fi

fail=0

echo "== vault package quality =="
if ! python3 scripts/vault_quality_report.py; then
  fail=1
fi

echo "== uskills doctor =="
if ! python3 cli/uskills_cli.py doctor 2>&1 | tail -5; then
  fail=1
fi

if [ "$fail" -eq 0 ]; then
  echo "sync-quality: OK"
else
  echo "sync-quality: FAILURES ABOVE"
fi
exit "$fail"