# Requirements Document

## Introduction

**Spec:** Portable decisions in agent-assisted development

A new worker should be able to choose the next permitted action from the current brief, repository and evidence.
The same decision should survive a change of host, assignee or review arrangement.

```text
STRICT WORKSPACE ISOLATION

This spec belongs exclusively to the workspace root containing this file
(resolved at runtime via `git rev-parse --show-toplevel`).

Repository: kunitaya/kiro-sdd-template
GitHub Issue: #10
Branch: feat/10-portable-agent-decisions
Allowed modification scope:
- .kiro/specs/10-portable-agent-decisions/ and docs/spec-archive/10-portable-agent-decisions/
- scripts/finalize_spec.py and tests/test_finalize_spec.py for the review order correction
- AGENTS.md and the eight .kiro/steering/ files identified in design.md
- templates/kiro-task-prompt.md, .kiro/specs/_templates/tasks.md and .kiro/specs/README.md
- docs/setup.md, docs/setup.ja.md, docs/development-operations-runbook.md,
  docs/development-operations-runbook.ja.md and docs/agent-decision-cases.md
Prohibited cross-root operations:
- edit files in another workspace root
- run repository-changing commands against another root
- use another worktree's uncommitted state as implementation truth
- copy uncommitted changes between worktrees

The main root may be referenced only for baseline comparison unless explicitly authorized by this spec.
```

## Source

- [Issue #10](https://github.com/kunitaya/kiro-sdd-template/issues/10) defines scope and acceptance.
- The approved design applies SOLID, DRY, KISS and YAGNI to all work. Sufficiency evaluates the result.
- `AGENTS.md`, the applicable steering and `.kiro/specs/README.md` at `54cf3ec` govern this change
  subject to the operator-approved review order in #10.

## Glossary

- **Owner** means the single authoritative source for a rule, or the role accountable for a specific decision.
- **Entry point** means the instructions available to a role when it acts, including a delegated brief.
- **Evidence** means a result with a source, original revision, tested claim and conditions limiting its use.

## Change type / Spec tier

- [x] Tier 1 — authorization, lifecycle and evidence integrity
- [ ] Tier 2 — ordinary behavior
- [ ] Tier 3 — bounded editorial work

Spec kind: [x] Standard  [ ] Lightweight

Quick Spec. Scope and design choices are bounded. Independent Spec Review reconciles requirements and design
together. Apply Tier 1 depth to the affected boundaries only.

## Requirements

### Requirement 1: Proportionate decisions within authority

**User Story:** As an operator, I want agents to choose their methods while preserving my decisions and safeguards.

#### Acceptance Criteria

1. THE guidance SHALL put the human objective and success conditions first and apply SOLID, DRY, KISS and YAGNI
   across investigation, design, delegation, implementation, validation, review and documentation.
2. WHEN evaluating sufficiency, THE worker and reviewer SHALL check for both missing protection and unnecessary
   complexity, justify material trade-offs against current needs and preserve mandatory quality and safety gates.
3. WHEN a task is partly authorized, THE worker SHALL continue permitted independent work, honor explicit holds
   and prohibitions, and ask only for unresolved decisions outside existing authority.
4. WHEN planning work, THE parent SHALL choose the lightest eligible route, bound discovery by open material
   questions and begin drafting once the answers suffice. It SHALL expand only for a concrete gap or risk.

### Requirement 2: Reachable decisions and reusable evidence

**User Story:** As a delegate, I want to continue from established facts without inheriting unsupported conclusions.

#### Acceptance Criteria

1. FOR each changed rule, THE template SHALL identify one authoritative home and a route from each affected
   role, including senders, recipients, supervisors, independent reviewers and verifiers.
2. WHEN handing off work, THE sender SHALL convey the goal, acceptance scope, permissions, constraints and purpose,
   relevant guidance, target, prior evidence and limits, remaining work and stopping condition.
3. WHEN delegating or resuming, THE parent SHALL reconcile actual state with recorded progress, retain integration
   responsibility, avoid duplicated discovery and parallelize only independent work worth the coordination cost.
4. WHEN considering earlier results, THE recipient SHALL preserve their original attribution, reuse applicable
   evidence and recheck only invalidated or missing claims or explicitly required gates. It SHALL identify unknowns.

### Requirement 3: Independent, convergent review

**User Story:** As a reviewer, I want a decision that can be defended against requirements and the reviewed state.

#### Acceptance Criteria

1. THE process SHALL preserve independent Spec and final decisions, prevent self-approval, and separate judgment
   of the current gate from environment-specific verification. Missing mandatory proof SHALL block that gate.
2. WHEN reviewers disagree, THE designated decision owner SHALL decide findings against requirements, revision
   and evidence, retain the individual outcomes and escalate only unresolved choices outside that authority.
3. THE process SHALL distinguish BLOCKING, NON-BLOCKING, INVALID and genuine adjacent work, track worthwhile
   deferred fixes in an existing or authorized new Issue and finish when required criteria hold with no blocker.
4. WHEN a revision changes after PASS, THE reviewer SHALL inspect the delta, carry evidence across purely
   mechanical changes and reassess affected claims. A material change of premise SHALL reopen the relevant gate.

### Requirement 4: Portable roles and durable corrections

**User Story:** As an adopter, I want different tools and new workers to preserve decisions without prior chats.

#### Acceptance Criteria

1. THE setup guidance SHALL locate project choices for roles, tools, checks, external approvals and diagnostics.
   Optional role or workflow definitions SHALL have an equivalent handoff when absent.
2. THE process SHALL distinguish native starts and hook events from other progress records and preserve the
   required native start, authorization, independent review, delivery and human merge boundaries.
3. WHEN a failure occurs, THE maintainer SHALL separate observations from hypotheses, allow combined causes
   (misleading rule, missing rule, failed delivery), and record tool, permission or model limits separately.
4. THE guidance SHALL demonstrate a minimal correction at the owner or delivery path, update the next handoff and
   check recurrence from a fresh entry point. Incident history SHALL stay in the owning Issue or Spec.

### Requirement 5: Demonstrable behavior and safe publication

**User Story:** As a maintainer, I want to check decisions without deploying a system or disclosing private context.

#### Acceptance Criteria

1. THE template SHALL provide synthetic cases with initial instructions and evidence, expected action, failure to
   avoid and deciding rule, including an example that invalidates earlier evidence.
2. THE change record SHALL distinguish expected and observed decisions or mark unverified results for every case
   in a local-only project and one requiring separate external approval. It SHALL distinguish walkthroughs from runs.
3. THE change SHALL check references, Markdown, applicable configuration and Spec diagnostics, identify unavailable
   checks, and keep affected English and Japanese operational documentation aligned.
4. THE author SHALL inspect proposed public content including Spec, archive, PR and review records for private
   identifiers, internal links, real incidents, prompts, infrastructure details and secrets before publication.

### Requirement 6: Ready triggers review before delivery

**User Story:** As a maintainer, I want review of the published change before the Spec is archived.

#### Acceptance Criteria

1. WHEN publishing a review target, THE owner SHALL make the PR Ready before configured supplemental reviews
   and the applicable independent review. For an already-Ready PR, verify coverage of the current revision and
   request missing reviews without toggling Draft. Track each service separately.
2. THE workflow SHALL keep Spec authorization, final independent review and merge separate. After final PASS and
   required corrections, verify mechanical archival and completion before human merge. Direct Change has no archive.
3. THE finalizer SHALL require an open Ready PR on the expected branch, repository, base and revision throughout
   delivery, including preflight and recovery. Preserve branch, hook, evidence, tree and retry safeguards. Never
   change PR readiness or merge.
4. THE change SHALL reconcile the lifecycle, templates and operator instructions, and exercise success, refusal,
   interruption and repeat delivery against the actual helper. A partial review cannot complete the Issue gate.

## Requirement Source Traceability

| Native criteria | Source |
| --- | --- |
| 1.1–1.2 | Approved design and #10 Goal, Proposed change 2 |
| 1.3–1.4 | #10 Goal and behavioral cases on authority and scope, current SDD route conditions |
| 2.1–2.2 | #10 Proposed change 2 and handoff acceptance |
| 2.3–2.4 | #10 interruption and evidence cases, execution efficiency and verification policy |
| 3.1–3.4 | #10 disagreement and archive cases, review protocol and approved review responsibilities |
| 4.1–4.2 | #10 Proposed change 3 and Boundaries |
| 4.3–4.4 | #10 Proposed changes 1 and 4 and the prior-conversation case |
| 5.1–5.2 | #10 Behavioral acceptance cases and Done when |
| 5.3–5.4 | #10 Done when and Boundaries, documentation policy |
| 6.1–6.4 | #10 operator-approved correction to review order, including Direct Change and recovery |

## Invariant inventory

| ID | Invariant | Risk | Current enforcement |
| --- | --- | --- | --- |
| I1 | Authority and scope survive delegation. | Unauthorized action | AGENTS.md and execution rules. Receiver routing is incomplete. |
| I2 | Evidence and approval stay tied to their actual scope. | False completion | Verification, review and task checkpoints. Handoff fields are partial. |
| I3 | Independent gates, native starts, ordered delivery and human merge remain distinct. | Self-approval or accidental release | SDD workflow, native task guidance, Git hooks and finalizer. |
| I4 | Reusable policy stays current, portable and safe to publish. | Drift or disclosure | Documentation policy and #10. No systematic fresh-entry check yet. |
| I5 | Ready precedes review and stays distinct from merge. | Premature or blocked delivery | Current workflow and helper place Ready after archival. Requirement 6 corrects this. |

## Dependencies and sequencing

Issue #7 is complete. PR #8 merged at `54cf3ec` and supplies bounded validation, resumption, workflow selection
and delta review. PR #9 closed unmerged. Its twelve paths were reconciled against the merged guidance. No pending
dependency or second import remains. This change addresses delivery to decision makers, adjudication, correction
and behavioral checks. Spec approval is required before implementation.

## Out of scope

No new mandatory tools, agents, models, review layers, automation, deployments or service plans. No changes to
other scripts, permissions, prior archives, historical publications or other repositories. No automatic merge.

## Open questions / conflicts

No unresolved design choice. Missing capabilities must be reported at the affected step. This proposal cannot
authorize its own execution or relax a pre-existing gate.
