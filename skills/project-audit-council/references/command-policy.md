# Command policy

Run only safe commands during an audit unless the user explicitly approves otherwise.

## Safe commands

Generally safe:

- read-only file listing and search
- package script discovery
- lint/typecheck/test/build commands that do not deploy or write external state
- dependency audits that do not modify lockfiles
- local scanner commands when already installed
- dry-run commands

## Ask or skip

Ask before running:

- commands that install new tools globally
- commands that run migrations against a real database
- commands that seed, reset, truncate, or drop data
- commands that deploy
- commands that call payment, email, SMS, or production APIs
- commands that require credentials
- commands that may take a very long time
- fuzzing or load testing

## Never during audit without explicit user request

- `rm -rf` against project paths
- force pushing, rewriting git history, deleting branches
- deleting migrations or lockfiles
- modifying `.env` secrets
- publishing packages
- rotating production credentials
- deploying or restarting production services

## Command reporting

For every command run, report:

- command
- working directory
- result: passed, failed, skipped, unavailable
- important output summary
- whether failure blocks development, CI, or production
