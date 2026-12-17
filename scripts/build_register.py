"""Build an asset register from an event CSV.  Usage: python build_register.py INPUT OUTPUT"""
import csv, sys
from collections import Counter

FIELDS = ["event_id", "asset", "service", "severity", "event_type", "decision"]
ALLOWED = {"severity": {"low", "medium", "high"}, "decision": {"allow", "deny", "review"}}

def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"header must be {FIELDS}")
        rows = list(reader)
    if not rows:
        raise ValueError("input has no records")
    seen = set()
    for line, row in enumerate(rows, start=2):
        for name in FIELDS:
            if not (row[name] or "").strip():
                raise ValueError(f"line {line}: missing {name}")
        for name, values in ALLOWED.items():
            if row[name] not in values:
                raise ValueError(f"line {line}: invalid {name} '{row[name]}'")
        if row["event_id"] in seen:
            raise ValueError(f"line {line}: duplicate event_id {row['event_id']}")
        seen.add(row["event_id"])
    return rows

def build(rows):
    register = []
    for asset in sorted({r["asset"] for r in rows}):
        own = [r for r in rows if r["asset"] == asset]
        sev = Counter(r["severity"] for r in own)
        register.append({
            "asset": asset,
            "owner": "Not supplied",
            "services_seen": "; ".join(sorted({r["service"] for r in own})),
            "total_events": len(own),
            "high": sev["high"], "medium": sev["medium"], "low": sev["low"],
            "source_event_ids": "; ".join(r["event_id"] for r in own),
        })
    return register

if __name__ == "__main__":
    try:
        register = build(load(sys.argv[1]))
    except ValueError as e:
        sys.exit(f"ERROR: {e}")
    with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=register[0].keys())
        w.writeheader()
        w.writerows(register)
    print(f"OK: {sum(r['total_events'] for r in register)} records -> {len(register)} assets")
