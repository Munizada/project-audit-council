# Synthetic benchmark report

This report is synthetic. It was derived from `benchmark/fixtures/checkout-api/`, not from a real user repository.

## Scope

- Fixture: `benchmark/fixtures/checkout-api`
- Mode: `deep`
- Commands executed: `python skills/project-audit-council/scripts/audit_probe.py --root benchmark/fixtures/checkout-api --json`

## Confirmed findings

### [High] Order update path lacks ownership enforcement

- Evidence: `src/orders.js`
- Impact: one authenticated caller could update another order if the route passed a foreign `orderId`
- Minimal fix: require tenant or owner filtering in the write path
- Regression test: assert a user cannot update an order they do not own

### [High] Reporting query is concatenated from user input

- Evidence: `src/reporting.js`
- Impact: query manipulation risk and unreliable filtering
- Minimal fix: parameterize the SQL query
- Regression test: pass a crafted status value and assert it is bound safely

### [High] Webhook replay protection is missing

- Evidence: `src/webhooks.js`
- Impact: duplicate payment events can transition the same order repeatedly
- Minimal fix: store processed event IDs and reject duplicates
- Regression test: submit the same event twice and assert the second call is ignored

## Suspicion / Needs verification

- `src/config.js` uses permissive CORS and debug logging defaults, but runtime environment evidence is missing
