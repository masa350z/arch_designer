# Context View

## Elements
- (例) actor.user
- (例) system.external_payment
- (例) system.product

## Diagram (Mermaid example)
```mermaid
flowchart LR
  user[actor.user] --> product[system.product]
  product --> extpay[system.external_payment]
```

## Notes
- 境界（system.product）と外部（actor/system.*）を明確にする
- 外部との矢印には契約（contract）を作る（どこに記述するかは interactions.md / MODULE.md）
