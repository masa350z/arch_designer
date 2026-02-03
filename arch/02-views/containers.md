# Containers View

## Containers
- containers.container.web
- containers.container.api
- containers.container.worker
- data.datastore.primary_db

## Diagram
```mermaid
flowchart LR
  web[containers.container.web] --> api[containers.container.api]
  api --> db[data.datastore.primary_db]
  api --> worker[containers.container.worker]
```

## Responsibilities
- web: UI/edge
- api: application boundary / contracts
- worker: async workloads
- db: owned data store
