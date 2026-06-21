# Dependency and supply-chain checklist

## Package managers

Check:

- lockfile exists
- lockfile matches package manager
- multiple lockfiles conflict
- package manager version is documented
- install scripts are expected

## Vulnerabilities

Use native audit commands when safe and available:

- npm audit
- pnpm audit
- yarn npm audit or equivalent
- bun audit when available
- composer audit
- pip-audit
- cargo audit
- govulncheck
- trivy fs

Separate:

- runtime dependencies
- dev/test dependencies
- reachable vs not clearly reachable

## Suspicious packages

Check:

- typo-squatting names
- unused dependencies
- packages with postinstall scripts
- packages with broad permissions
- abandoned packages in critical paths
- dependencies pinned to git URLs or branches

## Versioning risk

Check:

- overly broad ranges
- no lockfile
- stale lockfile
- mixed package managers
- dependency in runtime that should be dev-only
