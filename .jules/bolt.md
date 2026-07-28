# Bolt's Journal - Critical Learnings

## 2025-02-18 - [FastAPI Serialization & SQL Alchemy 1:1 Async Eager Loading]
**Learning:** In async SQLAlchemy, accessing a 1:1 relationship (like `User.settings`) during FastAPI response serialization causes either empty/null results or `MissingGreenlet` exceptions because lazy loading is unsupported synchronously inside the serializer. Eagerly loading the relation with `joinedload(User.settings)` on primary fetch routes (`get` and `get_by_email`) avoids N+1 queries and ensures complete data is serialized.
**Action:** Always eagerly load related 1:1/1:N tables with `joinedload` or `selectinload` when querying entities that are immediately serialized to responses containing the nested schema.

## 2025-02-18 - [Scaling Bcrypt Rounds for Pytest Latency Optimization]
**Learning:** Password hashing with standard work factors (e.g., 12 rounds) consumes around ~350ms per check, which adds massive latency to test suites. Automatically detecting `pytest` via `sys.modules` and scaling down `BCRYPT_ROUNDS` to 4 reduces latency to ~2ms per hash while preserving production security.
**Action:** Scale down password hashing complexity/work factor dynamically when running in a testing environment (`sys.modules` check).
