# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| 0.1.x | Yes |

## Reporting a Vulnerability

Prefer GitHub Private Vulnerability Reporting for this repository:

- https://github.com/Munizada/project-audit-council/security

Do not post active exploit details, tokens, or sensitive payloads in a public issue.

If Private Vulnerability Reporting is not available in your environment, open a minimal issue that only states that a private security report is needed and omit the exploit details.

## What to Include

Provide:

- affected version or commit
- impacted files or script paths
- reproduction steps
- expected versus actual behavior
- security impact
- any mitigation ideas you already verified

Redact secrets before sharing logs, screenshots, or stack traces.

## Scope

This repository is a skill and plugin package. Reports are especially useful when they involve:

- secret leakage in examples, docs, or manifests
- unsafe installer or release behavior
- path traversal or overwrite risks in scripts
- misleading security claims in public documentation
- prompt instructions that encourage destructive or unauthorized actions

## Responsible Disclosure

- Give maintainers reasonable time to triage and patch.
- Avoid publishing weaponized proof-of-concept material before a fix or mitigation exists.
- Use this project only on systems you are authorized to audit.

## Security Guarantees

Project Audit Council is designed to encourage safer repository audits, but it does not guarantee complete vulnerability detection or absolute security.
