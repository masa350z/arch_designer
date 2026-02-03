# Interactions View (Key Scenarios)

## Scenario: (name)
- Goal:
- Trigger:
- Success path:
- Failure modes:
- Non-goals:

## Sequence (Mermaid example)
```mermaid
sequenceDiagram
  participant U as actor.user
  participant W as containers.container.web
  participant A as containers.container.api
  participant D as data.datastore.primary_db

  U->>W: action (contract.*)
  W->>A: request (contract.*)
  A->>D: write/read (contract.*)
  A-->>W: response (contract.*)
  W-->>U: result
```

## Contracts referenced
- contract.<name> (定義場所: MODULE.md の Interfaces または別ドキュメント)
