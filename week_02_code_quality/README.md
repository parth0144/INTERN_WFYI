# Week 2: Code Quality, Debugging and Tests

## What's here
- `support_report.py` categorises support messages and prints a report
- `test_support.py` the tests (normal, boundary and failure cases)
- `messages.txt` sample input
- `debugging-notes.md` Symptom / Evidence / Cause / Fix

## Setup
python3 -m venv .venv && source .venv/bin/activate
pip install pytest

## Run
python3 support_report.py messages.txt

## Test
pytest -v

## Before and after refactor
- Before: b81e2f2 original messy script
- After: c6076b2 refactored version