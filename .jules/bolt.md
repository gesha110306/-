## 2026-09-14 - Eager Loading 1:1 Relationships in Async SQLAlchemy
**Learning:** In async SQLAlchemy, lazily loaded 1:1 relationships on models (like `User.settings`) cause N+1 query overhead and trigger `MissingGreenlet` exceptions during Pydantic schema validation when attributes are accessed synchronously during model serialization.
**Action:** Always use `options(joinedload(...))` in repository fetch methods (`get`, `get_by_email`) when the relationship is required by the response schema.
