# Compatibility

Compatibility claims in this project use these states:

- `Packaged`
- `Documented`
- `Validated`
- `Tested`
- `Not tested`
- `Community tested`

## Current status

| Surface | Status | Notes |
| --- | --- | --- |
| Codex plugin manifest | Validated | `.codex-plugin/plugin.json` uses the documented minimal packaging shape |
| Codex marketplace | Validated | `.agents/plugins/marketplace.json` uses repo-scoped local source paths |
| Codex public CLI commands | Documented | `codex plugin marketplace add` and `codex plugin add` are documented in current OpenAI docs |
| Claude Code plugin manifest | Validated | `.claude-plugin/plugin.json` follows the current documented plugin schema |
| Claude Code marketplace | Validated | `.claude-plugin/marketplace.json` follows the documented marketplace format |
| Claude public CLI commands | Documented | `claude plugin marketplace add` and `claude plugin install` are documented in current Anthropic docs |
| Standalone Codex skill install | Documented | `~/.agents/skills/` path from current Codex docs |
| Standalone Claude skill install | Documented | `~/.claude/skills/` path from current Claude docs |
| Simulated installer safety | Validated | Installers are covered by temp-path tests where the required shell is available |
| Activation eval dataset | Validated | Structural dataset exists; live model scoring remains a separate activity |
| Synthetic benchmark | Validated | Small unsafe fixtures and expected findings are versioned in-repo |
| Other Agent Skills-compatible tools | Not tested | The standalone skill folder is packaged, but compatibility depends on the host implementation |

## Compatibility boundaries

- This project is compatible with Codex and Claude Code packaging models.
- It is not an official plugin or marketplace entry from OpenAI or Anthropic.
- It does not claim compatibility with untested Agent Skills hosts beyond the shared `SKILL.md` convention.
