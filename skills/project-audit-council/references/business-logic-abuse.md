# Business logic abuse checklist

Business logic bugs are often worse than technical scanner findings.

## Ownership and tenant boundaries

Ask:

- Can user A read user B's object by changing an ID?
- Can a member of one workspace access another workspace?
- Can a normal member perform owner/admin actions?
- Are list endpoints filtered by user/org/tenant?
- Are mutation endpoints checking ownership, not just authentication?

## State machines

Check whether users can skip required states:

- draft -> paid without validation
- pending -> completed by wrong actor
- cancelled -> active again unexpectedly
- rejected -> approved without review

## Payments, balances, and credits

Check:

- duplicate confirmation
- race conditions
- replayed webhooks
- user-controlled amount/currency/status
- missing transaction boundaries
- negative balances
- refund without ownership check
- payment marked complete before provider confirmation

## Invitations, memberships, roles

Check:

- invite reuse and expiration
- role escalation
- removing the last owner
- adding users to another organization
- accepting an invite meant for another email/account

## Rate and quota abuse

Check:

- actions missing rate limits
- free tier quota bypass
- creating infinite resources
- retry loops causing external costs

## Client trust boundaries

Check:

- server trusting client-computed totals
- server trusting client role/admin flag
- hidden frontend-only restrictions
- validation only on frontend

## Required output

For each abuse case, include:

- actor
- precondition
- action
- expected protection
- observed gap
- impact
- minimal fix
- regression test idea
