# Security checklist

## Secrets

Check for:

- hardcoded API keys, tokens, passwords, private keys
- real-looking values in examples
- `.env` committed accidentally
- secrets in tests, docs, Docker, CI, logs
- credentials embedded in URLs

## Authentication

Check:

- login/session flow
- password hashing
- token signing and verification
- token expiration
- refresh token storage/rotation
- session invalidation
- brute-force/rate limits
- account enumeration

## Authorization

Check:

- every state-changing route has authorization
- resource ownership is verified server-side
- admin checks happen server-side
- tenant/org/group boundaries are enforced
- role changes cannot be self-escalated
- IDOR risks from predictable IDs

## Injection

Check:

- SQL/NoSQL query construction
- shell command construction
- template injection
- eval/new Function/dynamic imports
- unsafe regex from user input
- path traversal in file access

## Web security

Check:

- XSS from dangerouslySetInnerHTML or unsanitized HTML
- CSRF for cookie-based auth
- CORS overly permissive with credentials
- cookies: HttpOnly, Secure, SameSite
- security headers
- open redirects
- SSRF through URL fetch/proxy features

## Files

Check:

- upload size/type validation
- executable uploads
- path traversal
- public storage exposure
- malware scanning expectations
- signed URL expiration

## Sensitive data

Check:

- PII in logs
- secrets in error messages
- stack traces in production
- sensitive fields returned from APIs
- insufficient redaction in audit/reporting

## Webhooks and external services

Check:

- signature verification
- timestamp/replay protection
- idempotency
- event type validation
- handling of duplicate/out-of-order events
