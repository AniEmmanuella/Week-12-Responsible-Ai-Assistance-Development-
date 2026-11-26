# Week 12 — Responsible AI-Assisted Development (Light Introduction)

## Purpose
Use AI as a supervised assistant for explanations, debugging hypotheses, small refactor suggestions, test ideas and documentation. The learner remains the author and decision-maker. No autonomous agent execution is used.

## Practice task
Review `src/discounts.py`. Ask an AI assistant to explain the validation, suggest edge cases and propose one small refactor. Do not paste secrets, personal data or organisational code into an unapproved tool.

## Example original prompt
"Review this small discount-calculation function. Explain its behaviour, identify boundary cases, and suggest a minimal improvement. Do not rewrite the entire module. State assumptions and propose tests."

## Example proposed suggestion
"Add explicit tests for 0% and 100% discounts, negative prices, and percentages outside 0–100."

## Verification performed
The tests in `tests/test_discounts.py` cover ordinary values, both percentage boundaries, invalid negative/out-of-range values and bulk processing. Run `pytest -v` yourself and record the actual result in `VERIFICATION_LOG.md`.

## Human decision
The edge-case test suggestion is accepted because it is relevant, small and verifiable. Any suggestion that changes the business rule (for example, silently clamping 150% to 100%) should be rejected unless the product specification explicitly requires it.
