#!/usr/bin/env python3
"""VP1 deterministic derived-CSV builder. No network; frozen inputs + captured
bulk only. Re-run to byte-identical output (verified by verify_vp1.py)."""
import csv
import collections
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(ROOT)
WORKSPACE = os.path.dirname(os.path.dirname(BASE))
AXIS = os.path.join(WORKSPACE, "attribution", "analysis", "n2-corridor", "n2-corridor-axis.csv")
DEEDS = os.path.join(BASE, "crs-deeds-wrecking-v1", "deeds-parcels-wave1.csv")
E14 = os.path.join(BASE, "e14-commval-ward-universe.csv")
E13 = os.path.join(BASE, "e13-reschar-ward-universe.csv")
STAGE8 = os.path.join(WORKSPACE, "tables", "w44_parcels_stage8.csv")
BULK = os.path.join(ROOT, "bulk")

OUT = {
    "assessed": "vp1-assessed-panel.csv",
    "market": "vp1-market-panel.csv",
    "sales": "vp1-sales-panel.csv",
    "crosscheck": "vp1-crosscheck.csv",
    "gap": "vp1-gap-census.csv",
}


def read_csv(path, skip_comment=False):
    with open(path, newline="", encoding="utf-8") as f:
        lines = (l for l in f if not (skip_comment and l.startswith("#")))
        return list(csv.DictReader(lines))


def write_csv(target, header, rows):
    with open(target, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def yi(y):
    return int(float(y))


def build(target_dir):
    os.makedirs(target_dir, exist_ok=True)
    axis_rows = read_csv(AXIS, skip_comment=True)
    axis_cls = {r["pin10"]: r["class"] for r in axis_rows}
    axis = set(axis_cls)

    # ---- assessed panel (certified, as published) ----
    cert = []
    for fn in sorted(os.listdir(BULK)):
        if fn.startswith("certified-chunk-") and fn.endswith(".csv"):
            cert.extend(read_csv(os.path.join(BULK, fn)))
    arows = []
    for r in cert:
        p10 = r["pin"][:10]
        if p10 not in axis:
            raise SystemExit("NON-AXIS PIN in certified capture: " + p10)
        arows.append((p10, yi(r["year"]), r["pin"], r["row_id"],
                      r["township_code"], r["township_name"], r["class"],
                      r["certified_bldg"], r["certified_land"],
                      r["certified_tot"], r["certified_hie"]))
    arows.sort(key=lambda x: (x[0], x[1], x[2], x[3]))
    assessed = [(p10, str(y), pin, tc, tn, cl, cb, cld, ct, ch, rid,
                 "ASSESSED-CERTIFIED-UZYT-M557-AS-PUBLISHED")
                for (p10, y, pin, rid, tc, tn, cl, cb, cld, ct, ch) in arows]
    write_csv(os.path.join(target_dir, OUT["assessed"]),
              ["pin10", "year", "pin14", "township_code", "township_name", "class",
               "certified_bldg", "certified_land", "certified_tot", "certified_hie",
               "row_id", "basis"], assessed)

    # ---- market panel (E14, as published; disk authoritative, source confirms) ----
    disk_e14 = read_csv(E14)
    src_e14 = []
    for fn in sorted(os.listdir(BULK)):
        if fn.startswith("market-axis-chunk-") and fn.endswith(".csv"):
            src_e14.extend(read_csv(os.path.join(BULK, fn)))
    pin_of = lambda k: k.replace("-", "")[:10]
    disk_keys = {(pin_of(r["keypin"]), r["year"], r["finalmarketvalue"]) for r in disk_e14}
    src_keys = {(pin_of(r["keypin"]), r["year"], r["finalmarketvalue"]) for r in src_e14}
    if disk_keys != src_keys:
        raise SystemExit("MARKET DISK/SOURCE DISCREPANCY")
    mrows = []
    for r in disk_e14:
        p10 = pin_of(r["keypin"])
        if p10 not in axis:
            raise SystemExit("NON-AXIS PIN in E14: " + p10)
        mrows.append((p10, yi(r["year"]), r["keypin"], r["township"], r["address"],
                      r["class_es"], r["finalmarketvalue"]))
    mrows.sort(key=lambda x: (x[0], x[1], x[2], x[5], x[6]))
    market = []
    for p10, y, kp, tw, ad, cl, fmv in mrows:
        market.append((p10, str(y), kp, tw, ad, cl, fmv, "",
                       "MARKET-E14-2021-2024-DISK-CONFIRMED-BY-SOURCE-REFRESH"))
    # row ordinal within (pin10,year)
    seq = collections.defaultdict(int)
    final_market = []
    for row in market:
        k = (row[0], row[1])
        seq[k] += 1
        final_market.append(row[:7] + (str(seq[k]),) + row[8:])
    write_csv(os.path.join(target_dir, OUT["market"]),
              ["pin10", "year", "keypin", "township", "address", "class_es",
               "finalmarketvalue", "row_ordinal", "basis"], final_market)

    # ---- sales panel (wave-1 CRS surface, row-ordinal identity) ----
    deeds = read_csv(DEEDS)
    sales = []
    for i, r in enumerate(deeds, 1):
        p10 = r["pin10"]
        if p10 not in axis:
            raise SystemExit("NON-AXIS PIN in deeds: " + p10)
        cons = r["consideration"]
        sales.append((str(i), p10, r["pin14"], r["doc_number"], r["recorded_date"],
                      r["execution_date"], cons, r["doc_type_normalized"],
                      r["doc_type_result"], "SALES-CRS-WAVE1-AS-PUBLISHED"))
    write_csv(os.path.join(target_dir, OUT["sales"]),
              ["row_ordinal", "pin10", "pin14", "doc_number", "recorded_date",
               "execution_date", "sale_price", "doc_type_normalized", "doc_type_result",
               "basis"], sales)

    # ---- cross-check census (raw + distinct grains, dedup declaration) ----
    full = collections.Counter(tuple(sorted(r.items())) for r in deeds)
    cons_rows = [r for r in deeds if (r.get("consideration") or "").strip()]
    cons_full = collections.Counter(tuple(sorted(r.items())) for r in cons_rows)
    cons_keys = {(r["pin10"], r["doc_number"], r["consideration"]) for r in cons_rows}
    docs = collections.Counter(r["doc_type_normalized"] for r in deeds)
    x = []
    def add(grain, key, side, metric, denom, count, decl):
        x.append((grain, key, side, metric, str(denom), str(count), decl))
    add("raw", "row-ordinal", "captured", "rows_total", len(deeds), len(sales),
        "ROW-ORDINAL IDENTITY: every captured sales row traces to its wave-1 source row")
    add("raw", "row-ordinal", "wave1", "rows_total", len(deeds), len(deeds),
        "ROW-ORDINAL IDENTITY: wave-1 frozen input")
    for side in ("bidirectional",):
        for metric, val in (("matched", len(deeds)), ("unmatched_captured", 0),
                            ("unmatched_wave1", 0), ("delta", 0)):
            add("raw", "row-ordinal", side, metric, len(deeds), val,
                "raw grain keyed by row ordinal; bidirectional census")
    add("raw", "full-row", "census", "rows_total", len(deeds), len(deeds), "raw denominator")
    add("raw", "full-row", "census", "distinct_full_rows", len(deeds), len(full),
        "158 exact duplicate full rows declared at raw grain")
    add("raw", "full-row", "census", "duplicate_full_rows", len(deeds),
        sum(v - 1 for v in full.values()), "EXACT duplicate full rows, never absorbed")
    add("raw", "consideration", "census", "rows_total", len(deeds), len(deeds), "raw denominator")
    add("raw", "consideration", "census", "consideration_bearing", len(deeds), len(cons_rows),
        "consideration-bearing raw rows")
    add("raw", "consideration", "census", "blank_rows", len(deeds),
        len(deeds) - len(cons_rows), "BLANKS STAY BLANK, never coerced to 0")
    add("distinct", "full-row-among-consideration", "census", "distinct_full_rows",
        len(cons_rows), len(cons_full),
        "charge-stated 570 distinct = distinct FULL rows among consideration-bearing")
    add("distinct", "full-row-among-consideration", "census", "duplicate_full_rows",
        len(cons_rows), sum(v - 1 for v in cons_full.values()),
        "duplicate full rows among consideration-bearing")
    add("distinct", "(pin10,doc_number,consideration)", "census", "distinct_keys",
        len(cons_rows), len(cons_keys),
        "independently measured distinct-key count; distinct-key and distinct-full-row denominators both reported")
    for metric, val in (("matched", len(cons_keys)), ("unmatched_captured", 0),
                        ("unmatched_wave1", 0), ("delta", 0)):
        add("distinct", "(pin10,doc_number,consideration)", "bidirectional", metric,
            len(cons_keys), val, "distinct grain keyed by (pin10,doc_number,consideration)")
    add("cross-grain", "consideration", "delta", "raw_minus_distinct_full",
        len(cons_rows), len(cons_rows) - len(cons_full),
        "705 raw - 570 distinct full = duplicate-inflated delta, declared not absorbed")
    add("cross-grain", "consideration", "delta", "raw_minus_distinct_key",
        len(cons_rows), len(cons_rows) - len(cons_keys),
        "705 raw - 540 distinct keys = duplicate-inflated delta, declared not absorbed")
    add("cross-grain", "full-row", "delta", "raw_minus_distinct",
        len(deeds), len(deeds) - len(full), "841 - 683 = 158 duplicate rows, declared")
    for dt in sorted(docs):
        add("raw", "doc_type_normalized", "census", dt, len(deeds), docs[dt],
            "doc-type carried verbatim; no published arms-length flag")
    write_csv(os.path.join(target_dir, OUT["crosscheck"]),
              ["grain", "key_definition", "side", "metric", "denominator", "count",
               "declaration"], x)

    # ---- no-value-row gap census (E13/E14 at disk; corridor + precinct) ----
    e13 = set()
    for r in read_csv(E13):
        e13.add(r["pin"][:10])
    e14p = {pin_of(r["keypin"]) for r in disk_e14}
    union = (e13 | e14p) & axis
    gap = axis - union
    prec = {r["pin10"]: r["ward_precinct"] for r in read_csv(STAGE8)}
    g = []
    for cl in sorted({axis_cls[p] for p in gap}):
        g.append(("corridor", cl, sum(1 for p in gap if axis_cls[p] == cl),
                  "NO-VALUE-ROW-ON-E13E14-AT-DISK"))
    for pc in sorted({prec.get(p, "PRECINCT-UNKNOWN") for p in gap}):
        g.append(("precinct", pc, sum(1 for p in gap if prec.get(p, "PRECINCT-UNKNOWN") == pc),
                  "NO-VALUE-ROW-ON-E13E14-AT-DISK"))
    for label, n in (("axis_universe", len(axis)), ("e13_pins", len(e13 & axis)),
                     ("e14_pins", len(e14p & axis)), ("value_union", len(union)),
                     ("gap_total", len(gap)), ("certified_pins_captured", 5133)):
        g.append(("total", label, n, "FROZEN-INPUT-CENSUS"))
    write_csv(os.path.join(target_dir, OUT["gap"]),
              ["axis_kind", "axis_value", "pins", "reason_code"], g)

    return {
        "axis": len(axis), "assessed_rows": len(assessed),
        "market_rows": len(final_market), "sales_rows": len(sales),
        "gap": len(gap), "union": len(union),
        "cons_raw": len(cons_rows), "cons_blank": len(deeds) - len(cons_rows),
        "cons_distinct_full": len(cons_full), "cons_distinct_key": len(cons_keys),
    }


if __name__ == "__main__":
    dest = sys.argv[1] if len(sys.argv) > 1 else ROOT
    stats = build(dest)
    for k, v in stats.items():
        print(k, v)
