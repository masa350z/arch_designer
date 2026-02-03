---
name: adr
description: Create a new ADR from template and link it to views/modules/contracts.
allowed-tools: Read, Glob, Grep, Edit, Write
disable-model-invocation: true
argument-hint: "[title]"
---
`arch/decisions/ADR-0000-template.md` を元に、$ARGUMENTS をタイトルとする ADR を作成してください。

要件:
- 代替案と却下理由を必ず含める
- 関連する View / Module / Contract をリンクする
- Status は最初 `proposed` にする
