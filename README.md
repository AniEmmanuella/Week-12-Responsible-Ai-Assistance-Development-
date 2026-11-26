Intermediate Week 12 — Responsible AI-Assisted Development

Project Overview

This project demonstrates responsible AI-assisted Python development using a small discount calculation module.

The exercise focuses on using AI as a supervised assistant for code review, identifying edge cases, suggesting improvements and verifying changes through automated testing.

Project Features

* Calculate discounts on individual prices.
* Apply discounts to multiple prices.
* Validate price and discount inputs.
* Reject invalid numerical values, including NaN and infinity.
* Use type hints to improve code readability.
* Automated tests using pytest.

Technologies Used

* Python
* pytest
* ChatGPT (AI-assisted code review)

Installation

Install the project dependencies:

python -m pip install -r requirements.txt

Running the Tests

Run the automated test suite:

python -m pytest -v

The final local test run completed successfully with 12 tests passed.

Responsible AI Practices

This project demonstrates:

* Providing clear context when requesting AI assistance.
* Avoiding the sharing of sensitive information.
* Reviewing AI-generated suggestions before implementation.
* Accepting or rejecting suggestions based on human judgement.
* Testing changes independently.
* Documenting AI interactions and verification results.

Project Documentation

* AI_EXERCISE.md — Exercise instructions.
* AI_USAGE_LOG.md — AI prompts, proposed output and evaluation.
* VERIFICATION_LOG.md — Testing and verification records.
* REFLECTION.md — Lessons learned from the exercise.

Conclusion

This project demonstrates how AI can support software development while keeping the developer responsible for reviewing, implementing and verifying proposed changes.