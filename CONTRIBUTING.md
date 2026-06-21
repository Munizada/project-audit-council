# Contributing

Thanks for improving Project Audit Council.

## Ground rules

- Keep the skill analysis-only by default.
- Keep findings evidence-based and explicit about uncertainty.
- Do not add destructive behavior to installers, workflows, or helper scripts.
- Do not add fake integrations, unsupported CLI commands, or unverifiable claims.
- Keep examples sanitized. Never commit real secrets, private endpoints, or local credentials.
- Prefer stdlib Python and simple shell over heavy build dependencies unless the repository clearly needs more.

## Development workflow

1. Update the skill, plugin metadata, docs, or support scripts.
2. Run the local validation set:

```bash
python scripts/validate_repo.py
python -m compileall scripts skills/project-audit-council/scripts
python skills/project-audit-council/scripts/audit_probe.py --root . --json
git diff --check
```

3. If you change marketplace files or plugin manifests, validate the install surface again.
4. Update public docs when commands, repository paths, or compatibility status changes.

## Pull requests

A good pull request includes:

- the problem being solved
- the files changed
- validation commands and results
- compatibility impact for Codex, Claude Code, or manual skill installs
- any follow-up work still open

## Review expectations

Changes should preserve:

- consistent `project-audit-council` naming
- the `Munizada/project-audit-council` public repository URLs
- `@Munizada` ownership in repository metadata
- no personal email address in public files
