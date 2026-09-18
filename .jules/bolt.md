## 2025-05-18 - Eager Loading User Settings in UserRepository
**Learning:** In SQLAlchemy async operations with Pydantic serialization of 1:1 models (such as `User.settings`), lazily accessing relationships during Pydantic schema dumping triggers additional database queries (N+1 queries) and can cause `MissingGreenlet` async errors.
**Action:** Use `.options(joinedload(Model.relationship))` in repository `get` and `get_by_email` queries to eagerly load 1:1 relationships in a single SQL JOIN query.
