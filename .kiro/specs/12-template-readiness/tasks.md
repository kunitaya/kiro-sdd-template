# Implementation Plan: Workspace readiness

## Overview

Use a Standard Quick Spec with Tier 1 review. Reconcile all artifacts and affected invariants in Independent
Spec Review. This plan does not provide permission or evidence for its own execution.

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

Task 3 applies the decision established by Task 2. Keep the hook move and adoption instructions together.
Check independent document pairs in parallel where useful. Do not run across an unsatisfied external gate.

## Tasks

- [x] 1. IMPLEMENTATION-AUTHORIZATION GATE
  - Obtain Independent Spec Review of the published requirements, design, invariants and plan.
  - Record the revision, decision and link. Resolve blockers. Update this checkbox and the authorization
    checkpoint together on explicit independent PASS. The operator's current scope ends at Spec review.

- [ ] 2. Establish the common readiness decision and maintenance procedure
  - Depends on Task 1. External dependencies include operator authorization for implementation, actual workspace
    readiness under the currently approved procedure, applicable write permissions and native start for this task.
  - Align execution steering and the task template. Keep existing approval, isolation and delivery controls.
  - Check a maintenance task with and without its required validation capability, a mismatched worktree, an
    unconfigured adopter and an expired result. Check the checkpoint, graph and unique delivery markers.
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 2.4, 3.1, 3.2, 3.3_

- [ ] 3. Separate hook activation and verify adoption and maintenance end to end
  - Depends on Task 2. External dependencies include operator authorization for implementation, current workspace
    readiness, native start for this task and applicable approvals for hook and documentation changes.
  - Relocate the unchanged diagnostic hook. Align the inventory, setup, upgrade, worktree, resume and recovery
    instructions in both languages. Preserve the standard Python/uv script and existing adopter protections.
  - Compare script content and mode, hook content and JSON, active paths and instructions. Walk the four paths
    and negative cases in the design. Record evidence, gaps and method. Verify references, Markdown, applicable
    diagnostics, translation parity and the complete diff. Compare overlapping guidance with #10 before delivery.
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3_

## Notes

### Progress and resumption

| Item | Evidence | Remaining work |
| --- | --- | --- |
| Spec | Baseline `54cf3ec` contains an active Python/uv diagnostic and rejects placeholder configuration. | Publication verified. |
| 1 | [Independent Spec Review](https://github.com/kunitaya/kiro-sdd-template/pull/13#issuecomment-7901695583) granted PASS at `e2c371c1378aaae0c657f22e07c78bf8aaec748d`. | Spec gate satisfied. Implementation remains on hold pending a separate mandate, workspace readiness, applicable permissions and native starts. |

Reconcile the actual worktree, permissions, changes and evidence on resume. Before implementation, obtain a
separate operator mandate and verify current prerequisites. If the existing procedure cannot establish READY,
the owner must arrange an approved procedure first. Never mark the workspace ready from this plan.

### Validation scope

Validate each decision where it is made. Integrate the changed entry points in Task 3. Retain the revision
and limits of reused checks. Keep actual native events separate from document inspections.

### Automated validation

Verified the four published files at `98b71bc3a7d8cb7e6b1ab539cc1df9e4f640c4e5` on Draft PR #13.
Kiro feature-format validation offline and Markdownlint 0.42.2 with the repository configuration returned
zero diagnostics. Checked metadata, all 11 criteria against properties and tasks, three waves, delivery markers,
owner paths and the current hook JSON. The operator allowed GitHub publication for the Spec and its review
record. Branch updates verified expected parent, paths and content. Local Git hooks did not run.

At `98b71bc`, no supplemental reviewer was identified for the Draft checkpoint. GitHub showed no review
requests, submissions, comments, commit statuses or PR workflow runs. Supplemental review remains unconfirmed.
Native UI behavior, workspace readiness, hook execution and implementation walkthroughs remain unverified.

### Delivery checkpoints

- Owning Issue: [#12](https://github.com/kunitaya/kiro-sdd-template/issues/12)
- Draft PR: [#13](https://github.com/kunitaya/kiro-sdd-template/pull/13) against `main`.

#### Spec publication and independent approval

- [x] Complete the Quick Spec artifacts and metadata.
- [x] Validate format, references, graph, Markdown and configuration. Identify unavailable diagnostics.
- [x] Publish the Spec and verify the dedicated branch, Draft PR and Issue linkage.
- [x] Check configured supplemental review and record the actual state.
- [x] Obtain Independent Spec Review authorization and synchronize Task 1.

#### Implementation and validation

- [ ] Confirm actual workspace readiness before native execution.
- [ ] Complete authorized implementation tasks with evidence.
- [ ] Record required final validation, original evidence, results and limitations.
- [ ] Publish implementation to the same Draft PR and handle applicable supplemental review.

#### Independent review and final delivery

- [ ] Independent Code / Requirements Review PASS. <!-- final-review -->
- [ ] Finalize reviewed Spec delivery using the repository helper. <!-- finalize-spec -->

After final PASS use `scripts/finalize-spec` with the full reviewed revision and PASS URL outside the native
task graph. Keep the PR in Draft until archival and leave merge to the operator.
