# HostPilot AI - Development Setup & Contribution Guide

This document guides developers through setting up, configuring, running, and testing the **HostPilot AI** application.

---

## 1. Local Prerequisites
Ensure you have the following installed on your machine:
- **Python 3.12+**
- **Flutter SDK 3.19+** (Stable Channel)
- **Docker** and **Docker Compose**

---

## 2. Environment Variables Configuration

We use environment files for configuration management. A template is provided at `.env.example`.
1. Copy the file: `cp .env.example .env`
2. Fill in the parameters (defaults are already configured for local development).

---

## 3. Virtualization & Local Services (Docker)

To spin up our PostgreSQL and Redis databases in the background, run:
```bash
docker compose -f docker/docker-compose.yml up -d db redis
```

### Checking Database Logs:
```bash
docker compose -f docker/docker-compose.yml logs -f db
```

---

## 4. Backend Setup

1. **Create and Activate a Virtual Environment (Optional but recommended)**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
2. **Install Dependencies**:
   ```bash
   pip install -r backend/requirements.txt
   ```
3. **Apply Database Migrations (Alembic)**:
   ```bash
   cd backend
   alembic upgrade head
   ```
4. **Start the API Server**:
   ```bash
   uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
   ```
5. **Interactive OpenAPI Docs**:
   Navigate to [http://localhost:8000/docs](http://localhost:8000/docs) in your browser.

---

## 5. Database Migrations (Alembic)

Whenever you add or modify a model in `backend/app/models/models.py`, you must generate a new database migration:

1. **Auto-generate Migration Script**:
   Ensure your local DB container is running, then run:
   ```bash
   cd backend
   alembic revision --autogenerate -m "Add description of your changes"
   ```
2. **Review Generated Code**:
   Inspect the newly created script under `backend/migrations/versions/` to verify its logic.
3. **Upgrade Local Database**:
   ```bash
   alembic upgrade head
   ```
4. **Downgrade/Rollback Migrations**:
   ```bash
   alembic downgrade -1
   ```

---

## 6. Frontend Setup

1. **Fetch Flutter Dependencies**:
   ```bash
   cd frontend
   flutter pub get
   ```
2. **Run Static Analysis (Linter)**:
   Ensure code matches strict quality conventions:
   ```bash
   flutter analyze
   ```
3. **Launch the Application**:
   - Ensure an Android Emulator or physical device is active.
   - Run:
     ```bash
     flutter run
     ```
   - *Note*: Standard Android emulators map local host to `10.0.2.2`. This is pre-configured as the default API endpoint in `Environment.apiBaseUrl`.

---

## 7. Testing Suite Execution

Both layers include thorough unit and integration tests. Run them before every push.

### 7.1 Backend Tests (Pytest)
Ensure your environment variables are configured and local services are running, then run:
```bash
# From repository root
PYTHONPATH=. pytest backend/tests/
```

### 7.2 Frontend Tests (Flutter)
```bash
# From frontend folder
cd frontend
flutter test
```
