# Implementation Plan: Portable agent decisions

## Overview

Reconcile this Standard Quick Spec in Independent Spec Review. The operator approved the review order change
in #10. Respect external holds. The synthetic cases require no live service.

## Task Dependency Graph

```json
{
  "waves": [
    { "wave": 1, "tasks": [1] },
    { "wave": 2, "tasks": [2] },
    { "wave": 3, "tasks": [3] },
    { "wave": 4, "tasks": [4] },
    { "wave": 5, "tasks": [5] }
  ]
}
```

Task 2 fixes the review order first. Task 3 builds on those same lifecycle sections. Task 4 applies the owners
defined by Task 3 and Task 5 validates the integrated entry points. Serialize edits to shared files.

## Tasks

- [x] 1. IMPLEMENTATION-AUTHORIZATION GATE
  - Obtain an independent decision covering the published requirements, design, invariants and plan for #10.
  - Record the reviewed revision, URL and explicit authorization. Resolve blockers and synchronize this checkbox
    and the authorization checkpoint in one update. Neither author checks nor automated reviews grant approval.

- [x] 2. Put Ready before review and preserve reviewed delivery
  - Depends on Task 1. The operator explicitly authorized only this correction through
    GitHub after independent reapproval, excepting local READY, Git hooks and native task start for this work.
    Do not claim those events. No other implementation task, archival or merge is authorized by this exception.
  - Align the SDD and execution guidance, Spec README, tasks template and both runbooks. Change only the
    finalizer's readiness and publication checks. Preserve marker, tree and recovery contracts.
  - Exercise the real helper with controlled dependencies, including Ready, Draft, head and identity drift,
    retry and repeat delivery. Check Spec and Direct Change order, references, Markdown and language parity.
    Obtain a bounded independent implementation review. Leave the final Issue gate open.
  - _Requirements: 3.1, 3.4, 4.2, 5.3, 5.4, 6.1, 6.2, 6.3, 6.4_

- [ ] 3. Make proportionate decisions reachable across roles
  - Depends on Task 2. External dependency: required workspace readiness and native start for this task.
  - Establish the principles and authority boundaries, route each affected role and consolidate the decision
    procedures in the eight owners in design.md. Preserve independent gates and the order established by Task 2.
  - Verify every changed rule against its prior meaning, owner and consumer path. Test an explicit hold, a
    conflicting review and a claim whose evidence has expired. Check both unnecessary work and missing safeguards.
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 3.3, 3.4, 4.2, 4.3, 4.4, 5.4_

- [ ] 4. Carry decisions through real entry points
  - Depends on Task 3. External dependency: required workspace readiness and native start for this task.
  - Align the prompt, task template, Spec entry guidance and affected setup and operations pairs. Supply a
    sample brief, correction and follow-up. Preserve the native graph, checkboxes and delivery markers.
  - Inspect installed templates and available diagnostics before revising the template. Trace a handoff through
    the parent, delegate, reviewer and verifier without chat history, with and without optional role definitions.
    Compare both language versions and check for repeated rules or an implied new authorization path.
  - _Requirements: 1.1, 1.2, 2.1, 2.2, 2.3, 2.4, 3.1, 3.2, 4.1, 4.2, 4.3, 4.4, 5.3, 5.4_

- [ ] 5. Publish reusable decision cases and verify the integrated guidance
  - Depends on Task 4. External dependency: required workspace readiness and native start for this task.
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
| Prior gate | [Original PASS](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7901355792) at `ac3722428aabd6ae6c0305c71e342b792e9a42b4`. | Superseded for implementation by the material change to the order and scope. |
| 1 | [Revised Spec PASS](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7902062695) at `b75805df41db25d09531f7c8943cde0333d19cc7` after [Code Review](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7901976518) and [Security Review](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7902029747) completed without new findings. | Only Task 2 authorized. Former unstarted Tasks 2–4 are now 3–5. |
| 2 | [Independent PASS for Task 2 only](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7902425687) at `378a062ee131f3063da635b0cbc0be5f8d968c96` after [Code Review](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7902376430) and [Security Review](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7902407142) completed without new findings. Resolved the [publication blocker](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7902305351) reported against `998830c`. | Tasks 3–5 remain on hold. Final Issue review and delivery remain open. |

On resume confirm authority and workspace, compare actual state to recorded evidence and continue only outstanding
work. Keep evidence tied to its original target. A checked authorization gate does not start a task.

### Validation scope

Use focused checks with each task and integrate across role boundaries in Task 5. Retain results on unchanged
claims. Recheck missing or invalidated evidence and mandatory gates. No application code or deployment is in scope.

### Automated validation

Spec checks use the installed Kiro feature-format validators offline and the bundled Markdownlint 0.42.2
engine with the repository configuration. Structural checks cover the five task waves, unique delivery markers,
all 24 acceptance criteria, owner paths and public content. The editor UI, native task recognition, scheduling
and hook events remain unverified. The 18 adoption walkthroughs remain pending.

Task 2 used the operator's exception. Python 3.12 ran the helper and tests in memory with Git, GitHub and
filesystem boundaries mocked. All 10 initial tests passed at `998830c`. Separate checks reproduced an unsafe
push if local HEAD moved during either PR query before publication. At `378a062`, both pushes use a verified SHA
and stop on detected drift. All 12 tests passed, including both regressions. No live delivery ran.
Checked the two review routes, archive order, marker counts, references, bilingual procedures and Markdownlint
on changed guidance. The remaining Issue tasks and final review are open.

### Delivery checkpoints

- Owning Issue: [#10](https://github.com/kunitaya/kiro-sdd-template/issues/10)
- PR: [#11](https://github.com/kunitaya/kiro-sdd-template/pull/11) against `main`.

#### Spec publication and independent approval

- [x] Complete the Quick Spec artifacts and metadata.
- [x] Check format, references, graph, Markdown and configuration. Record unavailable diagnostics.
- [x] Verify the Spec publication, branch, Ready PR and owning Issue.
- [x] Handle configured supplemental review and record its actual state.
- [x] Obtain independent implementation authorization and synchronize Task 1.

Verified the four original Spec files at `0c27e7ebede5157882d50f02641a341a101d5f11` on Draft PR #11, linked to #10.
The operator explicitly permitted GitHub publication without local Git hooks for the original Spec and review
record. This addresses the authority question in the [finding][publication].
The hooks did not run. Expected-parent and path checks were additional controls and did not execute the hooks.
Both supplemental reviews [completed](https://github.com/kunitaya/kiro-sdd-template/pull/11#issuecomment-7901817411)
at `1065f6e` after the operator requested Ready. That evidence covers the original revision only.

[publication]: https://github.com/kunitaya/kiro-sdd-template/pull/11#discussion_r4997047184

#### Implementation and validation

- [ ] Confirm workspace readiness before native task execution.
- [ ] Complete authorized implementation tasks with sufficient evidence.
- [ ] Record final validation, revision, reused evidence and limitations.
- [ ] Publish implementation on the same branch and Ready PR and handle applicable supplemental reviews.

#### Independent review and final delivery

- [ ] Independent Code / Requirements Review PASS. <!-- final-review -->
- [ ] Finalize reviewed Spec delivery using the repository helper. <!-- finalize-spec -->

Use `scripts/finalize-spec` with the full reviewed revision and decision URL after final PASS. Keep finalization
outside the task graph. Verify the Ready PR before archival, confirm completion and leave merge to the operator.
