---
name: arch-plan
description: Produce precise deltas to arch/** and MODULE.md ensuring cross-view consistency; asks for missing info when needed.
allowed-tools: Read, Grep, Glob
argument-hint: "[scope or file/dir]"
---
$ARGUMENTS を対象に、以下を出力してください。

1) 現状の抽象次元（どのviewpointの話か）を明示
2) 影響する箱（要素ID）と矢印（相互作用/契約ID）を列挙
3) 高層（arch/**）の変更差分案
4) 中層（MODULE.md）の変更差分案
5) 不足情報があれば質問（最小回数・選択式優先）

注意:
- 実装コードは書かない（設計差分に集中する）
- `arch/03-correspondence.json` を更新対象に含めること
