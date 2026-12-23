# SWYNEX Task 1: Define Interfaces (Sensor Monitor, simulated)

## Files
- interface-spec.md: the interface specification
- validate.py: checks data against the spec
- practice-data.csv, data-dictionary.csv, mock-input.json: supplied inputs
- test-missing.csv, test-invalid.csv: synthetic test inputs
- validation-results.csv, test-output.txt: evidence

## Workflow
Supplied data -> interface spec -> validate.py -> results

## Run
    python validate.py
    python validate.py test-missing.csv
    python validate.py test-invalid.csv

## Assumptions
- Units are V, A and degC. The 0-100 range is a chosen practice limit.
- Allowed sensor and status values are those seen in the practice data.

## Limitations
- Fictional data, no real hardware.
- status has no defined link to the threshold.
- Sample rate and sample_id uniqueness are not checked.
- validate.py reads CSV only, not JSON.

## Tools
- Python 3, GitHub Desktop
- Created with help from an AI assistant (Claude)
