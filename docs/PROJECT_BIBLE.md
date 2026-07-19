# HostPilot AI - Project Bible

## 1. Product Vision
HostPilot AI is a premium, private, locally orchestrated property management workspace designed to give its owner absolute control and superpowers over real estate listings, outreach, lead management, and custom video generation.

---

## 2. Why This Project Exists
In a world dominated by bloated SaaS platforms, recurring subscription models, data privacy concerns, and restrictive rate limits, HostPilot AI takes a radically different path. It is engineered specifically as a **private tool for a single owner**. It allows direct, unmediated communication with property portals, private AI agent execution, and dedicated localized databases.

---

## 3. Main User Problem
The target user owns and operates multiple rental properties or acts as an active acquisition broker.
- **SaaS fatigue**: Subscriptions are expensive and fragmented.
- **Data Privacy**: Listing insights, client conversations, and lead data shouldn't sit on a shared multi-tenant database.
- **Workflow bottlenecks**: Analysing properties on portals, drafting outreach messages, generating listing videos, and following up with leads currently requires context-switching across 5+ different web tools.

---

## 4. Target User
- **Name**: Georgy
- **Role**: Property owner, real estate manager, and listing creator.
- **Requirements**: Premium minimalist dark UX, highly reliable background scheduling, deep AI reasoning integrated directly into the workspace, and offline-first/private local data storage.

---

## 5. Current MVP Definition
The current foundation defines the core boundaries of the system:
- Fully validated JWT authentications with a single-user database lock.
- Robust Material 3 premium UI skin layout matching top developer tools (Linear, Raycast).
- A standardized, decoupled SQLAlchemy 2.0 and repository layer.
- **Step-ready AI foundation layer** containing an abstracted dynamic AI Gateway interface, standard schemas, and prepared configuration.

---

## 6. Non-Goals
To prevent feature creep, we explicitly list the following non-goals:
- **No Multi-User support**: No SaaS, billing portals, multi-tenant databases, or team invite screens.
- **No Shared Hosting SaaS**: It runs privately under Docker on Georgy's dedicated instance, connecting natively to his Android application.
- **No Public Marketplace/App Stores**: Intended only for private ad-hoc installation.

---

## 7. Product Principles
- **Privacy First**: All listing analytics, leads, and messages must live in the private PostgreSQL/SQLite database. No third-party multitenancy.
- **No Hardcoding**: Credentials, APIs, timeouts, and provider modes must use environment variables loaded cleanly at startup.
- **Aesthetic Excellence**: UI/UX must look like high-end developer software. Minimalist, flat, heavy zinc colors, and sharp violet accents.
- **Modular Autonomy**: AI agents must be self-contained modules that easily connect to the API router through the core gateway.

---

## 8. Long-Term Vision
HostPilot AI will grow into a completely automated properties acquisition pilot. Georgy will be able to leave the application running on his server, which will automatically scan property web portals, analyze pricing metrics using local agents, draft and dispatch outreach messages to hot leads, and automatically generate and upload premium short-form marketing videos for acquired properties.
