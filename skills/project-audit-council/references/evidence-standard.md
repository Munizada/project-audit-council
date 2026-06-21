# Evidence standard

Every confirmed finding must be traceable.

## Acceptable evidence

- file path and relevant function/class/config name
- command output summary
- failing test name or error message
- dependency audit output
- scanner output
- route/middleware/schema relationship shown from code
- reproducible reasoning chain from source code

## Weak evidence

- generic best practice without project relevance
- assumption about production config not in repo
- "could be vulnerable" without path
- issue based only on file/folder names
- vulnerability claim from an unused dependency

Weak evidence belongs under `Suspicion / Needs verification`.

## Required fields per finding

- Title
- Severity
- Status: Confirmed / Likely / Suspicion
- File(s)
- Evidence
- Impact
- Exploit or failure scenario, when relevant
- Minimal fix
- Regression test or verification

## Secret handling

If a secret is found:

- redact the value
- identify only file path, key name pattern, and type
- recommend rotation if the secret may be real
- do not copy the secret into the report

Example:

```text
File: .env.example
Pattern: STRIPE_SECRET_KEY
Value: redacted
Risk: example value appears realistic; verify and rotate if real.
```
