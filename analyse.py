import csv
import json
from pathlib import Path

def clean(rows):
    output = {}
    for row in rows:
        key = row["customer_id"].strip()
        if not key:
            raise ValueError("Missing customer identifier")
        consent = row["contact_allowed"].strip().lower()
        if consent not in {"yes", "no"}:
            raise ValueError("Unknown consent")
        item = {"customer_id": key, "name": " ".join(row["name"].split()), "contact_allowed": consent}
        if key in output and output[key] != item:
            raise ValueError("Conflicting duplicate")
        output[key] = item
    return [output[k] for k in sorted(output)]

if __name__ == "__main__":
    rows = [{"customer_id":"demo-1","name":" Example  Person ","contact_allowed":"no"}]
    print(json.dumps(clean(rows), indent=2))
