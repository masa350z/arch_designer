---
name: arch-audit
description: Run architecture consistency audit and report actionable drift items (high/mid/low).
allowed-tools: Bash(python:*), Read, Grep, Glob
disable-model-invocation: true
argument-hint: "[optional: path]"
---
以下を実行して、レポートを返してください。

1) 監査スクリプトを実行:
- `python .claude/skills/arch-audit/scripts/arch_audit.py $ARGUMENTS`

2) 結果を要約:
- Critical（止めるべき）
- Warning（早めに直す）
- Info（参考）

3) 直し方（最短手）を提示
