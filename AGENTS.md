# Agent guidance for Project Audit Council

This repository publishes a public Agent Skill and plugin package. Treat installability, portability, and evidence quality as product requirements.

## Rules

- Keep `skills/project-audit-council/SKILL.md` as the canonical skill entrypoint.
- Keep the default skill posture analysis-only.
- Do not add destructive behavior to scripts, CI, or examples.
- Do not auto-install third-party scanners from the skill itself.
- Do not put secrets, personal email addresses, or private endpoints into public files.
- Keep references modular so `SKILL.md` stays readable and under control.
- Prefer stdlib Python for release, validation, and archive logic.
- Keep manifests aligned to the current documented Codex and Claude Code formats.

## Validation

After changing this repository, run:

```bash
python scripts/validate_repo.py
python -m compileall scripts skills/project-audit-council/scripts
python skills/project-audit-council/scripts/audit_probe.py --root . --json
git diff --check
```
