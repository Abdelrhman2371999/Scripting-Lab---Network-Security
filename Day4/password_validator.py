#!/usr/bin/env python3
"""Check a password against a basic strength policy."""

import getpass
import string

MIN_LENGTH = 8


def find_problems(password: str) -> list[str]:
    """Return every rule the password breaks. An empty list means it passes."""
    rules = [
        (len(password) >= MIN_LENGTH, f"use at least {MIN_LENGTH} characters"),
        (any(c.islower() for c in password), "add a lowercase letter"),
        (any(c.isupper() for c in password), "add an uppercase letter"),
        (any(c.isdigit() for c in password), "add a digit"),
        (any(c in string.punctuation for c in password), "add a special character"),
    ]
    return [message for passed, message in rules if not passed]


def main() -> None:
    while True:
        problems = find_problems(getpass.getpass("Password to check: "))
        if not problems:
            print("Valid password.")
            return
        print("Not strong enough:")
        for problem in problems:
            print(f"  - {problem}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
