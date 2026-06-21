# Usage examples

See also:

- [auto-invocation.md](auto-invocation.md)
- [explicit-invocation.md](explicit-invocation.md)
- [full-audit-example.md](full-audit-example.md)
- [diff-audit-example.md](diff-audit-example.md)
- [skeptical-review-example.md](skeptical-review-example.md)
- [synthetic-benchmark-report.md](synthetic-benchmark-report.md)

## Full repository audit

```text
Use Project Audit Council to audit this repository in deep mode.
Do not modify files.
Run safe existing checks when available.
Separate confirmed findings from suspicions.
```

## Security-focused audit

```text
Use Project Audit Council in paranoid mode.
Focus on auth, authorization, IDOR, secrets, supply chain, and production hardening.
Do not alter code.
```

## Diff audit

```text
Use Project Audit Council in diff mode for the current branch changes only.
Challenge every severity rating before finalizing the report.
```

## Fix planning only

```text
Use Project Audit Council in fix-plan mode.
Do not edit files.
Produce the smallest safe remediation order and the verification commands for each fix.
```
