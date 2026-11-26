AI Usage Log

1. AI Interaction Details

Field	Record
Date	26 November 2026
Tool/model	ChatGPT – GPT-6
Task	Review Python discount calculation code, explain its functionality, identify edge cases and suggest an improvement.
Data shared	Synthetic practice code only; no personal, confidential or credential data.
Original prompt	Review this Python discount calculation code. Explain how it works, identify three possible edge cases, and suggest one small refactoring improvement. Do not modify the code.
Verification before changes	Original test suite: 8 tests passed.

2. AI-Proposed Code Review

A. How the Code Works

The code contains two functions.

calculate_discount(price, percentage)

This function calculates the price after applying a discount.

* It accepts the original price and discount percentage.
* It checks whether the price is negative. If it is, it raises a ValueError.
* It checks whether the discount percentage is between 0 and 100. If not, it raises a ValueError.
* It calculates the discounted price and rounds the result to two decimal places.

Example:

If the original price is ₦10,000 and the discount is 20%, the result is ₦8,000.

apply_bulk_discount(prices, percentage)

This function applies the same discount to multiple prices.

* It accepts a collection of prices.
* It loops through each price.
* It calls calculate_discount() for each one.
* It returns a list containing the discounted prices.

For example, applying a 10% discount to [1000, 2000, 3000] returns [900, 1800, 2700].

B. Three Possible Edge Cases

Edge case 1: Non-numeric price

If someone passes a string instead of a number, such as "5000", the comparison price < 0 will raise a TypeError.

Edge case 2: Non-finite price

If the price is float('nan') (Not a Number), the function can return nan instead of a valid price.

Edge case 3: Invalid collection

If apply_bulk_discount() receives None instead of a collection of prices, Python raises a TypeError because None cannot be iterated over.

C. Suggested Refactoring Improvement

The AI suggested adding explicit type hints to apply_bulk_discount().

The suggested example was:

from collections.abc import Iterable
def apply_bulk_discount(
    prices: Iterable[float],
    percentage: float
) -> list[float]:
    return [calculate_discount(price, percentage) for price in prices]

This makes the function easier to understand and helps developers and code editors identify the expected input and output types.

3. Evaluation of AI Suggestions

After reviewing the AI-generated feedback, I evaluated the suggestions before deciding which ones to implement.

AI Suggestion	Decision	Reason
Add explicit type hints to apply_bulk_discount()	Accepted	Improves readability and clarifies expected inputs and outputs.
Check for non-numeric prices	Accepted	Helps prevent unexpected errors when invalid inputs are supplied.
Handle non-finite values such as NaN	Accepted	Helps prevent invalid numerical results.
Add additional validation for invalid collections	Rejected for now	Additional collection validation is outside the scope of the small improvement being implemented.

I did not automatically accept every AI suggestion. I considered the usefulness, relevance and scope of each recommendation before making my decisions.

4. Verification Record

The original project test suite was executed before implementing any AI-assisted changes.

Command used:

python -m pytest -v

Observed result: 8 tests passed.

The accepted suggestions have not yet been implemented or independently verified. Further testing will be documented after implementation.

5. Responsible AI Reflection

This exercise demonstrated how AI can support software development without replacing the developer’s judgement.

I used AI to explain existing Python code, identify possible edge cases and suggest a small refactoring improvement.

I reviewed the AI-generated suggestions instead of accepting them automatically. I also considered the importance of testing proposed changes before using them.

Only synthetic practice code was shared during the exercise. No personal information, confidential data or credentials were provided.

The exercise reinforced the importance of human supervision, privacy awareness, reviewing AI-generated suggestions and verifying code through automated tests.