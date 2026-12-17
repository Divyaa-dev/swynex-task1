# SWYNEX Security Analyst Internship - Task 01: Inventory Lab Assets

Simulated lab audit on fictional (synthetic) data. No real systems were accessed.

## Tools
Python 3 (standard library only).

## Folders
- input/   original files (unchanged)
- work/    working copy and assumptions
- scripts/ build_register.py, run_tests.py
- output/  asset-register.csv (main deliverable)
- tests/   synthetic test inputs, validation-results.csv, test-log.txt

## Steps (original to output)
1. Kept the original practice-data.csv in input/.
2. Made a working copy and wrote down assumptions (work/assumptions.md).
3. Checked each record: required fields, allowed values, unique event_id.
4. Grouped records by asset and counted events by severity.
5. Ran three test cases and saved the results.

## Reproduce
From this folder:

    python scripts/run_tests.py

## Assumptions
See work/assumptions.md.

## Limitations
- Owners were not supplied, so they are marked "Not supplied".
- The register lists only assets that appear in the event data; an asset with no events would be missed.
- Allowed values for severity and decision are assumed from the data.
- "services_seen" means services appearing in events, not a confirmed list of installed services.
