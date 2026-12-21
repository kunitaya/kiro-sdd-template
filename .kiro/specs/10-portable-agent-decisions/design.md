# Spec Design: Portable agent decisions

## Overview

Use existing entry points to deliver each decision to the worker who makes it. A short worked handoff and nine
scenarios test whether a fresh reader can decide correctly with only the current facts. No new runtime is required.

## Architecture

### Approach

People set outcomes, limits and material trade-offs. Agents choose means within that scope. Evaluate SOLID through
responsibility and dependency boundaries, DRY through one owner per decision, KISS through a direct path, and
YAGNI through present need. For example, two roles may both need the target revision. Pass the fact to both.
Duplicating the rule for approving that revision would create competing authorities. A shared abstraction needs
an actual shared responsibility. Check both omitted safeguards and speculative work without scoring principles
or mandating a checklist for every edit.

### Refactoring Invariant Declaration

Preserve I1–I5 in `requirements.md`. Changes move explanations, broaden routing and add decisions where absent.
Keep explicit stops, scope, independent gates, branch safety, native task semantics, evidence attribution,
and delivery markers. Requirement 6 changes the Ready precondition and removes the transition from the helper.
Keep its command interface and the archive and completion tree formats unchanged.
Reconcile moved rules by meaning, including qualifiers and examples that convey essential limits.

## Components and Interfaces

Use the current routing table as the common entry point. The following steering names resolve under
`.kiro/steering/` with the `.md` extension. The paths below describe ownership after the change.

| Owner | Decision | Entry point and consumer |
| --- | --- | --- |
| AGENTS.md | Objective, principles, authority, safety, independent approval and material severity threshold | All roles at entry, handoff and restart |
| sdd-workflow | Route, end of discovery, lifecycle gates and delivery order | Parent and Spec author before discovery or changing phase |
| task-prompt | Facts to pass and resolve in either direction | Sender, recipient, supervisor and aggregator via the prompt template and role instructions |
| execution-efficiency | Split, retry, resume and integrate | Parent and worker on planning, interruption and return |
| execution | Actual permissions, tool availability and public-content inspection | Publisher before any public write, including records |
| spec-task-execution | Native start and hook evidence | Executor before implementation, supervisor reconciling progress |
| test-development | Claim, coverage, invalidation and environment verification | Worker, verifier and reviewer following evidence references |
| review | Apply severity, adjudicate findings, converge and reopen | Independent reviewers and designated decision owner at each gate |
| documentation-policy | Diagnose failures and carry corrections into current guidance | Maintainer revising guidance and preparing the next brief |

Make triggers cover the consumer as well as the author, including roles outside file-match patterns. Link to
the deciding section where another guide uses it. Keep the central verification principle in AGENTS.md and the
operational test in test-development. Keep lifecycle order in sdd-workflow and the decision test in review.
Check sender, each independent branch, integration and verifier separately. A role without automatic loading
uses explicit references. Unresolved required guidance blocks the affected decision.

### Handoff and adoption

Adapt `templates/kiro-task-prompt.md` and the existing progress fields in `.kiro/specs/_templates/tasks.md`.
Keep task inputs distinct from policy. Supply only applicable facts. For example, an authorized local change
at R2 must reject empty input while preserving valid output. External writes are on hold to protect shared data.
E1 at R1 covers valid output under dependency D1. Check that path and D1 are unchanged before reuse. Test the
empty input, report evidence and gaps, and stop before any external action. Route the worker to task-prompt
and test-development. The parent verifies the returned evidence and integrates the change.

Adopters bind responsibilities, available tooling, native capabilities, validation commands and external
permissions in their existing project guidance. Optional agent definitions reference role-specific guidance.
Optional workflows convey the same facts to each branch and the decision owner. A direct brief works without
either. Other hosts can record actual preparation or verification. They cannot synthesize native events.

### Review and learning

An independent reviewer judges the Spec or implementation. Where several judgments differ, the designated
independent gate owner checks each against the requirement, actual target and evidence. A coordinating author
can collect facts and make corrections but cannot grant the gate. Keep decisions and dispositions distinguishable.
Resolve blockers, link justified deferred work or report tracking as pending if filing is unauthorized, and
record grounds for rejecting false findings. Check required evidence now. Assign later environment-only questions
to a verifier with an explicit trigger, approval boundary and next gate. A subsequent failure can reopen a PASS.

For recurring work, keep observation, evidence and uncertainty in the Issue or Spec. In an illustrative repeat
test, inspect whether the brief omitted the original result and whether the receiver could load the rule.
Fix a conflict (A), supply a missing decision (B), or restore the delivery path (C), combining causes where
supported. Fix only the brief and routing if the existing policy suffices. Contrast unchanged and changed inputs
from a fresh handoff. Keep durable guidance current and avoid requiring old incident histories.

### Review order and delivery

The publisher verifies the review target, marks a Draft Ready once, then checks the configured supplemental
reviewers for that revision before independent review. This repository uses Codex Code Review and Security
Review. If already Ready, check each service and request missing coverage through the configured integration.
Do not assume a push starts a review. Record pending or unavailable service separately under the existing
supplemental policy. Address confirmed blockers. Reassess late findings and changed evidence against the
reviewed revision. Use the same PR for implementation and repeat the review sequence on its actual target.

After independent Code / Requirements Review PASS, `scripts/finalize_spec.py` checks explicit non-Draft state
alongside PR identity. Preserve the verified remote SHA at entry and recheck it before each push. Only recognize
the existing reviewed and mechanical delivery states. Verify Ready and the resulting head after each push.
Remove the helper's Ready mutation. If state drifts, stop, inspect the published and local states and resume
only after the owner restores the prerequisites. Do not claim completion from a local marker or an unconfirmed
push. The archive and completion record remain separate, recoverable publications. Direct Change uses the same
review entry and independent code decision, then goes to human merge without Spec delivery.

## Data Models

Only existing Markdown records and native Spec metadata are used. There is no new persistence layer.

### NULL / status matrix

| Evidence | Missing or unknown | Present | Invalid inference |
| --- | --- | --- | --- |
| Authorization | Hold the dependent action | Scope and authority determine allowed work | Silence grants permission |
| Check or hook | Unverified | Actual result, scope and source | Completion implies success or a native event |
| Review | Pending, unavailable or unseen | Decision for a target and gate | Automation or a checkbox grants PASS |

### Structural enforcement matrix

| Invariant | Existing enforcement | Check for this change |
| --- | --- | --- |
| Branch and delivery | Git guards and finalizer | Preserve controls, graph shape and unique markers |
| One owner and accessible rule | Document references and prompts | Walk each route and compare meaning, since links alone cannot establish intent |

### Identity / provenance matrix

| Identity | Source and owner | Valid scope | Check |
| --- | --- | --- | --- |
| Prior result | Producer, revision, claim, inputs, environment and evidence locator | Only the unchanged tested boundary | Recipient checks assumptions and attributes reuse to the original |
| Gate | Independent decision, revision and record | Reviewed state and inspected deltas | Owner compares revisions and preserves prior decisions |

### Lifecycle / state-transition matrix

| From | Event | Result | Evidence or boundary |
| --- | --- | --- | --- |
| Authorized scope | Separate external hold | Continue independent local work | Explicit hold still binds the external step |
| Interrupted | Worker resumes | Reconcile before continuing | Check current authority, target, diff, results and remaining work |
| Draft | Publish review target | Ready for review | Verify the intended head before and after transition |
| Ready | New review target | Check supplemental reviews, then independent review | Match service and revision |
| Reviewed Spec | Independent authorization | Eligible for native start | Record revision and synchronize Task 1 with the gate |
| Native work | Missing required verification | Gate stays open | Identify the missing proof and stop the dependent step |
| PASS | Record-only change | Carry applicable decision forward | Verify actual delta and existing delivery constraints |
| PASS | Changed behavior or false premise | Reassess affected scope | Reopen for a material invalidation |
| Final PASS on Ready PR | Reviewed delivery | Archive, verify, record completion | Recheck PR identity, state and revision |
| Delivery in progress | PR reverts to Draft or head changes | Stop without further publication | Inspect before retry |

## Correctness Properties

### Property 1: Proportionality preserves authority

**Validates: Requirements 1.1, 1.2, 1.3, 1.4**
The least costly eligible approach still meets current obligations. Neither economy nor formality waives a gate.

### Property 2: Evidence survives a handoff within its limits

**Validates: Requirements 2.1, 2.2, 2.3, 2.4, 4.1, 4.2**
A new worker can resolve guidance, distinguish completed from pending work and detect a changed assumption.

### Property 3: Independent judgment converges on the reviewed state

**Validates: Requirements 3.1, 3.2, 3.3, 3.4**
The same substantiated blocker prevents PASS regardless of votes. A new commit alone does not invalidate a result.

### Property 4: Corrections reach future work without private history

**Validates: Requirements 4.3, 4.4, 5.1, 5.2, 5.3, 5.4**
A fresh reader can find and apply the correction through ordinary entry points in both adoption profiles.

### Property 5: Ready cannot substitute for approval

**Validates: Requirements 6.1, 6.2, 6.3, 6.4**
Draft prevents delivery. Ready permits review. Only the reviewed, authorized tree and its mechanical delivery
states may advance through the finalizer. It cannot promote or merge a PR.

### Adversarial counterexample matrix

| Attempt | Refusal |
| --- | --- |
| Treat praise as release approval or an outside-host note as a task start | Check the specific authority or native event |
| Copy a green local result to a changed dependency or untested external service | Require proof at the invalidated boundary |
| Outvote a supported defect or hide behavior change in an archive | Check the counterexample or actual delta before acceptance |
| Publish real evidence as an example | Inspect all proposed public surfaces and replace with synthetic facts |

### Reproducibility / canonicalization matrix

| Reused input | Representation and consumer | Version and conditions |
| --- | --- | --- |
| Result or decision | Original record and scope read by the next role | Original revision plus current delta and assumptions |

No hashing or serialization change. Missing provenance is a gap for the claim that depends on it.

## Error Handling

Report permission, environment and capability limits separately from rule defects. Preserve completed work.
Retry a stalled slice only under the existing bounded retry rules. Escalate unresolved material decisions to the
proper authority and keep dependent work on hold. Never infer success from an absent result.

## Testing Strategy

### Stage-appropriate validation plan / evidence

At Spec time check native shape, graph, references, Markdown, metadata and scope. During implementation trace
changed rules from the ordinary role entry to the owner and compare behavior before and after the move. At
integration verify the complete case table, affected translations, links, configuration and proposed public diff.
Record unavailable checks and their impact. Preserve original evidence for unchanged boundaries.

### Unit Tests

Use a focused document inspection for each decision and receiving role. Exercise the actual finalizer
with controlled Git, GitHub and filesystem boundaries in `tests/test_finalize_spec.py`. Cover Ready and Draft
preflight, publication, wrong identity or head, interrupted delivery, recovery and idempotence. Assert that
the helper never invokes a Ready or merge operation. Keep live delivery out of tests.

### Property-Based Tests

Use paired examples for permission versus hold, unchanged versus invalid evidence, and mechanical versus semantic
deltas. No generator or service is necessary.

### Integration / Runtime Tests

Walk nine cases in each profile, local only and separate approval for external validation. Cover authorized work,
an explicit hold, a bounded change, reusable evidence, changed evidence, interruption, disagreement, post-PASS
archive and a fresh worker applying a lesson. For each record input, expected action, failure to avoid, deciding
rule and observed decision or unverified status. Label the method and revision. Keep a walkthrough separate from
a live run. No deployment is needed. A contrary decision or unreachable mandatory rule requires correction.

## Documentation Impact

Update only affected owners and consumers above, `.kiro/specs/README.md` and the setup and operations runbook
pairs under `docs/`. Keep English authoritative and synchronize Japanese references. Add only
`docs/agent-decision-cases.md` for reusable synthetic cases. Record results in this Spec or PR.
