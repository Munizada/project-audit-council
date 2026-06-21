# Architecture

Project Audit Council is intentionally simple.

## Components

- `skills/project-audit-council/SKILL.md`: canonical workflow instructions
- `skills/project-audit-council/references/`: audit references loaded on demand
- `skills/project-audit-council/scripts/audit_probe.py`: safe repository discovery helper
- `tests/`: stdlib regression coverage for probe, validator, evals, benchmark, and installers
- `evals/`: structural activation dataset and rubric
- `benchmark/`: synthetic insecure fixtures with known expected findings
- `.codex-plugin/plugin.json`: Codex plugin manifest
- `.claude-plugin/plugin.json`: Claude Code plugin manifest
- `.claude-plugin/marketplace.json`: Claude marketplace catalog
- `.agents/plugins/marketplace.json`: Codex marketplace catalog
- `plugins/project-audit-council/`: Codex-discoverable packaged plugin directory used by the repo marketplace
- `scripts/sync_packaging.py`: deterministic sync from canonical skill sources into the packaged Codex copy
- `scripts/run_validation_suite.py`: single entrypoint for local and CI validation
- `scripts/`: validation, install, release, and sync helpers

## Design goals

- one canonical skill entrypoint
- one canonical skill tree for distributed content
- repo-local packaging for both major plugin systems
- no runtime dependency on heavy tooling
- explicit separation between audit logic and distribution metadata
- safe defaults for install and validation commands

## Packaging model

The repository root acts as the public documentation and Claude Code plugin root. The Codex repo marketplace points at a packaged plugin directory under `plugins/project-audit-council/`, which is generated from canonical sources by `scripts/sync_packaging.py` for reliable marketplace discovery in current CLI builds.
- GitHub repo doubles as marketplace host
- plugin manifests stay next to the canonical skill content
- Codex marketplace paths stay relative and confined to the repository root
- packaged copies are synchronized, not hand-maintained

## Release model

Public releases attach two ZIP files:

- `project-audit-council-skill-v0.1.0.zip`
- `project-audit-council-plugin-v0.1.0.zip`

The skill ZIP contains only the standalone skill folder. The plugin ZIP contains the repo assets required for Codex, Claude Code, and manual skill distribution.
