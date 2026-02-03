# Components View

## Components (examples)
- components.component.auth
- components.component.billing
- components.component.catalog

## Diagram
```mermaid
flowchart LR
  auth[components.component.auth] --> billing[components.component.billing]
  billing --> catalog[components.component.catalog]
```

## Notes
- 「内部境界」を宣言する（同一コンテナ内でも境界は存在しうる）
- 依存方向は原則として一方向
