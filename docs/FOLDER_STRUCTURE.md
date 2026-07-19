# HostPilot AI - Directory Hierarchy Map

This document presents the complete codebase directory structure for the **HostPilot AI** workspace foundation, outlining key module locations and architectural boundaries.

---

## Overall Structure

```
.github/
  workflows/              # GitHub Actions CI definitions
backend/                  # Python API server
  app/
    api/                  # Endpoint routers & includes
    core/                 # Config, Logging, Security, and DB Engine
    models/               # SQLAlchemy Declarative Models
    repositories/         # Generic and Concrete CRUD repositories
    schemas/              # Pydantic validation schemas
  migrations/             # Alembic version files and scripts
  tests/                  # Pytest test cases and conftest setup
docker/                   # Production-ready Compose & Dockerfiles
docs/                     # Extensive system guides and documentation
frontend/                 # Flutter mobile codebase
  lib/
    core/                 # Shared system concerns (routing, themes, network, constants)
    features/             # Sliced business features (splash, auth, dashboard)
    shared/               # Globally reusable UI components
  test/                   # Widget tests suite
scripts/                  # Bootstrap & tooling utilities
.env.example              # Variables configuration template
README.md                 # Entry Welcome Guide
```

---

## Detailed Directory Map

### 1. Backend Core `/backend`
- `app/api/endpoints/`: House specialized routers.
  - `health.py`: Standard diagnostic endpoints (database ping).
  - `auth.py`: Owner registration, token generation, and `/me` query routines.
- `app/core/`: Application-wide engine configs.
  - `config.py`: Pydantic Settings loaders with `.env` file mapping.
  - `database.py`: SQLAlchemy async connection pool and yield helpers.
  - `exceptions.py`: Custom AppExceptions mapping database failures to JSON.
  - `error_handlers.py`: Exception capture middleware.
  - `logging.py`: Structured console logging handlers.
  - `security.py`: Password hashing (bcrypt) and JWT credentials encoders.
- `app/models/`: Declarative models.
  - `models.py`: Defines SQL schemas (e.g. `users` and `settings` 1:1 map).
- `app/repositories/`: Data Access layers.
  - `base.py`: Generic repository defining base CRUD methods.
  - `user.py`: Specific repositories for users and application settings.
- `app/schemas/`: Typed schema structures.
  - `schemas.py`: Rigid inputs/outputs Pydantic validators.

---

### 2. Frontend Core `/frontend`
- `lib/core/`: Global concerns.
  - `constants/`: Global constants (`environment.dart` loaded at run-time).
  - `errors/`: Custom error types and handling routines.
  - `network/`: Dio client wrapper (`dio_client.dart`) with request logger interceptors and standard timeouts.
  - `routing/`: Declarative GoRouter routing definitions (`app_router.dart`) with built-in dynamic auth redirect guards.
  - `theme/`: Professional Material 3 Dark theme color palette mappings (`app_theme.dart`).
  - `utils/`: Reusable static formatting and parsing tools.
- `lib/features/`: Feature modules.
  - `splash/`: Splash Screen and initial state.
  - `auth/`: Login placeholder screen and session state notifier (`auth_provider.dart`).
  - `dashboard/`: Premium workspace main layout screen.
- `lib/shared/`: Shared reusable components.
  - To be populated with generic buttons, inputs, and layout wrappers as needed.
