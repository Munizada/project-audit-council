# Releasing

## Versioning

- plugin version: `0.1.0`
- git tag: `v0.1.0`

## Release checklist

1. Run local validation with `python scripts/run_validation_suite.py`.
2. Build release archives with `python scripts/build_release.py`.
3. Confirm both ZIP files exist under `dist/`.
4. Push the tagged commit to `main`.
5. Publish or verify the GitHub release.
6. Confirm the `validate.yml` workflow is green.

## Local release commands

```bash
python scripts/run_validation_suite.py
python scripts/build_release.py
gh release create v0.1.0 dist/project-audit-council-skill-v0.1.0.zip dist/project-audit-council-plugin-v0.1.0.zip --repo Munizada/project-audit-council --target main --title "Project Audit Council v0.1.0" --notes-file docs/releases/v0.1.0.md
```

## CI release workflow

The repository also ships `.github/workflows/release.yml` to run the same validation suite, then build and attach both archives automatically on tag pushes that match `v*`.
