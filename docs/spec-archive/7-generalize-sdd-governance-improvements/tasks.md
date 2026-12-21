# Implementation Plan: `Generalize recent SDD governance improvements from production use`

## Overview

This plan applies the genericized process improvements in two implementation waves after Independent Spec Review
authorization. The first wave updates high-confidence execution/workflow/task surfaces. The second wave selectively
updates review/source/document/template surfaces without importing adopter-specific policy.

## Task Dependency Graph

```json
{
  "waves": [
    { "wave": 1, "tasks": [1] },
    { "wave": 2, "tasks": [2] },
    { "wave": 3, "tasks": [3] }
  ]
}
```

Task 1 is the implementation-authorization gate. Task 2 and Task 3 are intentionally separated by responsibility, not
by file count. Task 3 depends on Task 2 only so the final genericization pass can reconcile wording against the
concrete high-confidence updates already applied.

## Tasks

- [x] 1. IMPLEMENTATION-AUTHORIZATION GATE
  - Outcome: Independent Spec Review PASS by a party other than the authoring agent, explicitly authorizing
    implementation at a recorded revision.
  - Validation: record the independent review link, revision, and outcome; resolve all BLOCKING findings. Supplemental
    automated review does not satisfy this gate.
  - Update this checkbox and the authorization delivery checkpoint together when the actual approval is recorded. Do
    not self-complete the gate or start implementation while it is unchecked.

- [x] 2. Apply high-confidence generic workflow/execution improvements — traces to: Requirements 1, 2, 3, 4, 5
  - Depends on: Task 1.
  - Outcome: update execution efficiency, task prompts, test validation cadence, SDD lifecycle/task state, and Bugfix
    workflow guidance using generic language and existing ownership boundaries.
  - Validation: focused Markdown/cross-reference inspection for the changed files; verify no project-specific
    commands/IDs/domain policy were introduced.
  - [x] 2.1 Update `.kiro/steering/execution-efficiency.md` with durable progress/resumption, parent responsibility,
    stall/retry boundaries, focused delegated validation, and expensive-check preservation guidance.
  - [x] 2.2 Update `.kiro/steering/task-prompt.md` and `templates/kiro-task-prompt.md` with explicit validation scope,
    targeted lookup, bounded guidance-load preflight, and deterministic-check preference.
  - [x] 2.3 Update `.kiro/steering/test-development.md` with slice/parent/final/correction validation cadence and
    revision-truthful evidence reuse.
  - [x] 2.4 Update `.kiro/steering/sdd-workflow.md` and `.kiro/specs/_templates/tasks.md` with lifecycle-checkbox
    synchronization, explicit external gates, publication semantics, automated-review state handling, and
    final-delivery boundaries.
  - [x] 2.5 Update `.kiro/specs/_templates/bugfix.md` so workflow kind remains Bugfix for defect correction while
    review tier/Spec kind carries rigor; strengthen numbered behavior/reproduction guidance.

- [x] 3. Selectively genericize review/source/document/template improvements — traces to: Requirement 6
  - Depends on: Task 2.
  - Outcome: add only broadly reusable convergence/evidence/scale/documentation/template clarifications while keeping
    generic policy compact and adopter-neutral.
  - Validation: inspect the combined diff for duplicated policy, project-specific leakage, and ownership drift; run
    applicable Markdown/config checks with provisioned tools if available.
  - [x] 3.1 Update `.kiro/steering/review.md` with concise no-equivalent-reverification, applicability-scoped
    data-model checks, and reproducibility review checklist.
  - [x] 3.2 Update `.kiro/steering/source-development.md` with generic scale/performance checklist,
    measure-before-optimize ordering, cohesive ownership principles, and over-engineering guardrails.
  - [x] 3.3 Update `.kiro/steering/documentation-policy.md` with explicit living-doc versus Issue-specific
    Spec-history treatment and rationale/chronology separation.
  - [x] 3.4 Update `.kiro/specs/_templates/design.md` and `.kiro/specs/_templates/requirements.md` only where concise
    generic wording is needed to consume the updated steering; preserve native-compatible structure.

## Notes

### Progress and resumption

| Task / child | Verified result and evidence | Remaining work / next action |
| --- | --- | --- |
| Spec | Published in [#8](https://github.com/kunitaya/kiro-sdd-template/pull/8) at `1db0945`. | Preserve the approved scope. |
| 1 | [Independent Spec Review](https://github.com/kunitaya/kiro-sdd-template/pull/8#issuecomment-7900075846) authorized reconciliation. | Reconciled after approval. |
| 2 | Checked the seven execution, test, workflow and prompt files against Requirements 1–5. | Integrated. |
| 3 | Checked the five review, source, documentation and design inputs against Requirement 6. | Integrated. |

The requirements and design reviews both passed at `1db0945d9a8fa94c2aa38cd2527a644cb1824c30`. The independent review
covers the specification. Its authorization applies from that decision onward.

PR #9 supplied an earlier proposal at `67f074947ed7810859b732d6f45e41f079429934`. The operator requested consolidation
in #8, which proceeded after independent authorization. This change reuses the published work under the recovery
guidance in
`#spec-task-execution`. The checkboxes record verified outcomes. Native task starts and hook activity for the earlier
proposal are unverified.

The reconciliation wraps long lines and quotes manual steering descriptions. It clarifies when the parent integrates
delegated work, who explains the risk behind a broad validation request, when to request supplemental reviews and when
to measure existing behavior.

The operator authorized GitHub-based delivery for #8 only, conditional on an independent final PASS. Local Git and gh
could not reach GitHub. This exception permits an archive commit, the Ready transition and a completion commit with
revision and content checks. The local helper and Git hooks do not run through this path. Merge stays with the
operator.

### Validation scope

| Level | Sufficient evidence |
| --- | --- |
| Child / execution slice | Focused Markdown/content/cross-reference inspection for the changed steering/template surface. |
| Parent integration | Check ownership consistency, no duplicated policy, no adopter-specific leakage, and reference integrity across all changed generic files. |
| Final Spec / Issue | Applicable repository Markdown/config checks plus final diff inspection; no adopting-project runtime suite is required for documentation-only behavior. |

### Automated validation

The Spec graph parses as JSON. Its three top-level tasks match the declared waves. All 30 design references resolve to
acceptance criteria. Checked Markdown structure and line lengths against the repository configuration. The Markdown
lint CLI and Kiro native diagnostics were unavailable in the reviewing session. Neither is recorded as passing.

At `9cba42e3b9ccdd01882d5f91cb392bbc845db6e2`, the GitHub comparison against `bc498bf` showed the three Spec files and
exactly the twelve intended reusable files. The connector returned the expected contents for all 15 files. The PR
description and published branch were verified.

In-memory JavaScript checks over those files parsed both JSON graphs, matched their top-level task IDs, resolved the
design references, verified the seven steering routes, checked review and delivery marker counts and scanned the
reusable files for adopter-specific terms. Markdown checks covered wrapping outside tables and code, headings, fences,
whitespace and file endings. These checks passed. They cover a subset of Markdown lint rules. No application tests
apply.

No configured supplemental reviewer, completed review, commit status or Actions run was visible for the implementation
when checked. Supplemental review remains unconfirmed.

### Delivery checkpoints

- Owning Issue: `#7`
- Draft PR: [#8](https://github.com/kunitaya/kiro-sdd-template/pull/8)
- Task completion / validation evidence and remaining gates: see the progress record and checkpoints below.

#### Inter-phase reviews

- [x] Complete the applicable Requirements review and record revision/outcome.
- [x] Complete the applicable Design / Invariant review and record revision/outcome.

#### Spec publication and independent approval

- [x] Complete the workflow's required artifact set and native metadata.
- [x] Validate Spec format, references, task/graph consistency, and applicable Markdown/config checks.
- [x] Commit/push the Spec on the dedicated branch and create/update the same Draft PR.
- [x] Request/handle configured supplemental automated review truthfully, including unavailable/quota states.
- [x] Obtain Independent Spec Review implementation authorization; record revision/outcome and check Task 1 in the
  same action.

#### Implementation and validation

- [x] Complete authorized implementation tasks with sufficient evidence.
- [x] Complete applicable final validation and record the revision, method, results and unavailable checks.
- [x] Commit/push implementation on the same branch, update the same Draft PR, and complete required supplemental
  review handling.

#### Independent review and final delivery

- [x] Independent Code / Requirements Review PASS. <!-- final-review -->
- [x] Finalize reviewed Spec delivery under the operator-approved exception for #8. <!-- finalize-spec -->

Merge remains an operator/human action unless explicitly delegated.

Delivery completed after independent review at `fa6cf2467858ed84ee5ae05a333ef3557c5635cc`: https://github.com/kunitaya/kiro-sdd-template/pull/8#issuecomment-7900164772
