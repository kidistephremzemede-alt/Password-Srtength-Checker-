# Password-Srtength-Checker-

A beginner-friendly Python command-line project that provides basic password guidance by checking length and character variety.

## Features

- Checks password length.
- Checks for lowercase letters, uppercase letters, numbers, and symbols.
- Provides suggestions for improvement.
- Uses Python's `getpass` so typed input is not echoed in a normal terminal.
- Uses only Python's standard library.

## Requirements

- Python 3.10 or later.

## How to Run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

   ```bash
   python PasswordStrengthChecker.py
   ```

   On some systems, use `python3` instead of `python`.

## Important Security Note

This is an educational demo, not a professional password-strength estimator. Length and character variety alone cannot reliably determine strength. It does not check predictability, common passwords, or breached passwords. Use fictional test values only—never enter a real password into a project you are still developing.

## Future Improvements

- Add automated tests using Python's `unittest`.
- Improve detection of common or predictable patterns.
- Add more documentation and examples.

## Author

Created as a Python learning and GitHub portfolio project.
