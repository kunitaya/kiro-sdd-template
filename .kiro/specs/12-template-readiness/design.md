# Spec Design: Workspace readiness for template maintainers and adopters

## Overview

Keep the proven Python/uv implementation intact. Separate the choice of procedure from the proof that it passed.
The template uses a documented maintenance check. An adopter records its own choice during setup.

## Architecture

### Approach

Let `#execution` own the common decision. Use existing project guidance to identify the applicable procedure.
Apply the maintenance procedure only to an explicit task on the original template repository, verified against
its intended identity. A copied README, branch name, absent manifest or failed command cannot select it.

The worktree owner checks the following without changing the environment:

1. Resolve the actual root, repository and current branch with Git. Match them to the authorized task and Spec.
   Inspect status and relevant staged, unstaged and untracked changes for conflicts. Preserve unrelated work.
2. Verify applicable controls at this root, including the Git hook configuration, usable repository hooks,
   workspace permissions and any required local prerequisites for the next action. Respect explicit holds.
3. Demonstrate that required checks work on representative input in this environment, or reuse evidence that
   still covers those inputs and tools. For example, parse the relevant hook JSON and run the configured
   Markdown check on an affected document. A command lookup alone cannot prove the check works.
4. Apply the selected project's additional checks. For template maintenance there is no application bootstrap.
   A task involving the Python finalizer can still require Python. Mark optional unavailable checks as unverified.
   Missing mandatory evidence holds the dependent action. Record the result and scope in existing progress fields.

Use the existing worktree and evidence rules on resume. Reconfirm identity and changes. Recheck affected claims
after changes to required tools, controls, inputs or the target. Keep repair separate from the read-only check.

### Refactoring Invariant Declaration

Preserve I1–I4. Only the default activation of the Python diagnostic and the guidance selecting a procedure change.
Keep the Python script byte-for-byte at its existing path and mode. No API, persistence, lock, fingerprint,
permission, Git hook or finalizer change. Preserve the current native start and approval sequence.

## Components and Interfaces

| Owner | Responsibility |
| --- | --- |
| `.kiro/steering/execution.md` | Common readiness decision, maintenance procedure, evidence and failure boundaries |
| `docs/setup.md` | Explicit adopter choice, configuration, hook activation and migration |
| `docs/development-operations-runbook.md` | Apply the selected procedure at initialization, start, resume and recovery |
| `README.md` | Point maintainers and adopters to the correct entry points and inventory |
| `.kiro/specs/_templates/tasks.md` | Record applicable readiness before native execution, independent of script selection |
| `scripts/bootstrap-workspace` | Existing standard Python/uv environment initialization and verification |

Update each maintained Japanese reference alongside its English owner. Keep the existing checkpoint and delivery
markers. Reference the common procedure from the checkpoint and operational instructions.

### Python/uv adoption and upgrades

Move the unchanged `.kiro/hooks/workspace-bootstrap-check.json` to
`templates/hooks/workspace-bootstrap-check.json`. It remains a supported activation artifact.
Do not modify the workspace trust file. Observe the applicable approval policy for changes under `.kiro/hooks/`.

For Python/uv, configure the project values described in setup. The workspace owner initializes or repairs with
`./scripts/bootstrap-workspace` and verifies with `./scripts/bootstrap-workspace --check`. Require a successful
exit and explicit READY. Activate the reviewed hook at its original path under the project's approval rules.
Keep the explicit check even when the hook is enabled. Record native events only when observed.

Before importing a template update, compare the proposed hook relocation with the adopter's installed hook.
Retain the active path and local settings for existing Python/uv projects. Reconcile differences under review
and verify the configured check and integration. Never apply an upstream removal blindly or install duplicates.
A project choosing a different stack records an approved equivalent and aligns its instructions, hooks and
checkpoints together. A project with no approved choice holds dependent execution.

## Data Models

Use existing Spec progress and operational records. No new state file, environment selector or registry.

### NULL / status matrix

| Evidence | Absent or unknown | Positive result |
| --- | --- | --- |
| Procedure | Hold affected work | Identifies checks to perform |
| Required check | Withhold READY | Counts for its tested target only |
| Diagnostic hook | Unverified, block if independently required | Evidence of that event only |

### Structural enforcement matrix

| Invariant | Enforcement and evidence |
| --- | --- |
| No implicit Python invocation | Move the tracked hook out of the active directory and inspect entry points |
| Python safety | Unchanged executable and explicit check with no fallback |
| Procedure selection | Project decision and operator check, since a manifest cannot identify intent |

### Identity / provenance matrix

| Evidence | Owner and identity | Limit |
| --- | --- | --- |
| Readiness | Worktree owner, repository, branch, revision, relevant local changes and procedure | Current required capabilities only |
| Hook observation | Actual host, worktree and event | Does not prove authorization or other native events |

### Lifecycle / state-transition matrix

| From | Event | Result |
| --- | --- | --- |
| Undetermined | Scope and approved procedure established | Check prerequisites |
| Checking | Missing, failed or conflicting required evidence | Hold, diagnose and recheck after authorized repair |
| Checking | All required evidence confirmed | Record READY for this scope |
| READY | Worktree or relevant inputs change | Reconcile identity and recheck affected evidence |
| READY | No independent approval or native start | No Spec implementation |

## Correctness Properties

### Property 1: Readiness is scoped and demonstrable

**Validates: Requirements 1.1, 1.2, 1.3, 1.4**
The original template can support a documentation task without a Python application. The same files in an
unconfigured adopter do not grant readiness.

### Property 2: Adopters retain their protections

**Validates: Requirements 2.1, 2.2, 2.3, 2.4**
An existing Python/uv installation keeps its checks across an update. Missing inputs or an unobserved event
cannot supply positive evidence.

### Property 3: All entry points preserve the same gate

**Validates: Requirements 3.1, 3.2, 3.3**
The operator and the agent reach the same decision from either language and can distinguish observed evidence
from a proposed check.

### Adversarial counterexample matrix

| Attempt | Expected refusal |
| --- | --- |
| Use another worktree's READY or a stale lock fingerprint | Recheck at the owning root and reject stale evidence |
| Treat a missing uv binary or placeholder as permission to skip Python | Hold the configured path |
| Count a silent hook as a native start | Require actual event evidence |
| Apply the template's hook move to an existing adopter | Retain and reconcile the active integration |

### Reproducibility / canonicalization matrix

| Input | Representation and owner | Reuse condition |
| --- | --- | --- |
| Existing bootstrap fingerprint | Existing state and comparison in the unchanged script | All script-defined checks still pass |
| Maintenance evidence | Original target, result, tool and relevant inputs in the progress record | Same demonstrated claim and unchanged premises |

## Error Handling

Report the missing prerequisite and affected action. Keep a failed Python check visible. Only the workspace
owner performs authorized repair. If the old active hook blocks native startup before this change is delivered,
stop there and resolve that prerequisite separately. No proposed rule applies retroactively.

## Testing Strategy

### Stage-appropriate validation plan / evidence

At Spec time validate metadata, requirement references, graph, markers, Markdown and available feature-format
diagnostics. During implementation compare the proposed tree and walk each changed entry point. Stop once every
material decision has matching evidence or a clearly recorded limitation. A mandatory gap prevents the affected
gate from passing.

### Unit Tests

Compare script blob and file mode with the baseline. Compare the relocated hook with the original and parse its
JSON. Verify PreTaskExec, the exact check command, the 30-second timeout and absence of a tracked active copy.
There is no new executable logic.

### Property-Based Tests

Pair the same task with correct and incorrect worktrees, available and missing required checks, and fresh and
stale evidence. Vary the project choice independently of file presence. Use a small table of decisions.

### Integration / Runtime Tests

Walk maintenance, fresh Python/uv adoption, existing customized adoption and an approved alternative through
setup, initialization and resume. Include missing selection, incomplete configuration and silent hook cases.
Check recovery, references, language parity and task markers. Record target, expected and observed result and
method for each. Report native execution and environment checks separately when available. A walkthrough cannot
establish actual workspace READY or prove installed Kiro behavior.

## Documentation Impact

Keep the reusable documents current and the decision evidence in the Spec or PR. Reconcile overlapping sections
with #10 at integration. No change to its approval, execution state or scope is implied.
