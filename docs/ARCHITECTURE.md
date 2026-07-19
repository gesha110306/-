# HostPilot AI - Architectural Decision Record & System Design

This document details the architectural decisions made for **HostPilot AI**. It serves as a guide for all future developers when expanding this premium, private application with AI workflows, CRM, or listing management.

---

## 1. Core Architectural Pillars

### 1.1 Private, Single-User Model
HostPilot AI is **strictly non-SaaS**. There are no subscriptions, public sign-ups, or payment gateways.
- **Security & Privacy**: All listing, lead, and video data belongs solely to the application owner.
- **Single-User Constraint**: The system enforces a strict maximum of **one** user in the database. Any attempt to register a secondary user returns a `400 Bad Request` with `ENTITY_ALREADY_EXISTS`. This guarantees the application owner's data remains safe and mathematically isolated.

### 1.2 SOLID & Clean Architecture Boundaries
The backend and frontend are entirely decoupled and communicate over a typed RESTful API.
- **SOLID Compliance**:
  - *Single Responsibility*: Every class/file has one purpose (e.g. `UserRepository` only manages database transactions for users).
  - *Open/Closed*: Adding new AI workflows doesn't require modifying base routers or existing generic classes.
  - *Interface Segregation*: Generic repositories abstract standard DB operations, keeping features tidy.
  - *Dependency Inversion*: Endpoints depend on repositories, which depend on session factories, entirely managed via FastAPI's `Depends` and Riverpod's `ProviderScope`.

---

## 2. Backend Design

### 2.1 Repository Pattern (Generic CRUD)
To completely decouple our database mapping (SQLAlchemy models) from our business endpoints, we implement the **Repository Pattern**:
- `BaseRepository[ModelType]`: Abstract generic repository wrapping standard operations like `get`, `get_all` (with pagination), `create`, `update`, and `delete`.
- `UserRepository(BaseRepository[User])`: Specific repository extending the base with user-specific query routines (such as `get_by_email`).

This abstraction guarantees that we can easily add new tables (e.g. `listings` or `leads`) without writing repetitive SQL queries.

### 2.2 Asynchronous SQLAlchemy 2.0
We use SQLAlchemy 2.0's fully asynchronous engine (`create_async_engine`) and session mapping (`async_sessionmaker`).
- **Connection Health Checks**: The `/health` endpoint executes a lightweight async raw SQL `SELECT 1` ping.
- **Transactional Isolation**: Sessions are yielded as scoped dependencies (`get_db`) and wrapped inside transaction managers. Under tests, nested transactions are automatically rolled back, keeping tests extremely fast and pollution-free.

### 2.3 Strict Typing, Schemas, & Error Handling
- **Pydantic v2**: All API inputs and outputs are rigidly typed via Pydantic Schemas.
- **Consistent Error Payload**: Any application exception inherits from `AppException` (subclass of FastAPI's `HTTPException`). A global exception handler wraps all failures into a consistent, easily readable JSON format:
```json
{
  "status": "error",
  "error_code": "ENTITY_NOT_FOUND",
  "detail": "User with identifier owner@hostpilot.ai not found"
}
```

---

## 3. Frontend Design

### 3.1 Feature-First Directory Slice
Instead of grouping files by technical concern (e.g., all screens in one folder, all models in another), we group by **business feature**:
- **Benefits**: Excellent code navigability. When adding a new feature (e.g. `listings`), developers create `lib/features/listings/` containing the UI views, state providers, and repositories in one cohesive place.
- **Structure**:
  - `lib/core/`: Global concerns (routing, themes, network clients, constants).
  - `lib/shared/`: Globally reusable UI components (custom buttons, modern dialogs).
  - `lib/features/`: Feature modules (`splash`, `auth`, `dashboard`).

### 3.2 Declarative State Management (Riverpod)
We completely reject stateful UI files (`StatefulWidget`) for business logic. State is externalized into **Riverpod Notifiers**:
- **AsyncNotifier/Notifier**: Exposes clean, synchronous or asynchronous states (e.g. `AuthState`).
- **Separation of Concerns**: UI widgets are purely consumer widgets (`ConsumerWidget`) that subscribe to providers (`ref.watch(authProvider)`) to paint state, and trigger functions (`ref.read(authProvider.notifier).login(...)`) in response to user taps.

### 3.3 Dynamic Route Protection (GoRouter)
Our navigation layer is managed by `GoRouter`.
- **Route Guarding**: We configure a dynamic `redirect` loop that listens directly to our `authProvider` state.
- **Workflow**:
  - If a user is unauthenticated, they are strictly barred from `/dashboard` and rerouted to `/login`.
  - If a user is authenticated, they cannot navigate to `/login` or `/splash` and are redirected to `/dashboard`.
  - This eliminates manual routing logic inside screens and isolates authentication flow checks.

### 3.4 Network Client (Dio Wrapper)
Our networking is powered by a scoped `Dio` client wrapper (`DioClient` under `dioClientProvider`):
- **Configuration**: Standardized connect/receive timeouts loaded from `Environment` settings.
- **Interceptors**: Includes standard request/response logging, and a token injection interceptor skeleton to dynamically attach JWT headers.
- **Typed Failures**: Normalizes HTTP network/socket timeouts or standard JSON error codes into descriptive `NetworkError` classes.
