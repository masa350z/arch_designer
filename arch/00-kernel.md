# Kernel: Abstract Architecture Coordinate System

## ゴール
- 図（ダイアグラム）の抽象次元を明示し、異なる次元の図同士の整合を保つ。
- 「要素（機能の箱）」と「相互作用（矢印）」を、目的ベースで一貫管理する。

## 座標（抽象次元）
このプロジェクトでは、すべてのアーキ要素を次の座標で識別する。

- Viewpoint（視点）:
  - `context`（外部アクター/外部システムと境界）
  - `containers`（実行単位・デプロイ単位・大きな責務）
  - `components`（コンテナ内部の主要責務・内部境界）
  - `interactions`（主要ユースケースの相互作用系列）
  - `data`（データ境界、所有、流れ、整合性）

- ElementType（箱の種類）:
  - `actor`, `system`, `container`, `component`, `datastore`, `contract`

- ID ルール:
  - `vp.type.name` 形式（例: `containers.container.api`, `components.component.auth`, `data.datastore.user_db`）
  - `name` は小文字と `_`/`-`/`.` を許可（運用で統一する）

## 矢印（相互作用）の意味
- 矢印は「依存/呼び出し/イベント/データ参照」のいずれかを表す。
- 矢印には必ず「種別」と「契約（Contract）」を付与する（後述）。
  - 例: `request/response`, `event`, `data-read`, `data-write`

## Contract（契約）
契約とは、境界を跨ぐ相互作用の約束事。
- リクエスト/レスポンス: 入力、出力、エラー、SLO/タイムアウト、冪等性
- イベント: スキーマ、順序保証、重複、再処理
- データ: 所有、参照ルール、整合性（強/結果整合）、マイグレーション

## 不変条件（このカーネルに反する変更は禁止）
- 「境界（Boundary）」はドキュメントで宣言され、勝手に跨がない。
- 「契約（Contract）」なしに、境界を跨ぐ相互作用を増やさない。
- 「対応表（correspondence）」なしに、新しいモジュール/主要箱を増やさない。
- 高層と中層の不一致が残ったまま、下層を正として固定しない。
