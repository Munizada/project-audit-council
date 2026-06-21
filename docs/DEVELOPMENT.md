# Development

## Local prerequisites

- Git
- Python 3.12+ or a compatible Python runtime
- optional: Codex CLI for marketplace checks
- optional: Claude Code CLI for plugin validation

## Core validation

```bash
python scripts/run_validation_suite.py
```

Equivalent individual commands:

```bash
python scripts/sync_packaging.py
python scripts/validate_repo.py
python -m compileall scripts skills/project-audit-council/scripts
python -m unittest discover -s tests -v
python skills/project-audit-council/scripts/audit_probe.py --root . --json
git diff --check
```

## Optional tool-specific validation

Claude Code:

```bash
claude plugin validate .
```

Codex:

```bash
codex plugin marketplace add .
codex plugin list --available --json
```

## Building release archives

```bash
python scripts/build_release.py
```

This creates:

- `dist/project-audit-council-skill-v0.1.0.zip`
- `dist/project-audit-council-plugin-v0.1.0.zip`

## Editing guidance

- keep `SKILL.md` short enough to remain maintainable
- move long policy or checklist content into `references/`
- keep `skills/project-audit-council/` as the only source of truth for distributed skill content
- use `scripts/sync_packaging.py` instead of editing `plugins/project-audit-council/` by hand
- update docs whenever commands, repository paths, or compatibility states change
