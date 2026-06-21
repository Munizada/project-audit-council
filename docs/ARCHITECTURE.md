# Architecture

Project Audit Council is intentionally simple.

## Components

- `skills/project-audit-council/SKILL.md`: canonical workflow instructions
- `skills/project-audit-council/references/`: audit references loaded on demand
- `skills/project-audit-council/scripts/audit_probe.py`: safe repository discovery helper
- `.codex-plugin/plugin.json`: Codex plugin manifest
- `.claude-plugin/plugin.json`: Claude Code plugin manifest
- `.claude-plugin/marketplace.json`: Claude marketplace catalog
- `.agents/plugins/marketplace.json`: Codex marketplace catalog
- `plugins/project-audit-council/`: Codex-discoverable packaged plugin directory used by the repo marketplace
- `scripts/`: validation, install, and release helpers

## Design goals

- one canonical skill entrypoint
- repo-local packaging for both major plugin systems
- no runtime dependency on heavy tooling
- explicit separation between audit logic and distribution metadata
- safe defaults for install and validation commands

## Packaging model

The repository root acts as the public documentation and Claude Code plugin root. The Codex repo marketplace points at a packaged plugin directory under `plugins/project-audit-council/`, which mirrors the Codex manifest and skill content for reliable marketplace discovery in current CLI builds.
- GitHub repo doubles as marketplace host
- plugin manifests stay next to the canonical skill content
- Codex marketplace paths stay relative and confined to the repository root

## Release model

Public releases attach two ZIP files:

- `project-audit-council-skill-v0.1.0.zip`
- `project-audit-council-plugin-v0.1.0.zip`

The skill ZIP contains only the standalone skill folder. The plugin ZIP contains the repo assets required for Codex, Claude Code, and manual skill distribution.
