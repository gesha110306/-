## 2025-05-10 - Eager loading 1:1 relationships in SQLAlchemy Async Repositories
**Learning:** Accessing un-eagerly loaded 1:1 relationships during schema serialization causes extra database queries (N+1 query overhead) and can trigger `MissingGreenlet` errors in async SQLAlchemy. Using `joinedload` in repository queries retrieves the parent entity and its relationship in a single SQL query.
**Action:** Always apply `.options(joinedload(...))` on repository query methods when fetched models are serialized with nested relationship schemas.
