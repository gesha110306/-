# HostPilot AI - Background Job & Asynchronous Worker Architecture

This document maps out the architectural plans for handling long-running, CPU-heavy tasks such as property web portal scraping, multi-agent AI assessments, and FFmpeg-based video generation.

---

## 1. System Context & Overview

Mobile API requests must be instantaneous to maintain a premium user experience. Any process taking longer than **200ms** (such as querying an LLM or compiling slides) **must be processed asynchronously** off the main FastAPI HTTP request-response threads:

```
                            ┌──────────────┐
                            │ Flutter App  │
                            └──────┬───────┘
                                   │ (HTTP POST /task)
                                   ▼
                            ┌──────────────┐
                            │ FastAPI App  │
                            └──────┬───────┘
                                   │
                                   │ (Enqueue Job ID)
                                   ▼
 ┌──────────────┐           ┌──────────────┐
 │ Celery / ARQ │◄──────────┤ Redis Queue  │
 │   Workers    │           └──────────────┘
 └──────┬───────┘
        │
        │ (Save State: 'completed' / validated JSON)
        ▼
 ┌──────────────┐
 │  Postgres    │
 │   Database   │
 └──────────────┘
```

---

## 2. Core Components

### 2.1 Redis (The Broker)
- **Role**: Serves as the high-performance, in-memory transport broker for jobs and intermediate cache tracking.
- **Connection**: Loaded via Pydantic settings from `REDIS_URL` (configured as `redis://redis:6379/0` inside the Docker Compose overlay network).

### 2.2 Celery / ARQ (The Workers)
- **ARQ (Preferred)**: ARQ is a lightweight, modern, and fully async job queue backed by Redis and designed specifically for asyncio Python applications like FastAPI.
- **Worker Process**: Run in a separate container (sharing the `backend` codebase under `docker/docker-compose.yml`) using the command:
  ```bash
  arq backend.app.core.workers.WorkerSettings
  ```

### 2.3 Task Status Tracking
Every background task maintains a state node in the PostgreSQL `aijobs` and `tasks` tables:
- **States**: `pending` ──> `running` ──> `completed` | `failed`.
- **API Contract**:
  - `POST /api/v1/listings/scan`: Immediately returns a `202 Accepted` with a generated Job UUID (e.g. `{"job_id": "abc-123-xyz", "status": "pending"}`).
  - `GET /api/v1/jobs/abc-123-xyz`: Allows the Flutter client to poll for current job status, returning structured results once state moves to `completed`.

---

## 3. Implementation Code Blueprint

To guide future developers, here is the boilerplate code template for the ARQ worker structure:

### 3.1 Worker Definition (`backend/app/core/workers.py`)
```python
# Blueprint only - do NOT activate in foundation
from arq import cron
from backend.app.core.config import settings
from backend.app.core.ai.gateway import AIGateway

async def run_ai_property_analysis(ctx, listing_id: str) -> dict:
    """
    Background task called by the queue.
    Uses AIGateway to compile the analysis and stores the result.
    """
    gateway = AIGateway()
    # 1. Fetch listing details from database
    # 2. Run analysis agent
    # 3. Save validated JSON output
    return {"status": "success", "listing_id": listing_id}

async def startup(ctx):
    ctx['ai'] = AIGateway()

async def shutdown(ctx):
    pass

class WorkerSettings:
    functions = [run_ai_property_analysis]
    redis_settings = settings.REDIS_URL
    on_startup = startup
    on_shutdown = shutdown
```

### 3.2 Enqueueing Jobs from Endpoints
```python
from arq import create_pool
from backend.app.core.config import settings

@router.post("/analyze/{listing_id}", status_code=202)
async def trigger_analysis(listing_id: str):
    redis = await create_pool(settings.REDIS_URL)
    # Enqueue background task
    await redis.enqueue_job("run_ai_property_analysis", listing_id)
    return {"job_id": listing_id, "status": "enqueued"}
```
