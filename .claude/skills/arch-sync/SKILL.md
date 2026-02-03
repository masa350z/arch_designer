---
name: arch-sync
description: Synchronize high/mid docs with implementation changes and update correspondence; ensures high>mid>low consistency.
allowed-tools: Read, Grep, Glob, Edit, Write
argument-hint: "[changed-area]"
disable-model-invocation: true
---
$ARGUMENTS を対象に、次を行ってください。

1) 変更された箱/矢印/契約を特定（viewpointを明示）
2) `arch/02-views/*` の必要箇所を更新
3) 関連 `MODULE.md` の Interfaces/Data/Invariants を更新
4) `arch/03-correspondence.json` を更新
5) 重要決定があれば `/adr` を提案（または作成）
