## 2026-02-18 - [Optimizing SQLAlchemy 1:1 Lazy-Loading with joinedload]
**Learning:** Eager loading 1:1 relationships using `joinedload` on query endpoints (such as `UserRepository.get` and `UserRepository.get_by_email`) significantly boosts database read latency, avoids N+1 query patterns, and completely prevents async-session `MissingGreenlet` exceptions when serializing models with related schema fields.
**Action:** Always prefer eager loading (`joinedload`) for tight, non-optional relationships whose fields are always referenced by API schemas.
