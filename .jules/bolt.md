# Bolt's Journal - Critical Learnings

This journal documents critical architectural performance bottlenecks, failed optimizations, codebase-specific anti-patterns, and surprising performance edge cases.

## 2025-02-23 - Prevent N+1 queries and MissingGreenlet errors via eager loading
**Learning:** In async SQLAlchemy with PostgreSQL (asyncpg), 1:1 relationships loaded lazily (default) cause `MissingGreenlet` errors or trigger redundant database queries when serialized via Pydantic (`from_attributes = True`). This represents a significant N+1 query performance bottleneck and a correctness hazard in async environments.
**Action:** Overriding generic `get` repository queries to explicitly use `joinedload(User.settings)` on critical paths ensures that relationships are eagerly loaded in a single query, completely eliminating N+1 performance issues and preventing runtime exceptions.
