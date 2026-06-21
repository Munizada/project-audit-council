# Severity model

Use severity to express user impact, exploitability, blast radius, and release risk.

## Critical

Use Critical only when at least one is true:

- unauthenticated or low-privilege user can access/modify highly sensitive data
- authorization bypass across users, tenants, organizations, groups, accounts, or payments
- exposed active secret/token/key with plausible production impact
- remote code execution or command injection in reachable path
- destructive data loss/corruption likely in normal use
- project cannot build or deploy at all and no safe workaround exists
- payment, balance, ownership, or role state can be corrupted or forged

## High

Use High when:

- authenticated user can access data outside intended scope
- missing authorization check on important state-changing endpoint
- injection risk exists with realistic path but limited evidence of exploitability
- dependency audit reports severe exploitable vulnerability in reachable runtime path
- broken validation can cause data integrity failure
- build/test/deploy is blocked for normal environments
- secrets may be present but production impact is uncertain

## Medium

Use Medium when:

- a bug can break a feature but not the whole app
- missing validation creates limited or recoverable bad data
- architecture issue will slow development or create bugs soon
- test coverage is missing around important logic but no direct bug is confirmed
- security hardening is missing but exploitability is limited

## Low

Use Low when:

- minor inconsistency, naming issue, duplication, stale docs, or small DX problem
- non-sensitive logs are noisy
- minor performance issue unlikely to matter now

## Improvement

Use Improvement for:

- hardening suggestions
- cleanup ideas
- better documentation
- optional refactors
- future scalability work

## Downgrade rules

Downgrade or mark as suspicion when:

- no file or command output supports the claim
- exploit path requires unrealistic assumptions
- affected code is test-only, local-only, or dead code
- the issue depends on production config not present in repo

## Report wording

Use these labels:

- Confirmed
- Likely
- Suspicion / Needs verification
- Not observed
- Not applicable
