# Technical Audit Report

## Executive Summary

- Overall status:
- Biggest risks:
- What passed:
- What failed:
- Most important next action:

## Project Snapshot

- Stack:
- App type:
- Package manager:
- Main folders:
- Main entry points:
- Test setup:
- Build setup:
- Database:
- Deployment/infra:
- CI/CD:

## Scope and Mode

- Requested scope:
- Audit mode:
- Files/areas reviewed:
- Areas not reviewed:

## Commands Executed

For each command:

- Command:
- Working directory:
- Result:
- Notes:

## Critical Issues

For each issue:

- Severity:
- Status:
- File(s):
- Evidence:
- Impact:
- Exploit/failure scenario:
- Minimal fix:
- Regression test / verification:

## High Priority Issues

Use the same structure.

## Medium Priority Issues

Use the same structure.

## Low Priority Issues

Use the same structure.

## Suspicion / Needs Verification

List plausible risks that were not proven.

For each:

- Area:
- Why suspicious:
- What evidence is missing:
- How to verify:

## Security Findings

Group confirmed and suspected security findings.

Include:

- auth/authz
- secrets
- injection
- web security
- data exposure
- dependency/security scan results

## Business Logic Abuse Findings

Include:

- ownership/tenant boundary issues
- state transition issues
- payment/balance issues
- quota/rate abuse
- invite/member/role abuse

## Architecture Findings

Include:

- boundaries
- coupling
- duplication
- wrong-layer logic
- maintainability
- future refactor suggestions

## Dependency and Supply Chain Findings

Include:

- vulnerable dependencies
- lockfile issues
- suspicious packages
- package manager mismatch
- runtime/dev dependency issues

## Production Readiness Checklist

Use pass/fail/unknown with brief evidence:

- [ ] Build command ready
- [ ] Start command ready
- [ ] Tests pass
- [ ] Lint passes
- [ ] Typecheck/static analysis passes
- [ ] Environment variables documented
- [ ] No committed secrets found
- [ ] Dependency audit clean or risks documented
- [ ] Auth reviewed
- [ ] Authorization reviewed
- [ ] Database migrations reviewed
- [ ] Deployment config reviewed
- [ ] Error handling reviewed
- [ ] Logging reviewed
- [ ] Rate limiting/security headers reviewed
- [ ] Backup/recovery assumptions documented

## Recommended Fix Order

Numbered list from most urgent to least urgent.

Each item:

- Issue:
- Why first:
- Files likely affected:
- Verification command/test:

## Verification Plan

List exact commands/tests to run after fixes.

## Suggested Follow-up Prompt

A ready-to-send prompt for safely fixing selected issues:

```text
Use the Project Audit Council findings above.
Fix only the following issues: <list selected issue IDs/titles>.
Keep changes minimal and compatible with the existing architecture.
Do not do broad refactors unless required for the selected fixes.
Add or update regression tests where practical.
Run the relevant verification commands.
Report changed files, commands run, results, and remaining risks.
```
