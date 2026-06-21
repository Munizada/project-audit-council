# Audit phases

## Phase 0: Working tree safety

Inspect git status if available. Note whether the tree is clean, dirty, or not a git repository.

Do not modify files in audit mode.

## Phase 1: Discovery

Discover stack, package managers, app type, directories, scripts, configs, entrypoints, and docs.

Use the bundled `audit_probe.py` script when useful.

## Phase 2: Verification commands

Run safe existing checks:

- install check if dependencies already present or install is safe
- lint
- typecheck/static analysis
- tests
- build
- native audit

Prefer project-defined scripts over invented commands.

## Phase 3: Static review

Read the code paths that matter most:

- auth/session
- authorization and ownership checks
- route handlers/controllers
- database writes
- payment/webhook/state transitions
- file upload/download
- public API responses
- frontend guards and API clients
- config loading and environment defaults

## Phase 4: Specialist findings

Group findings by specialist role, then merge duplicates.

## Phase 5: Skeptical review

Challenge every finding.

Questions:

- Can I prove this from repo evidence?
- Did I confuse test/mock/local code with production code?
- Is this reachable?
- Is the severity fair?
- Is there a smaller safer fix?
- What test would catch this forever?

## Phase 6: Final report

Use report template. Keep it actionable and specific.
