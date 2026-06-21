# Activation Evals

This directory contains structural eval fixtures for Project Audit Council.

The dataset is designed to answer one narrow question: given a prompt, should this skill activate automatically, stay inactive, or be treated as ambiguous and require model judgment?

What this directory does:

- validates the trigger boundary described in `skills/project-audit-council/SKILL.md`
- keeps positive, negative, and ambiguous prompts under version control
- provides a stable dataset for static checks and future live eval runs

What this directory does not do:

- it does not prove that a live Codex or Claude Code run happened
- it does not claim accuracy metrics by itself
- it does not replace manual prompt review

Use `python -m unittest tests.test_eval_dataset -v` for the structural check.
