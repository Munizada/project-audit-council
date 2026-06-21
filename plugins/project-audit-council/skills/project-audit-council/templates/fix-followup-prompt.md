Use the Project Audit Council audit report as source of truth.

Fix only these selected issues:

- <issue title/severity>

Rules:

- Keep changes minimal.
- Preserve existing architecture unless the selected issue requires a small structural change.
- Do not fix unrelated issues.
- Do not install production dependencies without explicit approval.
- Add/update regression tests where practical.
- Run relevant lint/typecheck/test/build commands.
- Report changed files, commands run, results, and remaining risks.
