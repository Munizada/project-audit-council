# Changelog

## [Unreleased]

### Added

- stdlib unit tests for the audit probe, repository validator, release archive, eval dataset, benchmark manifest, and installers
- structural activation eval dataset
- synthetic benchmark fixtures with known expected findings
- additional public invocation and report examples
- deterministic packaging sync and one-command validation entrypoint

### Changed

- hardened `audit_probe.py` with structured warnings, deterministic output, and explicit command risk categories
- expanded `validate_repo.py` with recursive packaged-skill comparison and stronger metadata checks
- aligned CI workflows to use the shared validation suite

## [0.1.0] - 2026-06-20

### Added

- Initial public Agent Skill.
- Codex plugin packaging.
- Claude Code plugin packaging.
- Plugin marketplaces.
- Evidence-based multi-pass audit workflow.
- Security and architecture references.
- Safe repository discovery probe.
- Validation workflows.
- Installation scripts.
- Community documentation.
