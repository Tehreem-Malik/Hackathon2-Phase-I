<!--
SYNC IMPACT REPORT
==================
Version Change: [Initial Constitution] → 1.0.0
Action: Initial creation of Evolution of Todo project constitution

Modified Principles:
- Created I. Spec-Driven Development Mandate
- Created II. Agent Behavior & Autonomy
- Created III. Phase Governance & Isolation
- Created IV. Test-Driven Development (TDD)
- Created V. Clean Architecture & Separation of Concerns
- Created VI. Stateless Services & Cloud-Native Design
- Created VII. Technology Stack Compliance

Added Sections:
- Core Principles (7 principles)
- Technology Constraints
- Development Workflow
- Governance

Templates Status:
✅ plan-template.md - Constitution Check section aligns with principles
✅ spec-template.md - User scenarios and requirements align with SDD principles
✅ tasks-template.md - Task structure supports phase governance and TDD principles

Follow-up TODOs: None - all placeholders resolved
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development Mandate

**No code shall be written without approved specifications and tasks.**

All development work MUST follow this strict sequence:
1. Constitution defines project principles and constraints
2. Specifications (spec.md) define user scenarios and requirements
3. Implementation Plan (plan.md) defines technical architecture and approach
4. Tasks (tasks.md) define concrete, testable implementation steps
5. Implementation executes approved tasks

**Rationale**: Spec-Driven Development ensures all code serves a documented purpose, prevents scope creep, enables agent coordination, and maintains architectural integrity across all five phases.

**NON-NEGOTIABLE RULES**:
- Agents MUST NOT write production code without approved spec.md and tasks.md
- Agents MUST NOT invent features not specified in approved specifications
- Agents MUST NOT deviate from approved technical approaches in plan.md
- All refinements and changes MUST occur at the specification level, not at code level
- Code that exists without specification backing is considered non-compliant

### II. Agent Behavior & Autonomy

**Agents operate autonomously within specification boundaries; humans govern through specifications.**

Agents are empowered to:
- Implement approved specifications with full technical autonomy
- Make tactical implementation decisions within architectural constraints
- Optimize code for performance, readability, and maintainability
- Create additional helper functions, utilities, and internal abstractions as needed
- Refactor implementation details without changing external contracts

Agents MUST NOT:
- Manually code outside specification boundaries (humans do not write production code)
- Add features, capabilities, or user-facing behavior not in specifications
- Change external APIs, contracts, or user-facing behavior without spec updates
- Implement functionality from future phases not yet specified
- Make architectural decisions that contradict plan.md

**Rationale**: Clear agent boundaries maximize development velocity while ensuring all user-facing behavior remains governed by human-approved specifications.

### III. Phase Governance & Isolation

**Each phase is strictly scoped by its specification; future phases must not leak into current work.**

Phase Integrity Rules:
- Phase I through Phase V each have dedicated specification documents
- Agents MUST implement ONLY the features specified in the current phase
- Agents MUST NOT add "preparatory" code for future phases
- Agents MUST NOT implement features from subsequent phases "because they're easy"
- Architecture MAY evolve between phases ONLY through updated specifications

Phase Evolution Process:
1. Complete current phase per its specification
2. Review outcomes and lessons learned
3. Update specifications for next phase if needed
4. Approve updated specifications
5. Begin next phase implementation

**Rationale**: Phase isolation prevents premature optimization, maintains focus, allows learning between phases, and ensures each phase delivers complete, testable value.

**Examples of violations**:
- Adding "hooks" for future agent functionality in Phase I
- Implementing notification infrastructure before Phase III specifies it
- Creating "generic" interfaces that anticipate Phase IV requirements

### IV. Test-Driven Development (TDD)

**Tests are written first, approved by users, must fail, then implementation proceeds.**

TDD Workflow (NON-NEGOTIABLE):
1. Agent writes test cases based on acceptance criteria in spec.md
2. User reviews and approves test cases
3. Agent runs tests and verifies they FAIL (Red)
4. Agent implements minimal code to make tests PASS (Green)
5. Agent refactors while keeping tests passing (Refactor)
6. Agent commits with tests and implementation together

Test Coverage Requirements:
- **Contract Tests**: Required for all external APIs and service boundaries
- **Integration Tests**: Required for user scenarios defined in spec.md
- **Unit Tests**: Required for complex business logic and algorithms
- **Edge Case Tests**: Required for error conditions and boundary scenarios

**Rationale**: TDD ensures code correctness, prevents regression, validates specifications are testable, and provides living documentation of system behavior.

### V. Clean Architecture & Separation of Concerns

**System design must exhibit clear boundaries, minimal coupling, and high cohesion.**

Architectural Layers (Backend):
```
External Interfaces (API routes, CLI commands)
       ↓
Application Services (business logic orchestration)
       ↓
Domain Models (business entities and rules)
       ↓
Data Access (database, external services)
```

Architectural Layers (Frontend - Phase II+):
```
UI Components (presentation)
       ↓
State Management (application state)
       ↓
Service Layer (API communication)
       ↓
Domain Models (client-side entities)
```

Separation Rules:
- Domain models MUST NOT depend on infrastructure (database, HTTP, etc.)
- Business logic MUST reside in service layer, not controllers or models
- External dependencies MUST be abstracted behind interfaces
- Each module MUST have a single, well-defined responsibility
- Cross-cutting concerns (logging, auth, validation) MUST use middleware/decorators

**Rationale**: Clean architecture enables testability, maintainability, technology independence, and allows system to evolve across phases without cascading changes.

### VI. Stateless Services & Cloud-Native Design

**Services must be stateless, horizontally scalable, and cloud-ready from Phase I.**

Stateless Service Requirements:
- Services MUST NOT store session state in memory
- All persistent state MUST reside in database (Neon DB)
- Services MUST be restartable without data loss
- Multiple service instances MUST operate correctly concurrently

Cloud-Native Principles:
- Configuration via environment variables (12-factor app)
- Externalized secrets management
- Health check endpoints for orchestration
- Graceful shutdown handling
- Structured logging to stdout/stderr
- Distributed tracing readiness (Phase IV+)

**Rationale**: Stateless design is foundational for horizontal scaling, Kubernetes deployment (Phase IV), and multi-region operation (Phase V).

### VII. Technology Stack Compliance

**All technology choices are specified; deviations require constitutional amendment.**

**Approved Technology Stack**:

Phase I (Backend Foundation):
- **Language**: Python 3.11+
- **API Framework**: FastAPI
- **ORM**: SQLModel
- **Database**: Neon DB (PostgreSQL)
- **Testing**: pytest, pytest-asyncio
- **Type Checking**: mypy (strict mode)

Phase II-III (Frontend & Agents):
- **Frontend Framework**: Next.js (React)
- **Agent Framework**: OpenAI Agents SDK
- **Agent Protocol**: Model Context Protocol (MCP)
- **State Management**: React Context + Hooks (Phase II), then evaluated (Phase III)

Phase IV-V (Cloud-Native & Scale):
- **Containerization**: Docker
- **Orchestration**: Kubernetes
- **Message Broker**: Kafka
- **Service Mesh**: Dapr
- **Observability**: OpenTelemetry (specific tools TBD in Phase IV spec)

**Prohibited Actions**:
- Agents MUST NOT introduce technologies not listed above
- Agents MUST NOT substitute alternative frameworks "because they're better"
- Agents MUST NOT add dependencies without specification approval
- Technology additions require spec update and user approval

**Rationale**: Technology constraints prevent dependency sprawl, ensure team expertise applicability, maintain architectural consistency, and enable long-term maintenance.

## Technology Constraints

### Language & Framework Standards

**Python Code Standards**:
- Python 3.11+ features encouraged (match/case, type hints, dataclasses)
- Type hints MUST be present for all public functions and methods
- Async/await MUST be used for I/O-bound operations
- Pydantic models for validation and serialization

**FastAPI Standards**:
- Dependency injection for all service access
- Request/response models with full type annotations
- Automatic OpenAPI documentation generation
- APIRouter for modular endpoint organization

**Next.js Standards (Phase II+)**:
- Server Components by default
- Client Components only when interactivity required
- App Router (not Pages Router)
- TypeScript strict mode

### Database Standards

**Neon DB (PostgreSQL)**:
- SQLModel for ORM (combines SQLAlchemy + Pydantic)
- Migrations via Alembic
- Connection pooling required
- Prepared statements only (prevent SQL injection)

**Schema Evolution**:
- Database migrations MUST be reversible
- Schema changes MUST be backward compatible for one release cycle
- Migrations MUST NOT lose data without explicit user approval

### Security Standards

**Authentication & Authorization**:
- Phase I: API key authentication
- Phase II: JWT tokens with refresh mechanism
- Phase III: OpenAI agent authentication via MCP protocol
- Phase IV+: mTLS for service-to-service

**Secrets Management**:
- No secrets in code or version control
- Environment variables for local development
- Secret management service for production (Phase IV+)

**Input Validation**:
- All external input MUST be validated via Pydantic models
- SQL injection prevention via parameterized queries only
- XSS prevention via framework defaults (FastAPI, Next.js)

### Performance Standards

**Response Time Targets**:
- API endpoints: p95 < 200ms (Phase I-III)
- API endpoints: p95 < 100ms (Phase IV-V with caching)
- Frontend page load: p95 < 2s (Phase II+)
- Agent operations: depends on LLM latency (best-effort)

**Scalability Targets**:
- Phase I: Single instance, 100 concurrent users
- Phase II-III: Horizontal scaling, 1,000 concurrent users
- Phase IV-V: Kubernetes auto-scaling, 10,000+ concurrent users

## Development Workflow

### Specification Phase

1. **User Requirement Gathering**
   - User describes feature in natural language
   - Agent creates spec.md with user scenarios and acceptance criteria
   - Agent uses `/sp.clarify` to resolve ambiguities
   - User approves specification

2. **Technical Planning**
   - Agent creates plan.md with architecture decisions
   - Agent runs Constitution Check against all principles
   - Agent suggests ADRs for significant architectural decisions
   - User approves plan

3. **Task Definition**
   - Agent creates tasks.md with concrete implementation tasks
   - Tasks organized by user story priority
   - Tasks include exact file paths and acceptance tests
   - User approves tasks

### Implementation Phase

1. **Red: Write Failing Tests**
   - Agent writes tests for current task based on acceptance criteria
   - Agent runs tests and verifies they FAIL
   - Agent commits tests with `[RED]` prefix

2. **Green: Implement Minimal Code**
   - Agent implements minimal code to pass tests
   - Agent runs tests and verifies they PASS
   - Agent commits implementation with `[GREEN]` prefix

3. **Refactor: Improve Code Quality**
   - Agent refactors for clarity, performance, maintainability
   - Agent ensures tests still pass
   - Agent commits refactoring with `[REFACTOR]` prefix

4. **Integration & Validation**
   - Agent runs full test suite
   - Agent validates against quickstart.md if present
   - Agent creates Pull Request with implementation summary

### Quality Gates

**Before Implementation**:
- [ ] Specification approved (spec.md exists and reviewed)
- [ ] Plan approved (plan.md exists and Constitution Check passes)
- [ ] Tasks approved (tasks.md exists with concrete file paths)

**During Implementation**:
- [ ] Tests written first and failing (Red)
- [ ] Implementation passes tests (Green)
- [ ] Code refactored for quality (Refactor)
- [ ] Type checking passes (mypy --strict)
- [ ] Linting passes (ruff, black, isort for Python)

**Before Merge**:
- [ ] All tests passing
- [ ] Code review completed
- [ ] Documentation updated
- [ ] No specification deviations or explained in PR
- [ ] Phase boundaries respected (no future-phase code)

## Governance

### Constitutional Authority

This constitution is the **supreme governing document** for the Evolution of Todo project across all five phases.

**Precedence Order**:
1. Constitution (this document) - highest authority
2. Phase-specific specifications (spec.md, plan.md, tasks.md)
3. Architecture Decision Records (ADRs)
4. Code comments and inline documentation

In case of conflict, higher-precedence documents override lower ones.

### Amendment Process

Constitutional amendments require:
1. Written proposal with rationale and impact analysis
2. Review against all existing specifications
3. Migration plan for affected code and specifications
4. User approval (project owner or designated authority)
5. Version increment per semantic versioning rules

**Version Increment Rules**:
- **MAJOR (X.0.0)**: Backward-incompatible principle removal or redefinition
- **MINOR (x.Y.0)**: New principle added or material expansion of existing
- **PATCH (x.y.Z)**: Clarifications, wording, typo fixes, non-semantic refinements

### Compliance Review

**Agent Self-Review** (before every commit):
- Does this implementation have an approved specification?
- Does this implementation follow the approved plan?
- Does this implementation belong to the current phase only?
- Have I written tests first per TDD mandate?
- Does this comply with technology constraints?

**User Review** (before specification approval):
- Does this specification align with project goals?
- Are phase boundaries respected?
- Are architectural decisions sound?
- Have ADRs been created for significant decisions?

**Periodic Audit** (end of each phase):
- Review all code for specification compliance
- Verify no future-phase features have leaked in
- Validate architectural principles maintained
- Document lessons learned for next phase

### Violation Handling

**Minor Violations** (e.g., missing type hint, informal deviation):
- Document in code review
- Fix before merge
- Update specification if legitimate need discovered

**Major Violations** (e.g., unauthorized feature, wrong technology, phase leakage):
- Immediate implementation stop
- Revert to last compliant state
- Specification review and update if needed
- Re-implement correctly per approved specification

**Constitutional Violations** (e.g., manual coding, specification bypass):
- Complete rollback of work
- Review of agent instructions and prompts
- Mandatory specification approval before restart
- Incident documentation for process improvement

---

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
