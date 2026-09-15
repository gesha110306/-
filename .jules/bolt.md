## 2025-05-15 - Eager Loading User Settings in UserRepository
**Learning:** UserRepository eagerly loading the 1:1 `settings` relationship for `User` using `joinedload(User.settings)` on `get` and `get_by_email` queries eliminates performance-degrading N+1 queries and prevents async SQLAlchemy `MissingGreenlet` errors.
**Action:** Always use `joinedload` or `selectinload` for 1:1 relationships in async SQLAlchemy repository methods when response schemas serialize nested relations.
