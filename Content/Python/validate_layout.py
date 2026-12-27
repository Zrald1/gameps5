"""validate_layout.py -- S1 data gate: CSVs parse, counts, trap coords, balance keys.

Runs in plain system python (no unreal import):
    python Content/Python/validate_layout.py
Exit 0 = PASS, 1 = FAIL. Re-run after any Layout/ edit.
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LAYOUT = os.path.join(ROOT, "Content", "RuinedCity", "Layout")
BALANCE_H = os.path.join(ROOT, "Source", "MyProject", "Public", "URCBalanceData.h")

EXPECTED_ROWS = {
    "Districts.csv": 24, "Walls.csv": 50, "Roads.csv": 10, "Covers.csv": 6,
    "Spawns.csv": 6, "Traps.csv": 7, "Objectives.csv": 6, "Hordes.csv": 4,
}
EXPECTED_HEADERS = {
    "Districts.csv": ["id", "col", "row"],
    "Walls.csv": ["id", "district", "kind", "cx", "cz", "sx", "sz", "h", "ymin"],
    "Roads.csv": ["id", "axis", "center_c", "width", "from_c", "to_c"],
    "Covers.csv": ["id", "district", "cx", "cz", "hx", "hz", "r"],
    "Spawns.csv": ["id", "role", "name", "cx", "cz", "yaw_deg", "color"],
    "Traps.csv": ["id", "type", "name", "district", "cx", "cz", "r", "params"],
    "Objectives.csv": ["id", "label", "district", "cx", "cz", "interact_r", "prereq", "effect"],
    "Hordes.csv": ["id", "district", "home_cx", "home_cz", "wander_r", "count"],
}
# id -> (cx, cz, r) from research/html-extract.md (binding).
EXPECTED_TRAPS = {
    "TRAP_COLLAPSE": (30.0, 90.0, 3.4),
    "TRAP_GLASS": (90.0, 151.2, 4.0),
    "TRAP_GAS": (99.6, 31.2, 6.5),
    "TRAP_ELECTRIC": (150.0, 210.0, 6.8),
    "TRAP_SNIPER": (180.0, 30.0, 8.5),
    "TRAP_TRIPWIRE": (211.2, 150.0, 3.0),
    "TRAP_CRANE": (270.0, 150.0, 4.2),
}
WALL_KINDS = {"perimeter", "building", "fence", "bunker", "barrier", "blastdoor",
              "boxcar", "pillar", "prop", "overhead"}
SPAWN_ROLES = {"player", "companion", "checkpoint_respawn"}

failures = []


def fail(msg):
    failures.append(msg)
    print("FAIL " + msg)


def read_rows(name):
    path = os.path.join(LAYOUT, name)
    with open(path, "r", newline="", encoding="utf-8-sig") as fh:
        rows = [r for r in csv.DictReader(fh) if any((v or "").strip() for v in r.values())]
    hdr = rows[0].keys() if rows else []
    return list(hdr), rows


def close(a, b, eps=1e-6):
    return abs(float(a) - float(b)) <= eps


def main():
    for name, want in EXPECTED_ROWS.items():
        hdr, rows = read_rows(name)
        print("OK %s rows=%d" % (name, len(rows)))
        if len(rows) != want:
            fail("%s: want %d rows, got %d" % (name, want, len(rows)))
        for col in EXPECTED_HEADERS[name]:
            if col not in hdr:
                fail("%s: missing column %s" % (name, col))
    # Traps: exact coords.
    _, traps = read_rows("Traps.csv")
    for t in traps:
        exp = EXPECTED_TRAPS.get(t["id"])
        if exp is None:
            fail("Traps.csv: unexpected id %s" % t["id"])
            continue
        if not (close(t["cx"], exp[0]) and close(t["cz"], exp[1]) and close(t["r"], exp[2])):
            fail("Traps.csv %s: want %s, got (%s,%s,%s)" % (t["id"], exp, t["cx"], t["cz"], t["r"]))
    print("OK traps coords match html-extract")
    # Wall kinds / spawn roles valid.
    _, walls = read_rows("Walls.csv")
    for w in walls:
        if w["kind"] not in WALL_KINDS:
            fail("Walls.csv %s: bad kind %s" % (w["id"], w["kind"]))
    _, spawns = read_rows("Spawns.csv")
    for s in spawns:
        if s["role"] not in SPAWN_ROLES:
            fail("Spawns.csv %s: bad role %s" % (s["id"], s["role"]))
    print("OK wall kinds + spawn roles")
    # Balance.csv keys must exist as UPROPERTYs in URCBalanceData.h.
    with open(BALANCE_H, "r", encoding="utf-8") as fh:
        header = fh.read()
    with open(os.path.join(LAYOUT, "Balance.csv"), "r", encoding="utf-8-sig") as fh:
        keys = [ln.split(",")[0].strip() for ln in fh
                if ln.strip() and not ln.strip().startswith("#")]
    print("OK Balance.csv keys=%d" % len(keys))
    for k in keys:
        if not re.search(r"\b%s\b" % re.escape(k), header):
            fail("Balance.csv key %s not found in URCBalanceData.h" % k)
    # Horde total = 25 (HTML measured).
    _, hordes = read_rows("Hordes.csv")
    total = sum(int(h["count"]) for h in hordes)
    print("OK horde total=%d" % total)
    if total != 25:
        fail("Hordes.csv total want 25, got %d" % total)
    if failures:
        print("validate_layout: FAIL (%d)" % len(failures))
        return 1
    print("validate_layout: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
