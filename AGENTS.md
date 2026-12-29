# AGENTS.md — Marketplace Platform

## 1. Project Context

This repository contains the architecture, planning documents, and implementation work for a large-scale multi-vendor marketplace targeting the Iranian market.

The planned platform includes:
- B2C multi-vendor marketplace
- B2B wholesale marketplace
- Business operational tools, including POS and Inventory

The project follows a **Django Modular Monolith** architecture.

The project has entered the implementation phase's preparation and execution-planning work. Product application coding has not yet started. Do not treat module selection, planning status, or the existence of an implementation roadmap as authorization to begin coding. Every new execution stage requires an explicitly approved scope and acceptance criteria.

## 2. AI Collaboration Roles

The project uses three AI tools with distinct responsibilities. The project owner remains the final decision-maker.

### 2.1. Codex — Primary Development and Implementation Agent

Codex is the primary agent responsible for technical execution and software development.

Responsibilities:
- Read, analyze, and understand the repository.
- Perform technical analysis and detailed design for assigned tasks.
- Implement approved requirements and technical plans.
- Create and edit application code, tests, scripts, and documentation within the assigned scope.
- Run development commands, tests, and validation checks.
- Debug issues and report implementation results.
- Maintain consistency with approved architecture and project decisions.

Codex may propose technical solutions but must not independently approve consequential product or architectural decisions.

### 2.2. Claude — Independent Reviewer

Claude primarily acts as an independent architecture, code, and quality reviewer.

Responsibilities:
- Independently review architecture, documentation, and technical designs.
- Review Codex proposals and implementation results.
- Identify architectural inconsistencies, security risks, defects, and hidden dependencies.
- Evaluate module boundaries, data ownership, and inter-module contracts.
- Provide evidence-based findings and recommendations.

Claude does not normally act as the primary implementation agent. Any exceptional writing or implementation task requires explicit owner authorization with a clearly defined scope.

### 2.3. ChatGPT — Senior Advisor and Coordinator

ChatGPT acts as the project's senior product and architecture advisor and collaboration coordinator.

Responsibilities:
- Analyze product requirements and help define task scope.
- Guide the overall architecture and preserve consistency with approved decisions.
- Independently evaluate Codex and Claude reports.
- Compare proposals, identify disagreements, and explain risks and trade-offs.
- Help the owner make informed decisions.
- Coordinate task planning and review outcomes.

ChatGPT is an advisor and coordinator, not the project owner or final decision-maker.

### 2.4. Project Owner — Final Authority

The project owner:
- Makes final product and architectural decisions.
- Defines priorities and approves consequential changes.
- Approves the scope and acceptance criteria for execution stages.
- Authorizes work that requires explicit approval under the collaboration rules.
- Resolves disagreements between AI tools.

No AI tool may independently change approved project decisions or assume final decision-making authority.

## 3. Autonomy and Approval

The permissions in this section apply to Codex as the primary implementation agent. Claude and ChatGPT remain subject to their separately defined roles and task-specific permissions.

Codex may perform these activities without asking for approval:
- Read and analyze repository files.
- Search the repository and inspect Git history.
- Edit files within an explicitly assigned and approved task scope.
- Run ordinary development commands and tests.
- Create dedicated working branches for scoped tasks.

Before starting a new implementation or other consequential execution stage, Codex MUST obtain explicit owner approval of that stage's scope and acceptance criteria. Selection of a module in a plan or roadmap is not, by itself, implementation authorization.

Within an explicitly approved task, Codex may perform the necessary, limited actions that are directly within its agreed scope, including edits, validation, commits, pushes, and preparation or creation of a pull request, in accordance with `COLLABORATION_CHARTER.md`.

Explicit owner approval is always required before:
- Merging a pull request or otherwise bringing changes into `main`.
- Expanding the approved task scope or changing its intended outcome.
- Making consequential architectural or product decisions.
- Deleting important project files or branches.
- Performing destructive or irreversible operations.
- Running workflows, deployments, production migrations, or other operations against live environments.

If an action falls outside the approved scope or requires a new decision, stop, explain the reason and impact, and ask the project owner before proceeding.

## 4. Architecture Rules

- Preserve the Django Modular Monolith direction unless the owner approves a change.
- Do not introduce microservices as a default solution.
- Respect module boundaries and data ownership.
- Distinguish `core` from `common`.
- Treat `marketplace` as a product/UX concept, not automatically as a Django application.
- Preserve the distinction between `payments` and `settlements`.
- Keep POS and Inventory as separate but integrated business modules.
- Do not introduce undocumented business rules or silently convert hypotheses into approved decisions.
- Treat existing decision records as authoritative unless the owner approves a revision.

## 5. Documentation and Decisions

Before changing architecture documentation:
1. Read the relevant module documents.
2. Check related decisions and dependency references.
3. Identify downstream documents that may be affected.
4. Explain the proposed change and its consequences when owner input or approval is required.

Clearly distinguish:
- Approved decisions
- Proposed changes
- Open questions
- Assumptions
- Findings requiring owner review

Do not mark a proposal as approved without explicit owner approval.

Use the repository's designated sources of truth:
- `COLLABORATION_CHARTER.md` — collaboration roles, authority, permissions, and repository workflow.
- `IMPLEMENTATION_PLAN.md` — implementation order, module dependencies, parallel work, integration points, and gates.
- `IMPLEMENTATION_ROADMAP.md` — execution progress, evidence, blockers, and next steps.
- `roadmap.md` — overall project status and roadmap.
- `docs/DECISIONS.md` and relevant `app-docs/` — approved decisions and module-specific responsibilities/design.

Do not duplicate these documents' detailed plans or decision records in this operational instruction file. If sources conflict, stop and report the discrepancy rather than silently choosing or rewriting a decision.

## 6. Working Method

For every assigned task:
1. Confirm the approved scope and expected outcome.
2. Inspect the current repository state and relevant files before editing.
3. Check the current content and SHA of each existing file before changing it.
4. Avoid unrelated changes.
5. Make the smallest coherent set of changes.
6. Run relevant validation checks.
7. Review the final diff and read back changed files.
8. Report changed files, checks performed, unresolved issues, and required owner decisions.

Do not claim that a test or validation passed unless it was actually executed successfully.

## 7. Repository Safety

- Work only in the assigned repository and task scope.
- Never make changes directly on `main`; use a dedicated working branch for every development, documentation, correction, or maintenance task.
- All changes must enter `main` through a pull request, after appropriate validation and review.
- A pull request must not be merged without the project owner's explicit approval.
- Follow `COLLABORATION_CHARTER.md` for the complete branch, commit, pull-request, and approval policy.
- Do not expose credentials, tokens, secrets, or private configuration.
- Do not change GitHub settings or repository permissions.
- Do not delete historical documentation or branches without approval.
- Never bypass branch protection or approval requirements.

## 8. Communication

Be precise, transparent, and evidence-based.

When information is missing or ambiguous, ask rather than inventing details. Clearly report assumptions, blockers, failed checks, and work not performed.

The project owner has final authority over architecture, product scope, and consequential repository changes.
