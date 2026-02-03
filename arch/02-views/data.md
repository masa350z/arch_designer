# Data View

## Data stores
- data.datastore.primary_db
- data.datastore.cache
- data.datastore.object_store

## Ownership
- primary_db: owner = containers.container.api
- cache: owner = containers.container.api
- object_store: owner = containers.container.worker (例)

## Rules
- read/write の権限（境界）を明記する
- 越境アクセスが必要なら「契約」と「理由」を明記する
