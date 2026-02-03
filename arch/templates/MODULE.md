<!--
module_id: mod.<name>
arch_refs: containers.container.<x>, components.component.<y>
code_paths: src/<module>/**
-->

# Module: <Title>

## Intent (目的)
- このモジュールが「何のために存在するか」

## Responsibilities (責務)
- やること（箱の中身）
- やらないこと（Non-goals）

## Public Interfaces (境界の契約)
- Inbound:
  - contract.<id>: 入力/出力/失敗/性能/冪等性
- Outbound:
  - contract.<id>: 依存先と契約

## Data (所有/参照)
- Owned data:
- Read-only data:
- Consistency model:

## Interactions (相互作用)
- 主要シナリオと矢印の説明（Interactions view とのリンクがあると良い）

## Invariants (不変条件)
- 絶対に破ってはいけないルール

## Operational Considerations (運用)
- Observability（ログ/メトリクス/トレースの責務）
- Rate limits / timeouts / retries の方針

## Tests (検証)
- 重要なユースケースとテスト観点
