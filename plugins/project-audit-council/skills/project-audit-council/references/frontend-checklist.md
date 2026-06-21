# Frontend checklist

## Routing and auth

Check:

- protected routes actually require auth
- redirects are safe
- loading state does not expose private content
- client-side guards are not treated as server-side security
- role/admin UI does not imply real authorization

## API client

Check:

- base URL handling
- environment variable usage
- error handling
- retry behavior
- timeout behavior
- token handling
- sensitive data not stored unsafely

## Forms

Check:

- client validation mirrors server constraints
- server errors are displayed meaningfully
- disabled buttons are not the only duplicate-submission protection
- amounts/currency/date inputs are normalized safely

## Data and mocks

Check:

- mock data not used in production paths accidentally
- fallback data does not hide API failures
- stale local state does not override server truth

## UI resilience

Check:

- loading/empty/error states
- not-found states
- permission denied states
- offline/network failure behavior
- accessibility basics

## Security

Check:

- no dangerouslySetInnerHTML without sanitization
- no secrets in frontend environment
- no private API keys bundled into client
- no sensitive data in console logs
