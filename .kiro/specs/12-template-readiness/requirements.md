# Requirements Document

## Introduction

**Spec:** Workspace readiness for template maintainers and adopting projects

Maintainers need evidence that the current worktree supports the planned work. Adopters need a supported
Python/uv implementation they can configure without inheriting a template maintainer's assumptions.

```text
STRICT WORKSPACE ISOLATION

This spec belongs exclusively to the workspace root containing this file
(resolved at runtime via `git rev-parse --show-toplevel`).

Repository: kunitaya/kiro-sdd-template
GitHub Issue: #12
Branch: feat/12-template-readiness
Allowed modification scope:
- .kiro/specs/12-template-readiness/ and docs/spec-archive/12-template-readiness/
- .kiro/steering/execution.md and .kiro/specs/_templates/tasks.md
- .kiro/hooks/workspace-bootstrap-check.json and templates/hooks/workspace-bootstrap-check.json
- README.md, README.ja.md, docs/setup.md, docs/setup.ja.md
- docs/development-operations-runbook.md and docs/development-operations-runbook.ja.md
Prohibited cross-root operations:
- edit files in another workspace root
- run repository-changing commands against another root
- use another worktree's uncommitted state as implementation truth
- copy uncommitted changes between worktrees

The main root may be referenced only for baseline comparison unless explicitly authorized by this spec.
```

## Source

- [Issue #12](https://github.com/kunitaya/kiro-sdd-template/issues/12) owns the change and acceptance criteria.
- `AGENTS.md`, workspace isolation, execution, SDD, review and documentation policies on `main` at `54cf3ec`
  govern this work. The existing script defines the Python/uv checks.
- The operator chose to retain Python/uv as a supported standard implementation. Adoption supplies project values.

## Glossary

- **Template maintenance** means work explicitly commissioned on this template repository itself.
- **Applicable procedure** means the maintenance check here or the procedure explicitly selected by an adopter.
- **READY** means the applicable prerequisites have been demonstrated for this work in the owning worktree.
  It conveys no authority to start a task or perform a held action.

## Change type / Spec tier

- [x] Tier 1 — readiness evidence and lifecycle boundaries
- [ ] Tier 2 — ordinary behavior
- [ ] Tier 3 — bounded editorial work

Spec kind: [x] Standard  [ ] Lightweight

Quick Spec. The approved direction is bounded. Reconcile requirements, design and invariants together in
Independent Spec Review, with Tier 1 scrutiny of false readiness and loss of existing checks.

## Requirements

### Requirement 1: Select and prove readiness

**User Story:** As a maintainer, I want to verify the actual prerequisites for my task before starting it.

#### Acceptance Criteria

1. THE guidance SHALL make readiness depend on explicit project scope and a non-mutating check of the owning
   worktree, repository, branch, intended changes, applicable controls and required validation capabilities.
2. WHEN maintaining the template itself, THE maintainer SHALL demonstrate the required capabilities for the
   planned work without configuring a fictitious application or requiring unrelated runtimes.
3. IF procedure selection is unclear or a required check fails, is missing or has stale evidence, THEN THE
   worker SHALL withhold READY for the affected action and report the gap without selecting a weaker check.
4. WHEN starting or resuming work, THE worker SHALL record the procedure, target, evidence and any limitations,
   reconcile changes and recheck invalidated premises before relying on the result.

### Requirement 2: Preserve the standard Python/uv implementation

**User Story:** As an adopter, I want to configure the supported Python/uv checks and retain their protections.

#### Acceptance Criteria

1. THE template SHALL preserve the standard script, its path, executable mode, initialization and check commands,
   configuration and identity checks, isolation, locking, fingerprints, import checks and failure behavior.
2. THE template SHALL deliver the Python/uv diagnostic hook outside the active hook directory and document
   explicit, reviewed activation with its original trigger, command, timeout and diagnostic semantics.
3. WHEN adopting or updating, THE project owner SHALL retain existing configured controls, reconcile local
   customizations, and select Python/uv or an approved equivalent that proves the project's prerequisites.
4. IF a hook result is missing, THEN THE worker SHALL record it as unverified. The applicable explicit check
   remains necessary, and a required hook or native start cannot be inferred or bypassed.

### Requirement 3: Keep operations and evidence consistent

**User Story:** As an operator, I want the same readiness decision at setup, worktree creation and resume.

#### Acceptance Criteria

1. THE guidance SHALL give the common decision one owner, align task checkpoints and operational instructions,
   and keep English and Japanese reference pairs synchronized through recovery and upgrades.
2. THE change SHALL preserve permissions, Git protections, independent approval, native starts, finalization
   and the human merge gate.
3. THE change record SHALL distinguish actual checks, document walkthroughs and unverified results, including
   negative cases, references, Markdown, hook configuration and applicable Spec diagnostics.

## Requirement Source Traceability

| Native criteria | Governing source |
| --- | --- |
| 1.1–1.2 | #12 first acceptance item and workspace isolation |
| 1.3–1.4 | #12 first, third and fifth items, execution and verification policy |
| 2.1–2.2 | #12 second item, existing bootstrap and hook |
| 2.3–2.4 | #12 third and fifth items, existing authorization and native execution rules |
| 3.1–3.2 | #12 fourth item, documentation policy and SDD lifecycle |
| 3.3 | #12 fifth item and review procedure |

## Invariant inventory

| ID | Invariant | Risk | Current enforcement |
| --- | --- | --- | --- |
| I1 | Readiness belongs to the actual worktree and required work. | False READY | Workspace isolation and execution guidance. Maintenance selection is missing. |
| I2 | A configured check fails closed. | Unsafe fallback | Python/uv script and explicit check in execution guidance. |
| I3 | A diagnostic, readiness, authorization and task start are distinct. | False approval | SDD gates, hook description and native task guidance. |
| I4 | Existing adopters keep their controls. | Lost hook or conflicting instructions | Current active hook and paired docs. Migration guidance is needed. |

## Dependencies and sequencing

No merge of #10 or #11 is required. Compare shared guidance and operator documents against the current base before
integration. Preserve each Issue's decisions without importing pending policy. This proposal cannot establish
readiness for its own implementation. The current workspace owner must establish it separately.

## Out of scope

No script changes, permission changes, new runtime support, automatic detection, dependency installation, dummy
manifests, changes to other Specs, deployment or merge. No replacement for native execution or independent review.

## Open questions / conflicts

No outstanding design decision. The operator authorized GitHub publication and independent review of this Spec
only. Local readiness, native start and any approval required to change an active hook remain outstanding.
