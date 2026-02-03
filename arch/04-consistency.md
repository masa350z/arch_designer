# Consistency Protocol

## 目的
- 高層（arch）と中層（MODULE.md）の整合を常時保ち、下層（コード）生成が逸脱しないようにする。

## 変更手順（必須）
1. 変更の「目的」と「影響範囲」を明確化（不足は質問して確定）
2. 影響する Viewpoint を特定して更新案を作る（arch/02-views）
3. 影響する Module を特定して `MODULE.md` を更新案に合わせる
4. 対応表 `arch/03-correspondence.json` を更新
5. 実装（コード）を生成/修正
6. 実装後に再度、(2)(3)(4) と矛盾がないことを確認
7. 重要決定は ADR を残す

## 整合ルール（例）
- `containers.container.*` は必ず 1 つ以上の `module` に対応づく
- 新規 `MODULE.md` を作ったら対応表に追記する
- 境界を跨ぐ矢印を増やすなら、contract を追加し、どこで定義したかを追跡可能にする
