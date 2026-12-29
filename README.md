# Customer-Contacts-Python

A synthetic contact-cleaning demonstration with explicit consent validation, whitespace normalization and conflicting duplicate rejection. The original workbook and notebook remain unchanged. Their provenance and privacy status have not been verified; do not reuse contact details without authorization. The new script deliberately does not read or expose the original contact data.

## Reproduce

Requires Python 3.12; no external dependencies.

```sh
python analyse.py
python -m unittest discover -s tests
```

Automated checks run on GitHub Actions. Original exploratory assets are retained.
