---
paths:
  - "arch/**"
---
# Architecture Discipline (arch/**)

- `arch/00-kernel.md` の座標系（Viewpoint/ID/Contract）を崩さない。
- 新しい箱（主要要素）や矢印（越境相互作用）を増やすときは、
  - 対応する Module を決める
  - Contract を作る（どこに定義したか追跡可能にする）
  - `arch/03-correspondence.json` を更新する
