# Implementation Plan: Portable agent decisions

## Overview

Use Quick Spec with Standard reconciliation inside Independent Spec Review. The plan changes policy and examples.
The current repository rules govern execution. Respect every actual external hold. No live service is needed for
the synthetic cases.

## Task Dependency Graph

```json
{
  "waves": [
    { "wave": 1, "tasks": [1] },
    { "wave": 2, "tasks": [2] },
    { "wave": 3, "tasks": [3] },
    { "wave": 4, "tasks": [4] }
  ]
}
```

Task 2 establishes the owners referenced by Task 3. Task 4 follows the integrated entry points. Within each task,
independent path checks can run in parallel. Serialize shared edits and progress updates. Do not run across an
unmet gate.

## Tasks

- [x] 1. IMPLEMENTATION-AUTHORIZATION GATE
  - Obtain an independent decision covering the published requirements, design, invariants and plan for #10.
  - Record the reviewed revision, URL and explicit authorization. Resolve blockers and synchronize this checkbox
    and the authorization checkpoint in one update. Neither author checks nor automated reviews grant approval.

- [ ] 2. Make proportionate decisions reachable across roles
  - Depends on Task 1. External dependency: required workspace readiness and native start for this task.
  - Establish the principles and authority boundaries, route each affected role and consolidate the decision
    procedures in the eight owners in design.md. Preserve scope, independent gates, existing controls and order.
  - Verify every changed rule against its prior meaning, owner and consumer path. Test an explicit hold, a
    conflicting review and a claim whose evidence has expired. Check both unnecessary work and missing safeguards.
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4, 4.2, 4.3, 4.4, 5.4_

- [ ] 3. Carry decisions through real entry points
  - Depends on Task 2. External dependency: required workspace readiness and native start for this task.
  - Align the prompt, task template, Spec entry guidance and affected setup and operations pairs. Supply a
    sample brief, correction and follow-up. Preserve the native graph, checkboxes and delivery markers.
  - Inspect installed templates and available diagnostics before revising the template. Trace a handoff through
    the parent, delegate, reviewer and verifier without chat history, with and without optional role definitions.
    Compare both language versions and check for repeated rules or an implied new authorization path.
  - _Requirements: 1.1, 1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 4.1, 4.2, 4.3, 4.4, 5.3, 5.4_

- [ ] 4. Publish reusable decision cases and verify the integrated guidance
  - Depends on Task 3. External dependency: required workspace readiness and native start for this task.
  - Add the nine synthetic cases in `docs/agent-decision-cases.md` with inputs, expected action, failure and
    deciding reference. Keep observations in the Spec or PR.
  - Trace all nine through both profiles in design.md. Record the tested revision, method and 18 results or
    unverified states. Include changed assumptions, approval holds, a semantic archive change and a fresh reader.
    Resolve contradictions and missing routes. Check links, Markdown, configuration, native diagnostics where
    available, translated meaning and disclosure risk across the final proposed public content.
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4, 4.1, 4.2, 4.3, 4.4, 5.1, 5.2, 5.3, 5.4_

## Notes

### Progress and resumption

| Task | Verified result and evidence | Remaining work |
| --- | --- | --- |
| Spec | Baseline `54cf3ec` includes #7 via #8. No pending dependency on #9. | See the publication and review records below. |
| 1 | [Independent Spec Review](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7901355792) granted PASS and authorized implementation at `ac3722428aabd6ae6c0305c71e342b792e9a42b4`. | No implementation started. Confirm workspace readiness and a native Kiro start before execution. |

On resume confirm authority and workspace, compare actual state to recorded evidence and continue only outstanding
work. Keep evidence tied to its original target. A checked authorization gate does not start a task.

### Validation scope

Use focused checks with each task and integrate across role boundaries in Task 4. Retain results on unchanged
claims. Recheck missing or invalidated evidence and mandatory gates. No application code or deployment is in scope.

### Automated validation

Spec checks use the installed Kiro feature-format validators offline and the bundled Markdownlint 0.42.2
engine with the repository configuration. Structural checks cover the four task waves, unique delivery markers,
all 20 acceptance criteria, owner paths and public content. The editor UI, native task recognition, scheduling
and hook events remain unverified. No implementation or acceptance walkthrough is claimed.

### Delivery checkpoints

- Owning Issue: [#10](https://github.com/kunitaya/kiro-sdd-template/issues/10)
- Draft PR: [#11](https://github.com/kunitaya/kiro-sdd-template/pull/11) against `main`.

#### Spec publication and independent approval

- [x] Complete the Quick Spec artifacts and metadata.
- [x] Check format, references, graph, Markdown and configuration. Record unavailable diagnostics.
- [x] Publish the Spec on the dedicated branch and verify the Draft PR and owning Issue.
- [x] Handle configured supplemental review and record its actual state.
- [x] Obtain independent implementation authorization and synchronize Task 1.

Verified the four original Spec files at `0c27e7ebede5157882d50f02641a341a101d5f11` on Draft PR #11, linked to #10.
The operator authorized GitHub publication of this Spec and its review record. Local Git hooks did not run.
Branch updates use the expected parent SHA, an explicit path check and a non-force update.

At `0c27e7e`, GitHub showed no review requests, submissions, review comments, commit statuses or PR workflow runs.
No supplemental reviewer was identified for this Draft checkpoint. The status check is complete. Supplemental
review remains unconfirmed and supplies no PASS.

#### Implementation and validation

- [ ] Confirm workspace readiness before native task execution.
- [ ] Complete authorized implementation tasks with sufficient evidence.
- [ ] Record final validation, revision, reused evidence and limitations.
- [ ] Publish implementation on the same branch and Draft PR and handle applicable supplemental reviews.

#### Independent review and final delivery

- [ ] Independent Code / Requirements Review PASS. <!-- final-review -->
- [ ] Finalize reviewed Spec delivery using the repository helper. <!-- finalize-spec -->

Use `scripts/finalize-spec` with the full reviewed revision and decision URL after final PASS. Keep finalization
outside the task graph. Preserve the Draft until archival and leave merge to the operator.
