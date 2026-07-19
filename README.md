# HostPilot AI - Private Property Workspace Foundation

HostPilot AI is a production-quality, private Android application tailored for a single property owner (with zero subscriptions, payments, or multi-user support). This repository establishes the robust, highly scalable, and clean project foundation upon which all future AI-driven assistant and workflow features will be built.

---

## 🚀 Architectural Vision & Clean Code Foundation

This project is built from the ground up as a premier private workspace foundation, leveraging a **Feature-First Architecture**, **SOLID principles**, and strict software engineering guidelines:

- **Frontend (Flutter)**: Structured using a feature-first approach with declarative routing ([GoRouter](https://pub.dev/packages/go_router)), modern state management ([Riverpod](https://riverpod.dev/)), and a minimal premium Material 3 dark layout.
- **Backend (Python)**: Engineered around [FastAPI](https://fastapi.tiangolo.com/), async database sessions with [SQLAlchemy 2.0](https://www.sqlalchemy.org/), database migrations with [Alembic](https://alembic.sqlalchemy.org/), rigid validation via [Pydantic v2](https://docs.pydantic.dev/), and highly structured error/logging layers.
- **Database (PostgreSQL & Redis)**: Clean relational schema for `User` and `SettingsModel` (1:1 relation), with Redis prepared for future caching and workflow queuing.
- **CI/CD & Virtualization**: Fully automated GitHub Actions and production-ready Docker containers.

---

## 📂 Repository Layout

```
├── .github/workflows/    # CI pipelines (Pytest, Migrations, Flutter tests)
├── backend/              # FastAPI application & Pytest suite
├── docker/               # Compose & Dockerfiles
├── docs/                 # Detailed architectural and setup guides
├── frontend/             # Flutter (Material 3, Riverpod, GoRouter)
├── scripts/              # Local environment bootstrapping scripts
└── .env.example          # Environment configuration template
```

For a comprehensive explanation of our structure, please review [docs/FOLDER_STRUCTURE.md](docs/FOLDER_STRUCTURE.md).

---

## 📖 In-Depth Guides & Documentation

To understand the core decisions, design principles, and guidelines for extending HostPilot AI, please read the documents below:

1. **[Architecture Guide (docs/ARCHITECTURE.md)](docs/ARCHITECTURE.md)**: Zero-SaaS private model, Generic Repository pattern, dynamic GoRouter protection, and clean DI.
2. **[Development Setup (docs/DEVELOPMENT.md)](docs/DEVELOPMENT.md)**: Getting started, migrations, Docker compose, and running tests.
3. **[Folder Structure Map (docs/FOLDER_STRUCTURE.md)](docs/FOLDER_STRUCTURE.md)**: Visual breakdown of clean code boundaries.
4. **[UX & UI Guidelines (docs/UX_GUIDELINES.md)](docs/UX_GUIDELINES.md)**: Minimalist, premium dark theme styling guidelines inspired by Linear and Raycast.

---

## ⚡ Quick Start

### 1. Backend Setup (Local)
Ensure you have Python 3.12+ installed, then run:
```bash
# Clone the repository & create env file
cp .env.example .env

# Spin up Postgres & Redis containers
docker compose -f docker/docker-compose.yml up -d db redis

# Install packages
pip install -r backend/requirements.txt

# Run migrations
cd backend
alembic upgrade head

# Start development server
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. Frontend Setup (Local)
Ensure you have the latest Flutter stable SDK installed:
```bash
cd frontend
flutter pub get
flutter test
flutter run
```

---

## 🧪 Testing and Verification

Our codebase achieves high test coverage and is fully verified across all layers:

- **Backend**: Execute `PYTHONPATH=. pytest backend/tests/` to run the integration test suites.
- **Frontend**: Execute `cd frontend && flutter test` to run the Material 3 screen widget tests.
- **Static Analysis**: Run `cd frontend && flutter analyze` to verify clean dart code.
