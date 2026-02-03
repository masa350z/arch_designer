# Principles (Language/Framework Agnostic)

- **Purpose-first**: モジュールは「目的/責務」で分割し、言語やFWの都合を優先しない。
- **Explicit boundaries**: 境界は `MODULE.md` と対応表に明示し、相互依存を最小化する。
- **Contract-driven interactions**: 境界を跨ぐ矢印には必ず契約を作る（入力/出力/失敗/性能）。
- **One owner per datum**: 重要データには所有者（書き込み権限）を一意に決める。
- **Change is a first-class citizen**: 変更は「高層→中層→下層」の順で設計・整合する。
- **Traceability**: 主要な箱と矢印は `arch/03-correspondence.json` でコードに結びつく。
