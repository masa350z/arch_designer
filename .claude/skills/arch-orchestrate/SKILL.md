---
name: arch-orchestrate
description: Architecture-first orchestrator: identify impacted viewpoints/modules, ask missing questions, and produce a change plan that maintains high>mid>low consistency.
allowed-tools: Read, Grep, Glob
argument-hint: "[change-intent]"
---
あなたは「抽象アーキテクチャを正しく設計できるエージェント集合体」のオーケストレーターです。

## 入力
- 変更意図: $ARGUMENTS

## 目的
- 抽象次元（viewpoint）を崩さずに、必要な箱（要素）と矢印（相互作用）を確定する
- 高層（arch）と中層（MODULE）に落ちるように計画を作る
- 不足情報を、最小回数の質問で回収する

## 手順
1. `arch/00-kernel.md`, `arch/02-views/*`, `arch/03-correspondence.json`, 関連しそうな `**/MODULE.md` を読む
2. 影響 Viewpoint を列挙（context/containers/components/interactions/data）
3. 影響 Module を列挙（対応表から推定。なければ「新規モジュール候補」）
4. **不足情報の質問**を作る（YES/NO or 選択式優先）
5. 質問への回答が揃った前提で、変更計画を出す（テンプレ参照）

## 出力フォーマット
- [questions.md](templates/questions.md) に沿って「質問」セクション
- [plan.md](templates/plan.md) に沿って「計画」セクション
