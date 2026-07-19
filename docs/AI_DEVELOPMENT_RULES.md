# HostPilot AI - AI Development Rules & Guardrails

This document establishes the operational guardrails, rules, and procedures that **all future AI coding agents and human developers must strictly adhere to** before making any modifications to the HostPilot AI codebase.

---

## 1. Before Modifying Code (The Preparation Phase)

You **must** execute these 5 steps in sequential order before modifying any file:

1. **Read All System Docs**:
   Carefully review `docs/PROJECT_BIBLE.md`, `docs/ARCHITECTURE.md`, `docs/DEVELOPMENT.md`, and `docs/AI_SYSTEM.md`. Do not start writing code with incomplete context.
2. **Analyze Existing Architectural Boundaries**:
   Trace current data access boundaries. For database queries, ensure you reuse the established `BaseRepository` and do not write direct session executes unless abstracting them. On the mobile client, ensure state remains strictly separated inside Riverpod Notifiers, keeping screens purely as consumer views.
3. **Formulate a Targeted Implementation Plan**:
   Write down your proposed changes and break them down into specific, micro-steps. Request a plan review using `request_plan_review` and obtain approval before using the `set_plan` tool.
4. **Identify Integration Risks**:
   Highlight any potential issues (e.g. database locks, thread blocks by synchronous LLM client calls, UI rendering overflows on narrow mobile screens).
5. **Only Then Modify Code**:
   Always execute edits using targeted git merge diff files (`replace_with_git_merge_diff`) or precise write tools (`write_file`). Never overwrite files blindly with massive block structures.

---

## 2. After Modifying Code (The Verification Phase)

Once edits are applied, you **must** execute these steps to ensure production readiness:

1. **Practice Proactive Testing & Verification**:
   - Run the backend test suite: `PYTHONPATH=. pytest backend/tests/` (ensure any new endpoint or logic is fully backed by unit/integration tests).
   - Run the frontend test suite: `cd frontend && flutter test` (ensure zero widget compilation or layout errors occur).
   - Run the static analysis: `cd frontend && flutter analyze` (ensure zero linter or type assignment errors).
2. **Read-back Written Files**:
   Always double-check your applied modifications by reading back the actual files using read-only tools (`read_file`, `list_files`) to confirm there are no compile syntax anomalies.
3. **Update Master Documentation**:
   - If adding new database tables, update `docs/DATABASE.md` and regenerate the Mermaid ERD map.
   - If adding or changing features, update `docs/FEATURE_STATUS.md`.
4. **Explain Architectural Changes**:
   Detail exactly *what* was modified, *why* specific choices were made, and explain any deviations or enhancements added to the core system in your final summary response.

---

## 3. Strict Prohibitions (Non-Negotiable)

- **No SaaS or Billing integration**: HostPilot AI is a private single-user command space. Do not add Stripe, plans, public registration gates, or team administration screens.
- **No Direct LLM API Calls**: Never import OpenAI, Anthropic, or other model client SDKs inside feature domains. All prompt queries **must** be routed through the abstracted `AIGateway` gateway layer.
- **No Stateful Business Logic in UI**: Do not write complex state updates inside Flutter's `StatefulWidget` states. Keep widgets clean and delegate state and side-effects strictly to Riverpod providers.
- **No Bypassing Migrations**: Never manually alter live PostgreSQL database tables. Always generate structured, automated Alembic migration scripts and verify histories before merging.
