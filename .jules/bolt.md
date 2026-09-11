## 2025-05-18 - Eager Loading 1:1 Relationships in Async SQLAlchemy
**Learning:** In Async SQLAlchemy with Pydantic serialization (`from_attributes=True`), lazy-loaded 1:1 relationships trigger N+1 queries or fail with `MissingGreenlet` error. Furthermore, when using `joinedload()`, `.unique()` must be called on `Result` before `.scalar_one_or_none()`.
**Action:** Always use `.options(joinedload(...))` and `.unique()` on repository `get` and lookup queries when models are returned to endpoint handlers for schema response serialization.
