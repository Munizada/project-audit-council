# Database checklist

## Schema design

Check:

- primary keys
- foreign keys
- uniqueness constraints
- nullable vs required fields
- timestamps
- soft delete modeling
- ownership/tenant fields
- join table constraints
- enum/state constraints

## Integrity

Check:

- orphan risk
- cascade delete risk
- duplicate rows
- inconsistent denormalized values
- missing checks for monetary values
- time zone handling

## Migrations

Check:

- migration order
- destructive migrations
- irreversible migrations
- migration/data mismatch
- seed assumptions
- production migration safety

## Performance

Check:

- indexes for foreign keys and frequent filters
- pagination support
- N+1 query risk
- unbounded queries
- expensive joins in hot paths

## Transactions

Check multi-step flows:

- create resource + membership
- payment + ledger/balance update
- order + inventory update
- invite accept + membership creation
- role changes

These should usually be atomic.
