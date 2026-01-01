<!--
================================================================================
SYNC IMPACT REPORT
================================================================================
Version change: N/A → 1.0.0 (initial creation)
Modified principles: N/A (all new)
Added sections: Evaluation Criteria, Execution Lifecycle, Governance
Removed sections: None
Templates requiring updates:
  - plan-template.md: ✅ Compatible (Constitution Check section uses dynamic gates)
  - spec-template.md: ✅ Compatible (User Stories/Requirements sections align)
  - tasks-template.md: ✅ Compatible (Phase structure matches Execution Lifecycle)
  - phr-template.prompt.md: ✅ Compatible (PHR routing rules follow constitution)
================================================================================
-->

# Hactodo App Constitution

## Core Principles

### I. Specification is the Source of Truth

No code may exist without an approved specification. Specs override assumptions, preferences, and shortcuts. All features must have: Description, Acceptance criteria, Edge cases, Error conditions.

### II. Agents, Not Prompts

All meaningful work must be executed by agents or sub-agents. Skills are reusable intelligence units, not one-off instructions. Skills must be: Deterministic, Portable, Atomic. Skills must never contain project-specific hardcoding unless explicitly scoped to Phase 1.

### III. Quality Gates Over Speed

Failing QA is a hard stop. Partial correctness is considered failure. The QA Agent must enforce: Test execution and coverage validation, Requirement-to-implementation traceability, Code quality audits, Phase-1 constraint compliance. Any FAIL = stop execution. Conditional = must be resolved. PASS = proceed.

### IV. Deterministic Behavior

Same input → same output. No randomness, no hidden state. CLI commands must be: Explicit, Predictable, Documented.

### V. Phase 1 Scope (Hard Boundaries)

**Allowed:**
- CLI-based interaction only
- In-memory data storage
- Python standard library
- CRUD operations for todos
- Clear error handling
- Structured command syntax
- Automated tests

**Prohibited:**
- Databases (SQL / NoSQL)
- File persistence (JSON, CSV, TXT, etc.)
- Web frameworks (FastAPI, Flask, Django)
- UI / Frontend
- External APIs
- Background services
- Network calls
- Global mutable state without control

Violation of any prohibited rule = automatic failure.

### VI. Error Handling Principles

Errors must be: Clear, Actionable, User-friendly. Silent failures are forbidden. Stack traces must not be exposed to end users.

## Evaluation Criteria

This spec will be evaluated on:

- Agent design clarity
- Skill reusability
- Spec completeness
- QA rigor
- Constraint discipline
- Architectural cleanliness
- Professional documentation

## Execution Lifecycle (Enforced Order)

1. Constitution
2. Specification
3. Planning
4. Execution
5. QA Validation
6. Closure / Documentation

Skipping steps is strictly forbidden.

## Governance

This Constitution defines the non-negotiable laws, constraints, and quality standards. All agents, sub-agents, skills, specifications, and implementations MUST comply with this Constitution.

**Amendment Procedure:**
- Constitution supersedes all other practices
- Amendments require documentation, approval, and migration plan
- All PRs/reviews must verify compliance

**Versioning Policy:**
- MAJOR: Backward incompatible governance/principle removals or redefinitions
- MINOR: New principle/section added or materially expanded guidance
- PATCH: Clarifications, wording, typo fixes, non-semantic refinements

**Compliance Review:**
- Complexity must be justified in Complexity Tracking tables
- Use plan-template.md for Constitution Check gates
- All feature work must reference applicable principles

**Guidance:**
- Use `.specify/templates/spec-template.md` for feature specifications
- Use `.specify/templates/plan-template.md` for implementation planning
- Use `.specify/templates/tasks-template.md` for task breakdown
- Refer to `.specify/memory/constitution.md` for all principle clarifications

**Final Law:** If it is not specified, it does not exist. If it is not tested, it is broken. If it violates Phase-1 constraints, it is rejected.

**Version**: 1.0.0 | **Ratified**: 2025-12-31 | **Last Amended**: 2025-12-31
