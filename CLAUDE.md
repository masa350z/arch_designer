# Project Operating System (Architecture-First)

このリポジトリは「抽象アーキテクチャ（高層） → 中層ドキュメント → 実装（下層）」の整合を最優先する。

## Source of Truth（優先順位）
1. 高層: `arch/**`（抽象アーキテクチャ、ビュー、対応表、整合ルール）
2. 中層: 各ディレクトリの `MODULE.md`（責務/契約/相互作用/不変条件）
3. 下層: コード / 設定 / テスト

矛盾が見つかったら、**高層 > 中層 > 下層**の順で整合させる。
- 高層と中層が未確定なら、推測で実装を進めない。必要情報を質問して確定する。

## 入口（推奨フロー）
- 変更前: `/arch-orchestrate`（不足情報の質問 → 変更計画 → 関連ビュー/モジュール特定）
- 実装中: `/arch-plan`（差分の設計更新案を作る）
- 実装後: `/arch-sync`（ドキュメントと対応表の更新、ADRの起票/更新）
- 任意: `/arch-audit`（整合チェック）

## 重要な場所
- 高層: `arch/00-kernel.md`（座標系/用語/不変条件）
- ビュー: `arch/02-views/*`
- 対応表: `arch/03-correspondence.json`
- 変更規約: `arch/04-consistency.md`
- ADR: `arch/decisions/*`

## 中層ドキュメント（各ディレクトリ）
- そのディレクトリ（モジュール）に `MODULE.md` を置く（テンプレは `arch/templates/MODULE.md`）。
- Claude Code の局所メモリとして `CLAUDE.md` を置いてよい（テンプレは `arch/templates/DIRECTORY_CLAUDE.md`）。
