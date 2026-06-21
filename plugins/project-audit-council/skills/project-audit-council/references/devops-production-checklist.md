# DevOps and production readiness checklist

## Environment

Check:

- `.env.example` exists and is complete
- required env vars are documented
- safe defaults for local development
- production secrets are not committed
- config validation at startup

## Build and start

Check:

- build command
- start command
- migration command
- seed command
- healthcheck command/endpoint
- graceful shutdown

## CI/CD

Check:

- lint/test/build in CI
- dependency audit in CI
- secret scanning in CI
- branch protection expectations
- deployment workflow safety
- environment separation

## Docker/containers

Check:

- non-root user
- small base image
- pinned base versions
- no secrets baked into image
- healthcheck
- correct exposed ports
- `.dockerignore`

## Runtime hardening

Check:

- rate limiting
- security headers
- CORS
- logging/observability
- error reporting
- backup/recovery assumptions
- data retention
- monitoring/alerts

## Release readiness labels

Use:

- Ready
- Nearly ready
- Risky
- Not ready
- Unknown due to missing evidence
