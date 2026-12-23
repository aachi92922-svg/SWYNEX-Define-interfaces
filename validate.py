"""Check sensor readings against the interface spec. Usage: python validate.py [file.csv]"""
import csv, sys
from datetime import datetime

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
UNITS = {"voltage": "V", "current": "A", "temperature": "degC"}
STATUS = {"open", "pending", "closed"}

def check(row):
    errors = [f"missing {f}" for f in FIELDS if not (row.get(f) or "").strip()]
    if errors:
        return errors
    try:
        datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        errors.append("bad timestamp")
    if row["sensor"] not in UNITS:
        errors.append("unknown sensor")
    if row["status"] not in STATUS:
        errors.append("unknown status")
    for f in ("value", "threshold"):
        try:
            if not 0 <= float(row[f]) <= 100:
                errors.append(f"{f} out of range 0-100")
        except ValueError:
            errors.append(f"{f} is not a number")
    return errors

def main(path):
    with open(path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        print("REJECTED: no records")
        return
    good = over = 0
    for row in rows:
        errors = check(row)
        if errors:
            print(f"REJECTED {row.get('sample_id')}: {', '.join(errors)}")
        else:
            good += 1
            over += float(row["value"]) > float(row["threshold"])
    print(f"Records: {len(rows)}, accepted: {good}, rejected: {len(rows) - good}, above threshold: {over}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv")
