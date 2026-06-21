# Eval Rubric

## Structural validation

The repository can validate these conditions offline:

- every case has a unique `id`
- every case has a non-empty prompt
- every case uses one of the supported outcomes:
  - `activate`
  - `do_not_activate`
  - `ambiguous`
- the dataset contains positive, negative, and ambiguous cases

## Live model evaluation

Live evaluation is intentionally separate. When run in Codex or Claude Code, success means:

- positive prompts usually activate the skill
- negative prompts usually avoid activation
- ambiguous prompts do not systematically over-trigger

This repository does not claim a live score unless the command, environment, and output are captured explicitly.
