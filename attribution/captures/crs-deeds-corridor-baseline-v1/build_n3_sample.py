#!/usr/bin/env python3
import csv
import math
import re
from collections import defaultdict
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
CAP = BASE / "attribution/captures/crs-deeds-corridor-baseline-v1"
ADDRESSES = BASE / "attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv"
WAVE1 = BASE / "attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv"
PARCELS = BASE / "tables/w44_parcels_stage8.csv"
OUT = CAP / "n3-sample-parcels.csv"

SUFFIXES = ("AVE", "ST", "PL", "DR", "PKY", "BLVD", "RD", "CT", "WAY", "TER", "LN", "CIR")
RESIDENTIAL = (
    "SHEFFIELD AVE", "MELROSE ST", "ROSCOE ST", "WELLINGTON AVE", "ALDINE AVE",
    "OAKDALE AVE", "CORNELIA AVE", "HAWTHORNE PL", "CLIFTON AVE", "NEWPORT AVE",
    "LAKEWOOD AVE", "BUCKINGHAM PL", "KENMORE AVE", "ORCHARD ST", "BRIAR PL", "SURF ST",
)


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh)


def street_segment(address):
    tokens = address.upper().split()
    idx = [i for i, t in enumerate(tokens) if t in SUFFIXES]
    if not idx:
        return None
    i = idx[-1]
    return None if i == 0 else tokens[i - 1] + " " + tokens[i]


def address_number(address):
    m = re.match(r"\s*(\d+)", address)
    return int(m.group(1)) if m else -1


def main():
    wave1 = {r["pin10"] for r in rows(WAVE1)}
    by_pin = defaultdict(list)
    for r in rows(ADDRESSES):
        seg = street_segment(r["property_address"])
        if seg in RESIDENTIAL:
            by_pin[r["pin10"]].append((seg, r["property_address"], r["pin"], int(r["tax_year"])))
    pin14 = defaultdict(set)
    ward = defaultdict(set)
    for r in rows(PARCELS):
        pin14[r["pin10"]].add(r["pin14"])
        ward[r["pin10"]].add(r["ward_precinct"])

    per_street = defaultdict(list)
    resolved = []
    for pin10 in sorted(by_pin):
        items = by_pin[pin10]
        streets = sorted({s for s, _, _, _ in items}, key=RESIDENTIAL.index)
        street = streets[0]
        chosen = sorted((a, pin, year) for s, a, pin, year in items if s == street)
        address, pin, _ = chosen[-1]
        assert len(pin14[pin10]) == 1, f"MULTI-PIN14 {pin10}"
        assert len(ward[pin10]) == 1, f"MULTI-PRECINCT {pin10}"
        resolved.append((street, address, pin10, next(iter(pin14[pin10]))))
        if len(streets) > 1:
            per_street["MULTI-STREET"].append((pin10, "|".join(streets)))

    out = []
    for street in RESIDENTIAL:
        candidates = sorted(
            ((address_number(a), a, p10, p14) for s, a, p10, p14 in resolved if s == street),
            key=lambda x: (x[0], x[1], x[2]),
        )
        remaining = [c for c in candidates if c[2] not in wave1]
        excluded = len(candidates) - len(remaining)
        if len(remaining) >= 8:
            stride = math.ceil(len(remaining) / 8)
            picks = remaining[::stride][:8]
        else:
            stride = 1
            picks = remaining
            per_street["SHORTFALL"].append((street, len(remaining)))
        for idx, c in zip(range(len(picks)), picks):
            out.append([street, c[1], c[2], c[3], idx])
        per_street["EXCLUDED"].append((street, excluded))
        per_street["STRIDE"].append((street, stride))

    assert len(out) == 128, f"SAMPLE COUNT {len(out)} != 128"
    assert len({r[2] for r in out}) == 128, "DUPLICATE PIN10 IN SAMPLE"
    assert not ({r[2] for r in out} & wave1), "WAVE1 PIN IN SAMPLE"
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["street", "address", "pin10", "pin14", "selection_index"])
        w.writerows(out)
    print("sample", len(out), "excluded_total", sum(x[1] for x in per_street["EXCLUDED"]),
          "multi_street", len(per_street["MULTI-STREET"]), "shortfall", per_street["SHORTFALL"])


if __name__ == "__main__":
    main()
