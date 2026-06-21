# Prompt examples

## Full audit

```text
Use Project Audit Council to audit this entire repository in deep mode.
Do not change files.
Run safe existing checks.
Return the full report with evidence, severity, impact, and recommended fix order.
```

## Paranoid security audit

```text
Use Project Audit Council in paranoid mode.
Focus on auth, authorization, IDOR, secrets, dependency risk, database integrity, payments/state transitions, webhooks, and production readiness.
Do not change code.
```

## Diff-only audit

```text
Use Project Audit Council in diff mode.
Review only my current uncommitted changes against HEAD.
Do not change code.
Report confirmed issues, risky changes, missing tests, and suggested fixes.
```

## Fix plan only

```text
Use Project Audit Council in fix-plan mode.
Based on the audit findings, produce the safest correction order and verification plan.
Do not modify files.
```
