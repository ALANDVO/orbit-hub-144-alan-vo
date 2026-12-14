# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

project-skeleton

## Roadmap

### project-skeleton — Project skeleton with FastAPI backend and React frontend

Status: done

Acceptance:
- backend/app/main.py exports FastAPI app
- frontend/package.json with React + TypeScript + Vite
- Dockerfiles for backend and frontend
- compose.yaml with Keycloak and volumes
- CI workflow running pytest and npm build/test
- README with install/run/test steps
- portfolio.json with schema_version 1

Implementation: `backend/app/main.py`, `backend/app/api/design_system.py`, `backend/app/services/design_extractor.py`, `backend/app/services/design_auditor.py`, `backend/app/services/craft_floor.py`, `backend/app/models/design_system.py`, `backend/app/core/config.py`, `backend/app/core/database.py`, `backend/app/core/security.py`, `frontend/src/main.tsx`, `frontend/src/App.tsx`, `frontend/src/pages/Dashboard.tsx`, `frontend/src/pages/DesignSystemPage.tsx`, `frontend/src/pages/AuditPage.tsx`, `frontend/src/pages/CraftFloorPage.tsx`, `frontend/src/pages/LoginPage.tsx`, `frontend/src/components/design-system/DesignSystemCard.tsx`, `frontend/src/components/audit/AuditCard.tsx`, `frontend/src/components/craft-floor/CraftFloorCheck.tsx`, `frontend/src/components/layout/MainLayout.tsx`, `frontend/src/components/ui/components.tsx`, `frontend/src/api/client.ts`, `frontend/src/hooks/useDesignSystems.ts`, `frontend/src/hooks/useAudits.ts`, `frontend/src/hooks/useCraftFloor.ts`, `frontend/src/types/api.ts`

Tests: `backend/tests/test_api.py`, `frontend/src/test/components.test.tsx`

### design-system-engine — Design system extraction engine (core AI/ML feature)

Status: done

Acceptance:
- Analyzes React/TypeScript codebase for design tokens
- Extracts type scale, color palette, spacing, component patterns
- Generates DESIGN.md with 8-section format
- Works offline without LLM key

### audit-workflow — Design audit workflow with RTL detection

Status: done

Acceptance:
- Flags physical CSS properties on RTL pages
- Reports margin/padding/border/text-align/float issues
- Scoring with internationalization dimension

Implementation: `backend/app/services/design_auditor.py - check_physical_properties, detect_rtl functions`, `backend/app/api/design_system.py - audit endpoints`, `frontend/src/pages/AuditPage.tsx - audit detail page`, `frontend/src/components/audit/AuditCard.tsx - findings display`, `frontend/src/hooks/useAudits.ts - React Query hooks`

Tests: `backend/tests/test_api.py::TestDesignAudit::test_audit_rtl_physical_properties`, `backend/tests/test_api.py::TestDesignAudit::test_audit_ltr_advisory_only`

### craft-floor-workflow — Craft floor quality gate before UI edits

Status: in_progress

Acceptance:
- Loads quality rules before UI modifications
- Enforces absolute bans (no layout thrash, no raw CSS injection)
- Integrates with editor workflow

Implementation: `backend/app/services/craft_floor.py - check_craft_floor function with built-in ban/warning/advisory rules`, `backend/app/api/design_system.py - /craft-floor/check endpoint`, `backend/tests/test_api.py - TestCraftFloor with 4 passing tests`, `backend/bin/craft_floor_check.py - CLI tool for editor workflow integration`

Tests: `backend/tests/test_api.py::TestCraftFloor::test_craft_floor_layout_thrash`, `backend/tests/test_api.py::TestCraftFloor::test_craft_floor_raw_css_injection`, `backend/tests/test_api.py::TestCraftFloor::test_craft_floor_pass`, `backend/tests/test_api.py::TestCraftFloor::test_craft_floor_rtl_physical_props`

### auth-oidc — OIDC authentication with Keycloak

Status: planned

Acceptance:
- Authorization code flow with PKCE
- HttpOnly SameSite cookies + CSRF protection
- Viewer/Operator/Admin roles
- Demo mode explicitly labeled and localhost-bound

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
