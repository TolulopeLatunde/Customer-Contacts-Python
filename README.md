# Cleaning customer contact records with Python

This example cleans inconsistent names and consent fields in a contact list. The script trims whitespace, validates consent values and rejects conflicting duplicates. It runs on synthetic records. The provenance and privacy status of the archived workbook and notebook are unverified.

## Run the example

Requires Python 3.12; no external dependencies.

```sh
python analyse.py
python -m unittest discover -s tests
```

GitHub Actions runs the same checks.
