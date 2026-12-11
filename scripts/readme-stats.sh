#!/usr/bin/env bash
# 实测 README 中引用的数量，输出 KEY=VALUE。CI 用 check-readme-stats.sh 校验一致性。
# 口径：
#   skills —— 仓库自带技能资产（skills/**/*.yaml）
#   vault  —— 私库同步的个人技能库索引条数（docs/vault-skills-index.json 的 count）
#   tests  —— pytest 可收集的测试数（不执行，仅收集）
set -euo pipefail
cd "$(dirname "$0")/.."

SKILLS=$(find skills -name '*.yaml' -not -path '*/node_modules/*' | wc -l | tr -d ' ')
VAULT=$(python3 -c "import json;print(json.load(open('docs/vault-skills-index.json'))['count'])")
# 收集失败（如缺可选依赖）不应让门禁崩溃：tests 仅打印，降级为 n/a。
TESTS=$(python3 -m pytest --collect-only -q 2>/dev/null | tail -1 | grep -oE '[0-9]+' | head -1 || echo n/a)

echo "skills=$SKILLS"
echo "vault=$VAULT"
echo "tests=$TESTS"