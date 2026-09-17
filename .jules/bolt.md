# Bolt's Journal

## 2025-05-18 - Eager Loading Relationships in Async SQLAlchemy
**Learning:** In async SQLAlchemy with FastAPI serialization, lazy-loading relationships (like `User.settings`) during response schema dumping triggers secondary queries and can lead to N+1 query patterns or `MissingGreenlet` async errors.
**Action:** Eagerly load 1:1 and required relationships using `joinedload` on repository queries like `get` and `get_by_email`.
