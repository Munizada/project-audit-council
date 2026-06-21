# Installation

This project supports three installation surfaces:

- Codex plugin marketplace
- Claude Code plugin marketplace
- manual Agent Skill folder copy

## Codex

Current public CLI flow:

```bash
codex plugin marketplace add Munizada/project-audit-council
codex plugin add project-audit-council@project-audit-council
```

After installation, start a new session and invoke:

```text
$project-audit-council audit this repository in deep mode. Do not modify files.
```

Manual skill install for Codex:

```bash
git clone https://github.com/Munizada/project-audit-council.git
mkdir -p ~/.agents/skills
cp -R project-audit-council/skills/project-audit-council ~/.agents/skills/
```

Use the standalone skill as:

```text
$project-audit-council audit this repository in deep mode. Do not modify files.
```

## Claude Code

Current public CLI flow:

```bash
claude plugin marketplace add Munizada/project-audit-council
claude plugin install project-audit-council@project-audit-council
```

Interactive equivalents:

```text
/plugin marketplace add Munizada/project-audit-council
/plugin install project-audit-council@project-audit-council
/reload-plugins
```

Invoke the plugin skill:

```text
/project-audit-council:project-audit-council audit this repository in deep mode. Do not modify files.
```

Manual skill install for Claude Code:

```bash
git clone https://github.com/Munizada/project-audit-council.git
mkdir -p ~/.claude/skills
cp -R project-audit-council/skills/project-audit-council ~/.claude/skills/
```

Use the standalone skill as:

```text
/project-audit-council audit this repository in deep mode. Do not modify files.
```

## Install scripts

The repository ships helper installers:

- `scripts/install-codex.ps1`
- `scripts/install-codex.sh`
- `scripts/install-claude.ps1`
- `scripts/install-claude.sh`

Each script supports dry-run mode and asks before overwriting unless `--force` or `-Force` is supplied.

Verification after a manual skill install:

```bash
python scripts/validate_repo.py
```

For repository development and release work, prefer the full suite:

```bash
python scripts/run_validation_suite.py
```

## Notes

- The plugin package is namespaced by plugin name.
- The standalone skill is not namespaced by a plugin prefix.
- Other Agent Skills-compatible tools may use different discovery directories. Copy the `skills/project-audit-council/` folder to the location that tool expects.
- Automated tests in this repository simulate installs with temp directories so the validation suite does not rely on modifying a real global setup.
