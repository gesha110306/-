# HostPilot AI - Product Development Roadmap

This document outlines the phased development roadmap for the long-term progression of HostPilot AI.

---

## 📍 Phase 0: Foundation
- **Goal**: Establish the production-quality, scalable bedrock.
- **Deliverables**:
  - [x] FastAPI async core with PostgreSQL and Alembic database engine.
  - [x] Single-user secure JWT authentication skeleton.
  - [x] Flutter Material 3 premium dark workspace client.
  - [x] Riverpod and GoRouter dynamic architecture configurations.
  - [x] Professional project documentation and guidelines.
- **Status**: **COMPLETED** 🎉

---

## 📍 Phase 1: Listing Management
- **Goal**: Allow storing, managing, and indexing rental/acquisition properties.
- **Deliverables**:
  - Implement the `listings` table and model.
  - Build Flutter views for listing cataloging (Add, Edit, View lists).
  - Create a web scraping parser pipeline skeleton under `backend/app/services/scraper/`.
- **Status**: **PLANNED (Next Module)**

---

## 📍 Phase 2: AI Analysis
- **Goal**: Inject property-intelligence analytics directly into listings.
- **Deliverables**:
  - Connect the backend `AIGateway` to live providers.
  - Implement a specialized **Analysis Agent** evaluating property attributes, margins, and market prices.
  - Integrate an automated pricing assessment button on the Flutter Dashboard.
- **Status**: **PLANNED**

---

## 📍 Phase 3: CRM
- **Goal**: Manage lead acquisition pipelines and communication loops.
- **Deliverables**:
  - Add tables for `leads`, `conversations`, and `messages`.
  - Design a Kanban-style pipeline board inside the Flutter client.
  - Integrate message history threads mapping communications with property brokers.
- **Status**: **PLANNED**

---

## 📍 Phase 4: AI Outreach Assistant
- **Goal**: Automatically draft highly persuasive custom messages.
- **Deliverables**:
  - Implement an **Outreach Agent** combining property listing variables and broker bios.
  - Display AI message drafting suggestions inside conversation detail panels.
  - Set up quick copy-to-clipboard actions and push notification alerts.
- **Status**: **PLANNED**

---

## 📍 Phase 5: Video Generation Engine
- **Goal**: Automatically build marketing videos for acquired properties.
- **Deliverables**:
  - Create `VideoProject` models.
  - Set up standard templates integrating FFmpeg, audio synthesis (TTS), and property image slide transitions.
  - Connect a **Video Director Agent** to compile scripts and slide sequences dynamically.
- **Status**: **PLANNED**

---

## 📍 Phase 6: Automation System
- **Goal**: Fully hands-off background operation.
- **Deliverables**:
  - Activate background workers (Celery/ARQ) on the prepared **Redis** stack.
  - Implement scheduled tasks scanning property portals nightly.
  - Deploy notification templates informing the owner of newly identified hot leads.
- **Status**: **PLANNED**

---

## 📍 Phase 7: Future Public Product Preparation
- **Goal**: Clean separation of code for commercialization.
- **Deliverables**:
  - Abstract user tables for multi-tenant SaaS configuration.
  - Integrate billing packages (Stripe, standard tiers).
  - Develop an administrator backend panel for workspace moderation.
- **Status**: **PLANNED (Long-term)**
