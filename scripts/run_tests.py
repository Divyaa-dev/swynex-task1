"""Run the three validation cases and save real results. Run from the project folder."""
import csv, subprocess, sys

HEAD = "event_id,asset,service,severity,event_type,decision\n"
open("tests/T02_synthetic_missing_asset.csv", "w").write(HEAD + "SYN-0001,,Repair,low,login,allow\n")
open("tests/T03_synthetic_bad_severity.csv", "w").write(HEAD + "SYN-0002,LAB-01,Repair,critical,login,allow\n")

cases = [
    ("T01", "Normal input", "OK: 24 records -> 3 assets", "input/practice-data.csv", "output/asset-register.csv", 0),
    ("T02", "Missing or empty input", "Rejected: missing asset", "tests/T02_synthetic_missing_asset.csv", "tests/T02_out.csv", 1),
    ("T03", "Constraint violation", "Rejected: invalid severity", "tests/T03_synthetic_bad_severity.csv", "tests/T03_out.csv", 1),
]
must = {"T01": "OK: 24 records -> 3 assets", "T02": "missing asset", "T03": "invalid severity"}

log, results = [], []
for tid, name, expected, src, out, code in cases:
    cmd = [sys.executable, "scripts/build_register.py", src, out]
    p = subprocess.run(cmd, capture_output=True, text=True)
    seen = (p.stdout + p.stderr).strip()
    ok = p.returncode == code and must[tid] in seen
    log.append(f"[{tid}] python scripts/build_register.py {src} {out}\n  output: {seen}\n  exit code: {p.returncode}\n")
    results.append([tid, name, expected, seen, "pass" if ok else "fail", f"tests/test-log.txt [{tid}]"])

open("tests/test-log.txt", "w").write("\n".join(log))
with open("tests/validation-results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    w.writerows(results)
print("\n".join(log))
