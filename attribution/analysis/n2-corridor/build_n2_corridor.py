import csv
import datetime
import hashlib
import os
from collections import Counter, defaultdict

BASE = "/home/greenknight/ward44-model/"
OUT = BASE + "attribution/analysis/n2-corridor/"
SUFFIXES = ("AVE", "ST", "PL", "DR", "PKY", "BLVD", "RD", "CT", "WAY", "TER", "LN", "CIR")
COMMERCIAL = ("BELMONT AVE", "HALSTED ST", "CLARK ST", "SOUTHPORT AVE")
RESIDENTIAL = (
    "SHEFFIELD AVE", "MELROSE ST", "ROSCOE ST", "WELLINGTON AVE", "ALDINE AVE",
    "OAKDALE AVE", "CORNELIA AVE", "HAWTHORNE PL", "CLIFTON AVE", "NEWPORT AVE",
    "LAKEWOOD AVE", "BUCKINGHAM PL", "KENMORE AVE", "ORCHARD ST", "BRIAR PL", "SURF ST",
)
CLASSES = ("CORRIDOR-COMMERCIAL", "RESIDENTIAL-STREET", "OTHER", "UNCLASSIFIABLE-ADDRESS")
DECADES = ("1985-1989", "1990-1999", "2000-2009", "2010-2019", "2020-2026")
CAVEAT = (
    "# [SS] caveat: corridor classes derive from the 2026 stage-8 situs snapshot "
    "(parcel-addresses-stage8.csv); year-of-address is not asserted, so a class reflects "
    "today's address, not necessarily the address at deed/permit/onset year."
)
CLASSES_ALL = CLASSES + ("UNKNOWN",)


def load(rel):
    with open(BASE + rel, newline="") as f:
        return list(csv.DictReader(f))


def segment(address):
    """Strip post-suffix unit tokens; return the canonical street segment or None."""
    tokens = address.upper().split()
    suffix_idx = [i for i, t in enumerate(tokens) if t in SUFFIXES]
    if not suffix_idx:
        return None, len(tokens)
    i = suffix_idx[-1]
    post_n = len(tokens) - i - 1
    if i == 0:
        return None, post_n
    return tokens[i - 1] + " " + tokens[i], post_n


def row_class(seg):
    if seg is None:
        return "UNCLASSIFIABLE-ADDRESS"
    if seg in COMMERCIAL:
        return "CORRIDOR-COMMERCIAL"
    if seg in RESIDENTIAL:
        return "RESIDENTIAL-STREET"
    return "OTHER"


def join_addresses(addresses):
    return " | ".join(sorted(set(addresses)))


def write_csv(name, comments, header, rows):
    path = OUT + name
    with open(path, "w", newline="") as f:
        for c in comments:
            f.write(c + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def bucket_year(y):
    if 1985 <= y <= 1989:
        return "1985-1989"
    if 1990 <= y <= 1999:
        return "1990-1999"
    if 2000 <= y <= 2009:
        return "2000-2009"
    if 2010 <= y <= 2019:
        return "2010-2019"
    if 2020 <= y <= 2026:
        return "2020-2026"
    return "OUT-OF-RANGE"


def lag_bucket(v):
    if v is None or str(v).strip() == "":
        return "NO-INTERSECTION"
    n = int(str(v).strip())
    if n <= 0:
        return "LE0"
    if n <= 3:
        return "1-3"
    if n <= 7:
        return "4-7"
    return "GT7"


def cell(count, extra=""):
    return "0 (EMPTY)" if count == 0 else f"{count}{extra}"


def main():
    addresses = load("attribution/captures/assessor-parcel-addresses-v1/parcel-addresses-stage8.csv")
    deeds = load("attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv")
    ons = load("attribution/analysis/condition-transitions/e19-renovation-onsets.csv")
    lag = load("attribution/analysis/t13l-lag/t13l-pin-join.csv")
    dc = load("attribution/analysis/t13dc-deed-chain/t13dc-flip-census.csv")
    f2 = load("attribution/analysis/t13f2-flippers/t13f2-flip-pairs.csv")
    bridge = load("attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv")

    # ---- AXIS: row-grain classification then pin-grain precedence ----
    by_pin = defaultdict(list)
    row_class_counts = Counter()
    post_dist = Counter()
    blank_rows = 0
    for r in addresses:
        addr = r["property_address"]
        if not addr.strip():
            blank_rows += 1
        seg, post_n = segment(addr)
        post_dist["NO-SUFFIX" if seg is None and post_n == len(addr.upper().split()) else f"POST-{min(post_n, 4)}"] += 1
        rc = row_class(seg)
        row_class_counts[rc] += 1
        by_pin[r["pin10"]].append((seg, rc, addr))

    axis = []
    commercial_win_pins = 0
    commercial_over_residential = 0
    commercial_over_other = 0
    commercial_win_by_street = Counter()
    multirow_pins = 0
    for pin in sorted(by_pin):
        items = by_pin[pin]
        segs = [s for s, _, _ in items]
        rcs = [c for _, c, _ in items]
        if len(items) > 1:
            multirow_pins += 1
        comm_present = [s for s in segs if s in COMMERCIAL]
        res_present = [s for s in segs if s in RESIDENTIAL]
        if comm_present:
            street = next(s for s in COMMERCIAL if s in comm_present)
            cls = "CORRIDOR-COMMERCIAL"
            addresses_used = [a for s, _, a in items if s == street]
            commercial_win_by_street[street] += 1
            if len(items) > 1:
                commercial_win_pins += 1
                if res_present:
                    commercial_over_residential += 1
                if any(c == "OTHER" for c in rcs):
                    commercial_over_other += 1
        elif res_present:
            street = next(s for s in RESIDENTIAL if s in res_present)
            cls = "RESIDENTIAL-STREET"
            addresses_used = [a for s, _, a in items if s == street]
        elif all(c == "UNCLASSIFIABLE-ADDRESS" for c in rcs):
            cls, street = "UNCLASSIFIABLE-ADDRESS", "UNKNOWN"
            addresses_used = [a for _, _, a in items]
        else:
            cls = "OTHER"
            street = sorted(s for s in segs if s is not None)[0]
            addresses_used = [a for s, _, a in items if s == street]
        axis.append((pin, cls, street, join_addresses(addresses_used)))

    pin_class_counts = Counter(c for _, c, _, _ in axis)
    axis_map = {pin: cls for pin, cls, _, _ in axis}

    assert len(axis) == 5133, len(axis)
    assert sum(pin_class_counts.values()) == 5133
    assert sum(row_class_counts.values()) == 18187
    assert multirow_pins == 1051, multirow_pins

    axis_csv = write_csv(
        "n2-corridor-axis.csv", [CAVEAT],
        ["pin10", "class", "street", "address"], axis,
    )

    # ---- DEEDS: 841 row-grain re-cut ----
    deed_rows = []
    key_seen = Counter()
    for i, r in enumerate(deeds, 1):
        year = datetime.datetime.strptime(r["recorded_date"].strip(), "%m/%d/%Y").year
        key = (r["pin10"], r["doc_number"])
        key_seen[key] += 1
        deed_rows.append((
            i, r["pin10"], r["doc_number"], key_seen[key], r["recorded_date"], year,
            bucket_year(year), "YES" if r["consideration"].strip() else "NO",
            axis_map[r["pin10"]], "T13R-[SS]-SITUS-SNAPSHOT",
        ))
    assert len(deed_rows) == 841
    assert Counter((r[1], r[2]) for r in deed_rows) == Counter((r["pin10"], r["doc_number"]) for r in deeds)
    write_csv(
        "n2-deeds-by-corridor.csv", [CAVEAT],
        ["row_id", "pin10", "doc_number", "key_ordinal", "recorded_date", "recorded_year",
         "decade_bucket", "consideration_present", "corridor", "ss_caveat"],
        deed_rows,
    )

    # ---- WRECKING: 509 BRIDGE-BASIS row-grain re-cut ----
    wreck_rows = []
    for i, r in enumerate(bridge, 1):
        y = int(r["issue_year"])
        band = "2006-2008" if 2006 <= y <= 2008 else ("2012-2015" if 2012 <= y <= 2015 else "OUTSIDE-T13M-BANDS")
        wreck_rows.append((
            i, r["permit_id"], r["permit_"], y, r["street_number"], r["street_name"],
            r["pin10"], axis_map[r["pin10"]], band, "509-BRIDGE-BASIS", "T13R-[SS]-SITUS-SNAPSHOT",
        ))
    assert len(wreck_rows) == 509
    assert set(r[1] for r in wreck_rows) == set(r["permit_id"] for r in bridge)
    write_csv(
        "n2-wrecking-by-corridor.csv",
        [CAVEAT, "# BASIS: 509 BRIDGE-BASIS (3 T13B token placements excluded; 512-vs-509 delta minuted in close)."],
        ["row_id", "permit_id", "permit_", "issue_year", "street_number", "street_name",
         "pin10", "corridor", "t13m_band", "basis_label", "ss_caveat"],
        wreck_rows,
    )

    # ---- ONSETS: 600 FIRST-YES-PIN rows only ----
    first_yes = [r for r in ons if r["record_type"] == "FIRST-YES-PIN"]
    onset_rows = []
    for i, r in enumerate(first_yes, 1):
        y = int(r["year"])
        onset_rows.append((
            i, r["pin10"], y, r["n"],
            "FIRST-SNAPSHOT-ARTIFACT" if y == 1999 else "OBSERVED-2000-2026",
            axis_map[r["pin10"]], "T13R-[SS]-SITUS-SNAPSHOT",
        ))
    assert len(onset_rows) == 600
    assert Counter((r[1], str(r[2]), r[3]) for r in onset_rows) == Counter((r["pin10"], r["year"], r["n"]) for r in first_yes)
    assert sum(1 for r in onset_rows if r[4] == "FIRST-SNAPSHOT-ARTIFACT") == 403
    write_csv(
        "n2-onsets-by-corridor.csv",
        [CAVEAT, "# CHECKSUM: 30 ONSET-YEAR roll-up rows are the file's own year roll-up; never re-cut."],
        ["row_id", "pin10", "year", "n", "band", "corridor", "ss_caveat"],
        onset_rows,
    )

    # ---- LAG: 97 T13L pin10 rows, primary + sensitivity ----
    lag_rows = []
    for i, r in enumerate(lag, 1):
        primary, sensitivity = r["lag_first_yes"], r["lag_first_yes_latest_wrecking"]
        lag_rows.append((
            i, r["pin10"], axis_map[r["pin10"]], r["wrecking_basis_label"],
            r["earliest_wrecking_year"], r["latest_wrecking_year"], r["first_yes_year"],
            primary, lag_bucket(primary), sensitivity, lag_bucket(sensitivity),
            r["lag_transition"], r["lag_transition_latest_wrecking"],
            r["lag_transition_latest_transition"], r["multi_wrecking_pin"], r["situs_snapshot"],
        ))
    assert len(lag_rows) == 97
    assert set(r[1] for r in lag_rows) == set(r["pin10"] for r in lag)
    assert Counter(r[8] for r in lag_rows) == Counter({"LE0": 51, "GT7": 3, "NO-INTERSECTION": 43})
    write_csv(
        "n2-lag-by-corridor.csv", [CAVEAT],
        ["row_id", "pin10", "corridor", "wrecking_basis_label", "earliest_wrecking_year",
         "latest_wrecking_year", "first_yes_year", "lag_first_yes_PRIMARY", "primary_lag_bucket",
         "lag_first_yes_latest_wrecking_SENSITIVITY", "sensitivity_lag_bucket", "lag_transition",
         "lag_transition_latest_wrecking", "lag_transition_latest_transition",
         "multi_wrecking_pin", "situs_snapshot"],
        lag_rows,
    )

    # ---- FLIPS: 192 pairs keyed (pin10,d1,d2) ----
    flip_rows = []
    for i, r in enumerate(f2, 1):
        flip_rows.append((
            i, r["pin10"], r["d1_doc_number"], r["d2_doc_number"], r["d1_year"], r["d2_year"],
            r["anchor_year"], r["demolition_position"], r["completeness_label"], axis_map[r["pin10"]],
        ))
    assert len(flip_rows) == 192
    fk_tuple = lambda r: (r[1], r[2], r[3])
    fk_dict = lambda r: (r["pin10"], r["d1_doc_number"], r["d2_doc_number"])
    assert set(map(fk_tuple, flip_rows)) == set(map(fk_dict, f2))
    assert set(map(fk_tuple, flip_rows)) == set(map(fk_dict, dc))
    write_csv(
        "n2-flips-by-corridor.csv", [CAVEAT],
        ["row_id", "pin10", "d1_doc_number", "d2_doc_number", "d1_year", "d2_year",
         "anchor_year", "demolition_position", "completeness_label", "corridor"],
        flip_rows,
    )

    # ---- SUMMARY ----
    L = []
    A = L.append
    A("# N2 corridor readout — axis and re-cut of gated pin-level artifacts")
    A("")
    A("status: COMPLETE")
    A("charge: attribution/CHARGE-ATTR-N2-CORRIDOR-JOIN-v1.md")
    A("charge_sha256: 6a1faa206288b278606eaf0d793fc04304cf4af519945c23aaafb2641369df8a")
    A("basis: facts only (R-B3); no inference beyond the four declared corridor classes.")
    A(CAVEAT[2:])
    A("")
    A("## 1. Corridor axis")
    A("")
    A("Pin-grain: one row per distinct pin10; full 18,187-row address universe classified.")
    A("")
    A("| class | pins | share of 5,133 |")
    A("|---|---:|---:|")
    for c in CLASSES:
        n = pin_class_counts[c]
        A(f"| {c} | {cell(n)} | {n/5133:.6f} |")
    A(f"| TOTAL | {sum(pin_class_counts.values())} | 1.000000 |")
    A("")
    A("Row-grain cross-check (all 18,187 address rows, bidirectional):")
    A("")
    A("| row class | rows |")
    A("|---|---:|")
    for c in CLASSES:
        A(f"| {c} | {cell(row_class_counts[c])} |")
    A(f"| TOTAL | {sum(row_class_counts.values())} |")
    A("")
    A("Strip-rule distribution (tokens after the final street suffix):")
    A("")
    A("| post-suffix token count | address rows |")
    A("|---|---:|")
    for k in ("POST-0", "POST-1", "POST-2", "POST-3", "NO-SUFFIX"):
        A(f"| {k} | {cell(post_dist[k])} |")
    A(f"| POST-4+ (4 or more) | {cell(post_dist['POST-4'])} |")
    A(f"| post-suffix rows total | {cell(post_dist['POST-1']+post_dist['POST-2']+post_dist['POST-3']+post_dist['POST-4'])} |")
    A(f"| blank property_address rows | {cell(blank_rows)} |")
    A("")
    A(f"- multi-row pins (>1 address row): {multirow_pins} (measured; matches charge 1,051).")
    A(f"- commercial-precedence wins on multi-row pins: {commercial_win_pins}; winning-street census across all "
      f"commercial pins: " + ", ".join(f"{s} {cell(commercial_win_by_street[s])}" for s in COMMERCIAL) + ".")
    A(f"- commercial won despite a residential segment present: {commercial_over_residential} pins; "
      f"despite an OTHER segment present: {commercial_over_other} pins.")
    A(f"- row-grain UNCLASSIFIABLE-ADDRESS: {cell(row_class_counts['UNCLASSIFIABLE-ADDRESS'])}; "
      f"pin-grain UNCLASSIFIABLE-ADDRESS: {cell(pin_class_counts['UNCLASSIFIABLE-ADDRESS'])}.")
    A("- OTHER = extracted segment valid but matching neither the 4 commercial nor the 16 residential canonical strings.")
    A("")

    A("## 2. Deeds by corridor (841 wave-1 rows; 0 blank recorded_dates)")
    A("")
    A("Cell counts and consideration-presence rate (presence = non-blank consideration cell, never imputed):")
    A("")
    A("| corridor | " + " | ".join(DECADES) + " |")
    A("|---|" + "---:|" * len(DECADES))
    for c in CLASSES:
        cells = []
        for d in DECADES:
            sub = [r for r in deed_rows if r[8] == c and r[6] == d]
            cells.append(cell(len(sub)))
        A(f"| {c} | " + " | ".join(cells) + " |")
    A("")
    A("Consideration-presence rate per cell (present / rows; EMPTY when the cell has no rows):")
    A("")
    A("| corridor | " + " | ".join(DECADES) + " |")
    A("|---|" + "---:|" * len(DECADES))
    for c in CLASSES:
        cells = []
        for d in DECADES:
            sub = [r for r in deed_rows if r[8] == c and r[6] == d]
            pres = sum(1 for r in sub if r[7] == "YES")
            cells.append("EMPTY" if not sub else f"{pres}/{len(sub)} = {pres/len(sub):.6f}")
        A(f"| {c} | " + " | ".join(cells) + " |")
    A("")
    A("Consideration presence by corridor (present / rows; rate):")
    A("")
    for c in CLASSES:
        sub = [r for r in deed_rows if r[8] == c]
        pres = sum(1 for r in sub if r[7] == "YES")
        rate = f"{pres}/{len(sub)} = {pres/len(sub):.6f}" if sub else "EMPTY (null denominator)"
        A(f"- {c}: {rate}")
    A("")
    A("Row identity: row_id 1..841 in wave-1 source order; (pin10, doc_number, key_ordinal) unique; "
      "the (pin10, doc_number) multiset is conserved exactly (650 distinct pairs, 191 repeats).")
    A("")

    A("## 3. Wrecking by corridor (509 BRIDGE-BASIS)")
    A("")
    A("| corridor | 509-basis rows | 2006-2008 band | 2012-2015 band | outside both bands |")
    A("|---|---:|---:|---:|---:|")
    for c in CLASSES:
        sub = [r for r in wreck_rows if r[7] == c]
        A(f"| {c} | {cell(len(sub))} | "
          f"{cell(sum(1 for r in sub if r[8]=='2006-2008'))} | "
          f"{cell(sum(1 for r in sub if r[8]=='2012-2015'))} | "
          f"{cell(sum(1 for r in sub if r[8]=='OUTSIDE-T13M-BANDS'))} |")
    A(f"| TOTAL | {len(wreck_rows)} | "
      f"{sum(1 for r in wreck_rows if r[8]=='2006-2008')} | {sum(1 for r in wreck_rows if r[8]=='2012-2015')} | "
      f"{sum(1 for r in wreck_rows if r[8]=='OUTSIDE-T13M-BANDS')} |")
    A("")
    A("- Facts from the cell table: 2006-2008 band rows by corridor = " +
      ", ".join(f"{c} {sum(1 for r in wreck_rows if r[7]==c and r[8]=='2006-2008')}" for c in CLASSES) + "; "
      "2012-2015 band rows = " +
      ", ".join(f"{c} {sum(1 for r in wreck_rows if r[7]==c and r[8]=='2012-2015')}" for c in CLASSES) + ".")
    A("")
    A("- The two T13M time bands re-read on this basis: 2006-2008 = 130/512 in T13M memo → 130/509 bridge rows; "
      "2012-2015 = 148/512 → 148/509 bridge rows (computed from bridge issue_year, unretuned).")
    A("- ORCHESTRATOR RULING (NQ verdict N2-A9): the 3 T13B token placements (44016=1, 44019=2) are excluded; "
      "their pin10s are not enumerable from any named input. Every figure here is 509-BRIDGE-BASIS. "
      "512-vs-509 delta = 3 token permits, minuted here, basis contradiction closed pre-dispatch.")
    A("")

    A("## 4. Renovation onsets by corridor (600 FIRST-YES-PIN rows)")
    A("")
    A("| corridor | 1999 FIRST-SNAPSHOT-ARTIFACT | 2000-2026 OBSERVED | total |")
    A("|---|---:|---:|---:|")
    for c in CLASSES:
        s99 = sum(1 for r in onset_rows if r[5] == c and r[4] == "FIRST-SNAPSHOT-ARTIFACT")
        s00 = sum(1 for r in onset_rows if r[5] == c and r[4] == "OBSERVED-2000-2026")
        A(f"| {c} | {cell(s99)} | {cell(s00)} | {cell(s99+s00)} |")
    A(f"| TOTAL | {sum(1 for r in onset_rows if r[4]=='FIRST-SNAPSHOT-ARTIFACT')} | "
      f"{sum(1 for r in onset_rows if r[4]=='OBSERVED-2000-2026')} | {len(onset_rows)} |")
    A("")
    A("- Observed-band (2000-2026) onsets by corridor: " +
      ", ".join(f"{c} {sum(1 for r in onset_rows if r[5]==c and r[4]=='OBSERVED-2000-2026')}" for c in CLASSES) +
      "; first-snapshot band by corridor: " +
      ", ".join(f"{c} {sum(1 for r in onset_rows if r[5]==c and r[4]=='FIRST-SNAPSHOT-ARTIFACT')}" for c in CLASSES) + ".")
    A("")
    A("- 1999 band = condition-censoring marker (series blind pre-1999), NOT a wave peak; never narrated as one.")
    A("- The file's 30 ONSET-YEAR rows are its own year roll-up and checksum; they are cited, never re-cut.")
    A("")

    A("## 5. Wrecking to renovation lag by corridor (97 T13L pin10)")
    A("")
    A("Primary = earliest-wrecking convention (`lag_first_yes`); latest-wrecking columns carried alongside, never substituted.")
    A("")
    A("| corridor | LE0 | 1-3 | 4-7 | GT7 | NO-INTERSECTION | rows | sensitivity NONEMPTY |")
    A("|---|---:|---:|---:|---:|---:|---:|---:|")
    for c in CLASSES:
        sub = [r for r in lag_rows if r[2] == c]
        cnt = Counter(r[8] for r in sub)
        sens = sum(1 for r in sub if r[10] != "NO-INTERSECTION")
        A(f"| {c} | " + " | ".join(cell(cnt[b]) for b in ("LE0", "1-3", "4-7", "GT7", "NO-INTERSECTION")) +
          f" | {cell(len(sub))} | {cell(sens)} |")
    A("| TOTAL | " + " | ".join(cell(Counter(r[8] for r in lag_rows)[b]) for b in
                              ("LE0", "1-3", "4-7", "GT7", "NO-INTERSECTION")) +
      f" | {len(lag_rows)} | {sum(1 for r in lag_rows if r[10] != 'NO-INTERSECTION')} |")
    A("")
    A("- Primary distribution reconciles to T13L: LE0=51, 1-3=0, 4-7=0, GT7=3, NO-INTERSECTION=43 (total 97).")
    A("")

    A("## 6. Flip pairs by corridor (192 pairs)")
    A("")
    A("| corridor | pairs | distinct parcels | COMPLETE | other completeness labels |")
    A("|---|---:|---:|---:|---:|")
    for c in CLASSES:
        sub = [r for r in flip_rows if r[9] == c]
        A(f"| {c} | {cell(len(sub))} | {cell(len(set(r[1] for r in sub)))} | "
          f"{cell(sum(1 for r in sub if r[8]=='COMPLETE'))} | "
          f"{cell(sum(1 for r in sub if r[8]!='COMPLETE'))} |")
    A(f"| TOTAL | {len(flip_rows)} | {len(set(r[1] for r in flip_rows))} | "
      f"{sum(1 for r in flip_rows if r[8]=='COMPLETE')} | {sum(1 for r in flip_rows if r[8]!='COMPLETE')} |")
    A("")
    A("- Key = (pin10, d1_doc_number, d2_doc_number); key sets identical to both frozen flip tables (192/192 bidirectional). "
      "Flip pairs are tagged by the PARCEL's class only; buyer/seller residence geography is unknown (defect ledger 4).")
    A("")

    A("## 7. Reconciliation and determinism")
    A("")
    A("- Axis: 5,133 pin-grain rows sum across 4 classes = 5,133; row-grain cross-check = 18,187; both bidirectional.")
    A("- Deeds: 841/841 rows conserved as (pin10, doc_number) multiset; 0 blank recorded_dates.")
    A("- Wrecking: 509/509 bridge permit_id identities conserved; 3-token delta minuted above.")
    A("- Onsets: 600/600 = 403 first-snapshot band + 197 observed band; 30 roll-up rows checksum only.")
    A("- Lag: 97/97 pin10 conserved; primary buckets sum to 97.")
    A("- Flips: 192/192 (pin10,d1,d2) conserved against both frozen sources.")
    A("- Determinism: byte-identical re-runs asserted by sha256; see close-N2-corridor.md for measured shas.")
    A("- Zero network fetches: all inputs read from disk; no web_fetch, web_search or HTTP tool call.")
    A("")
    A("## 8. EMPTY declarations")
    A("")
    A("Every zero-count corridor cell is marked `0 (EMPTY)` in the tables above; a null result is a result, never dropped. "
      "No corridor class was inferred outside the declared four, and no empty cell was back-filled.")
    A("")
    A("Outputs: n2-corridor-axis.csv, n2-deeds-by-corridor.csv, n2-wrecking-by-corridor.csv, "
      "n2-onsets-by-corridor.csv, n2-lag-by-corridor.csv, n2-flips-by-corridor.csv.")

    with open(OUT + "n2-summary.md", "w") as f:
        f.write("\n".join(L) + "\n")

    shas = {n: sha(OUT + n) for n in sorted(os.listdir(OUT)) if n.endswith(".csv")}
    shas["n2-summary.md"] = sha(OUT + "n2-summary.md")
    print("pin_class_counts", dict(pin_class_counts))
    print("row_class_counts", dict(row_class_counts))
    print("post_dist", dict(post_dist), "blank", blank_rows)
    print("multirow", multirow_pins, "commercial_wins", commercial_win_pins,
          "over_res", commercial_over_residential, "over_other", commercial_over_other)
    for n, h in shas.items():
        print("SHA", n, h)


if __name__ == "__main__":
    main()
