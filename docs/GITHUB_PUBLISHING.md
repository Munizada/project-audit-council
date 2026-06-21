# GitHub Publishing

Canonical repository metadata:

- owner: `Munizada`
- profile: `https://github.com/Munizada`
- repository: `https://github.com/Munizada/project-audit-council`
- issues: `https://github.com/Munizada/project-audit-council/issues`
- releases: `https://github.com/Munizada/project-audit-council/releases`
- security: `https://github.com/Munizada/project-audit-council/security`

## Local validation before publishing

```bash
python scripts/validate_repo.py
python -m compileall scripts skills/project-audit-council/scripts
python skills/project-audit-council/scripts/audit_probe.py --root . --json
git diff --check
```

Optional:

```bash
claude plugin validate .
codex plugin list --available --json
```

## GitHub CLI flow

```bash
gh auth status
gh repo view Munizada/project-audit-council
```

If the repository does not exist yet:

```bash
gh repo create project-audit-council --public --source . --remote origin --description "Evidence-based multi-pass repository audits for Codex, Claude Code, and Agent Skills-compatible coding agents." --push
```

If the repository already exists and matches this project:

```bash
git remote set-url origin https://github.com/Munizada/project-audit-council.git
git push -u origin main
```

## Release

```bash
python scripts/build_release.py
gh release create v0.1.0 dist/project-audit-council-skill-v0.1.0.zip dist/project-audit-council-plugin-v0.1.0.zip --repo Munizada/project-audit-council --target main --title "Project Audit Council v0.1.0" --notes-file docs/releases/v0.1.0.md
```
