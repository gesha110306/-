# Bolt's Journal - Critical Learnings

## 2026-07-19 - Eager loading of 1:1 user settings in async SQLAlchemy environments
**Learning:** Accessing the 1:1 `settings` relationship on a `User` model in an asynchronous environment can cause `MissingGreenlet` errors during Pydantic serialization (e.g. at the `/me` endpoint) or trigger silent lazy-loading N+1 queries.
**Action:** Always override the basic repository query methods (like `get` and `get_by_email`) on `UserRepository` to eagerly load `settings` using `joinedload(User.settings)`. This guarantees safety, eliminates N+1 query bottlenecks, and increases endpoints' response time.
