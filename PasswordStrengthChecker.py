#!/usr/bin/env python3
"""Educational command-line password characteristics checker."""

import getpass
import string


def check_password(password: str) -> tuple[str, list[str]]:
    """Return a basic rating and improvement suggestions."""
    suggestions = []
    score = 0

    checks = [
        (len(password) >= 15, "Use a longer password (15+ characters is a useful goal)."),
        (any(c.islower() for c in password), "Consider including lowercase letters."),
        (any(c.isupper() for c in password), "Consider including uppercase letters."),
        (any(c.isdigit() for c in password), "Consider including numbers."),
        (any(c in string.punctuation for c in password),
         "Consider including symbols if appropriate."),
    ]

    for passed, suggestion in checks:
        if passed:
            score += 1
        else:
            suggestions.append(suggestion)

    if len(password) < 8:
        rating = "Very short"
    elif len(password) >= 15 and score >= 4:
        rating = "Good basic characteristics"
    else:
        rating = "Could be improved"

    return rating, suggestions


def main() -> None:
    print("=== PASSWORD STRENGTH CHECKER ===")
    print("Educational demo only. Do not use a real password.")
    password = getpass.getpass("Enter a fictional test password: ")

    if not password:
        print("No password entered.")
        return

    rating, suggestions = check_password(password)
    print(f"Length: {len(password)} characters")
    print(f"Basic assessment: {rating}")

    if suggestions:
        print("\nSuggestions:")
        for suggestion in suggestions:
            print(f"- {suggestion}")
    else:
        print("The basic checks passed.")

    print(
        "\nNote: This simple checker cannot reliably measure password strength. "
        "It does not check predictability, common passwords, or data breaches."
    )


if __name__ == "__main__":
    main()
