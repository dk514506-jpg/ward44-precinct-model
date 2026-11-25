#!/usr/bin/env python3
"""CHARGE-ATTR-CLUSTER-PORTFOLIO-v1 build.

Compute-only, deterministic, no network. Reads the four pinned frozen captures,
emits the cluster-collapsed portfolio table plus companion registers.

Rules implemented (see charge): R1 exact-key clustering with AMENDMENT-1 A1
modal/latest/tiebreak selection; R2 class precedence NO-ADDRESS > CLUSTERED >
SOLO-ADDRESS; R3 multi-address flag + companion register; R4 exact owner
strings deduped within cluster; R5 CERTIFIED-stage dollars with per-pin10-YEAR
artifact exclusion (A3, never whole-pin); R6 address-derived owner screen;
R7 no interpretation.
"""
import csv
import os
import re
import sys
from collections import defaultdict, Counter
from decimal import Decimal

# ---------------------------------------------------------------- paths
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE

E1_CSV = os.path.join(ROOT, "attribution/captures/e1-mailing-address-supplement.csv")
OY_CSV = os.path.join(ROOT, "dossier-2e/dossier-work/d-ownership/owner_year.csv")
RED_CSV = os.path.join(ROOT, "dossier-2e/dossier-work/d-ownership/appeal_reductions.csv")
ART_CSV = os.path.join(ROOT, "attribution/analysis/top20-reductions-v2/artifact-register.csv")


def key_of(row):
    """R1 byte-exact concatenation, no normalization/case-folding/trim."""
    return (row["mail_address_full"] + "|" + row["mail_address_city_name"]
            + "|" + row["mail_address_zipcode_1"])


def full_empty(row):
    return row["mail_address_full"].strip() == ""


def modal_key(rows):
    """A1: modal key among rows; ties broken lexicographically ascending."""
    c = Counter(key_of(r) for r in rows)
    best = max(c.values())
    return sorted(k for k, v in c.items() if v == best)[0]


def select_primary(rows):
    """Return the cluster address_key, or None if NO-ADDRESS.

    A1: latest year's modal key (modal ties -> lexicographic asc).
    A2(b): if the latest year is entirely empty-keyed but the pin has
    non-empty history, fall back to the modal key of the latest NON-EMPTY
    year. An empty key is never rendered as a street-address cluster.
    """
    if all(full_empty(r) for r in rows):
        return None  # NO-ADDRESS (cluster_id handled by caller)
    latest = max(r["year"] for r in rows)
    latest_rows = [r for r in rows if r["year"] == latest]
    if all(full_empty(r) for r in latest_rows):
        nonempty_years = sorted(
            {r["year"] for r in rows if not full_empty(r)}
        )
        fy = nonempty_years[-1]
        fy_rows = [r for r in rows if r["year"] == fy and not full_empty(r)]
        return modal_key(fy_rows)
    return modal_key(latest_rows)


# ---------------------------------------------------------------- load E1
e1_by_pin = defaultdict(list)
with open(E1_CSV, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        e1_by_pin[row["pin10"]].append(row)

# ---------------------------------------------------------------- owner names per pin
pin_owners = defaultdict(set)
with open(OY_CSV, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["owner_name_status"] == "BLANK":
            continue
        pin_owners[row["pin10"]].add(row["owner_name"])

# ---------------------------------------------------------------- CERTIFIED dollars + year span
cert_dollars = {}          # (pin, year) -> Decimal
cert_by_pin = defaultdict(list)  # pin -> [(year, Decimal), ...]
pin_years = defaultdict(set)
with open(RED_CSV, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        pin_years[row["pin10"]].add(row["year"])
        if row["stage"] == "CERTIFIED":
            k = (row["pin10"], row["year"])
            if k in cert_dollars:
                sys.exit("STOP: multiple CERTIFIED rows for %s (R5)" % (k,))
            dol = Decimal(row["reduction_dollars"] or "0")
            cert_dollars[k] = dol
            cert_by_pin[row["pin10"]].append((row["year"], dol))

# ---------------------------------------------------------------- artifact pin10-years (per-YEAR, A3)
artifact = set()
with open(ART_CSV, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        artifact.add((row["pin10"], row["year"]))

# ---------------------------------------------------------------- per-pin assignment
STR_RE = re.compile(r"^\d+ [NSEW ]")

pin_primary = {}
pin_keycount = {}
pin_keys = {}
pin_class = {}
for pin, rows in e1_by_pin.items():
    keys = {key_of(r) for r in rows}
    pin_keys[pin] = keys
    pin_keycount[pin] = len(keys)
    primary = select_primary(rows)
    pin_primary[pin] = primary

# class precedence: NO-ADDRESS first, else CLUSTERED vs SOLO-ADDRESS
primary_counts = Counter(p for p in pin_primary.values() if p is not None)
for pin in e1_by_pin:
    if pin_primary[pin] is None:
        pin_class[pin] = "NO-ADDRESS"
    elif primary_counts[pin_primary[pin]] > 1:
        pin_class[pin] = "CLUSTERED"
    else:
        pin_class[pin] = "SOLO-ADDRESS"

# cluster_id: 'NO-ADDRESS' for no-address group, else the primary key
def cluster_id_of(pin):
    p = pin_primary[pin]
    return "NO-ADDRESS" if p is None else p

# ---------------------------------------------------------------- deliverable 1: pin10_cluster_map
with open(os.path.join(OUT, "pin10_cluster_map.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["pin10", "cluster_id", "address_key", "multi_address_flag", "address_key_count"])
    for pin in sorted(e1_by_pin):
        primary = pin_primary[pin]
        cid = cluster_id_of(pin)
        addr = "" if primary is None else primary
        flag = "MULTI" if pin_keycount[pin] > 1 else "SINGLE"
        w.writerow([pin, cid, addr, flag, pin_keycount[pin]])

# ---------------------------------------------------------------- cluster aggregation
clusters = defaultdict(lambda: {"pins": []})
for pin in e1_by_pin:
    clusters[cluster_id_of(pin)]["pins"].append(pin)

cluster_rows = []
recon_cluster_sum = Decimal(0)
excluded_total = 0
street_clusters = 0
none_clusters = 0
owner_strings_street = set()
owner_strings_all = set()

for cid in sorted(clusters):
    pins = clusters[cid]["pins"]
    pins_sorted = sorted(pins)
    # owners (R4): exact strings, deduped within cluster, sorted
    owners = set()
    for p in pins:
        owners |= pin_owners.get(p, set())
    owners_sorted = sorted(owners)
    owner_strings_all |= owners
    owners_join = "; ".join(owners_sorted)
    # R6 street pattern screen
    flagged = [o for o in owners_sorted if STR_RE.match(o)]
    owner_strings_street.update(flagged)
    sflag = "STREET" if flagged else "NONE"
    if sflag == "STREET":
        street_clusters += 1
    else:
        none_clusters += 1
    # R5 dollars per member pin10-year, per-YEAR artifact exclusion (A3)
    red = Decimal(0)
    excluded = 0
    years = set()
    for p in pins:
        years |= pin_years.get(p, set())
        for yy, dol in cert_by_pin.get(p, []):
            if (p, yy) in artifact:
                excluded += 1
                continue
            red += dol
    recon_cluster_sum += red
    excluded_total += excluded
    first_year = min(years) if years else ""
    last_year = max(years) if years else ""
    addr = "" if cid == "NO-ADDRESS" else cid
    cluster_rows.append([
        cid, addr, len(pins), len(owners_sorted), owners_join,
        f"{red:.2f}", excluded, first_year, last_year, sflag,
    ])

with open(os.path.join(OUT, "cluster_portfolio.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["cluster_id", "address_key", "pin10_count", "owner_name_count",
                "owner_names", "reduction_certified_dollars", "excluded_pin_years",
                "first_year", "last_year", "street_pattern_flag"])
    for r in cluster_rows:
        w.writerow(r)

# ---------------------------------------------------------------- deliverable 3: multi_address_register
multi_rows = []
for pin in sorted(e1_by_pin):
    primary = pin_primary[pin]
    if primary is None:
        continue  # NO-ADDRESS has no primary and no alternates
    for alt in sorted(pin_keys[pin] - {primary}):
        multi_rows.append([pin, pin_keycount[pin], primary, alt])

with open(os.path.join(OUT, "multi_address_register.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["pin10", "address_key_count", "primary_address_key", "alternate_address_key"])
    for r in multi_rows:
        w.writerow(r)

# ---------------------------------------------------------------- deliverable 4: no_address_register
no_addr_pins = sorted(p for p in e1_by_pin if pin_primary[p] is None)
no_addr_rows = []
for pin in no_addr_pins:
    years = sorted(pin_years.get(pin, set()))
    no_addr_rows.append([
        pin, pin_keycount[pin], len(e1_by_pin[pin]),
        years[0] if years else "", years[-1] if years else "",
    ])

with open(os.path.join(OUT, "no_address_register.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["pin10", "address_key_count", "e1_row_count", "first_year", "last_year"])
    for r in no_addr_rows:
        w.writerow(r)

# ---------------------------------------------------------------- census / reconciliation to stdout
class_census = Counter(pin_class.values())
unclassified = len(e1_by_pin) - sum(class_census.values())
total_cert = sum(cert_dollars.values(), Decimal(0))
artifact_cert = sum((cert_dollars[k] for k in artifact if k in cert_dollars), Decimal(0))
target = total_cert - artifact_cert
delta = recon_cluster_sum - target

print("PINS=%d" % len(e1_by_pin))
print("CLASS_CLUSTERED=%d" % class_census.get("CLUSTERED", 0))
print("CLASS_SOLO=%d" % class_census.get("SOLO-ADDRESS", 0))
print("CLASS_NOADDR=%d" % class_census.get("NO-ADDRESS", 0))
print("UNCLASSIFIED=%d" % unclassified)
print("CLUSTER_COUNT=%d" % len(cluster_rows))
print("MULTI_REGISTER_ROWS=%d" % len(multi_rows))
print("NOADDR_REGISTER_ROWS=%d" % len(no_addr_rows))
print("CERT_ROWS=%d" % len(cert_dollars))
print("TOTAL_CERT=%s" % f"{total_cert:.2f}")
print("ARTIFACT_CERT=%s" % f"{artifact_cert:.2f}")
print("TARGET_UNIVERSE_MINUS_ARTIFACT=%s" % f"{target:.2f}")
print("CLUSTER_SUM=%s" % f"{recon_cluster_sum:.2f}")
print("RECON_DELTA=%s" % f"{delta:.2f}")
print("EXCLUDED_PIN_YEARS_TOTAL=%d" % excluded_total)
print("STREET_CLUSTERS=%d" % street_clusters)
print("NONE_CLUSTERS=%d" % none_clusters)
print("DISTINCT_OWNER_STRINGS=%d" % len(owner_strings_all))
print("FLAGGED_OWNER_STRINGS=%d" % len(owner_strings_street))
# top 10 clusters by pin10_count (numbers only)
top = sorted(cluster_rows, key=lambda r: (-r[2], r[0]))[:10]
print("TOP10_BY_PIN10_COUNT:")
for r in top:
    print("  cluster_id=%s pin10_count=%d owner_name_count=%d" % (r[0], r[2], r[3]))

if delta != 0:
    print("STOP: RECONCILIATION-DELTA-STOP (delta=%s)" % delta)
    sys.exit(2)
if unclassified != 0 or sum(class_census.values()) != len(e1_by_pin):
    print("STOP: class census does not reconcile")
    sys.exit(3)
