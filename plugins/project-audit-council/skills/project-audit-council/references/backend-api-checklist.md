# Backend/API checklist

## Routes and handlers

Check:

- route inventory
- public vs protected routes
- auth middleware order
- authorization per route
- request validation
- response shape consistency
- HTTP status codes
- error handling
- input size limits

## Validation

Check:

- server-side validation exists for all external input
- validation is shared/reused where appropriate
- enums are constrained
- numbers have min/max
- strings have length and format limits
- IDs are validated
- unknown fields are rejected or ignored intentionally

## Data writes

Check:

- transaction boundaries for multi-step writes
- idempotency for repeated requests
- race conditions
- retries
- conflict handling
- optimistic/pessimistic locking where needed

## Webhooks

Check:

- signature verification
- event source validation
- idempotency keys
- duplicate event handling
- event ordering
- partial failure handling

## API surface

Check:

- pagination on list endpoints
- filtering/sorting allowlists
- N+1 risk
- sensitive fields excluded
- consistent error format
- OpenAPI/schema docs if expected

## Operational behavior

Check:

- structured logging
- request IDs/correlation IDs
- no sensitive logging
- healthcheck endpoint
- graceful shutdown
- timeout handling
