"""V1 commercial value + property-tax basis — deterministic build.

Frozen inputs verified at gate; R1 crosswalk is a frozen dependency and its
12-digit block-GROUP grain is asserted. No network access: every input is
read from disk. Re-running this script reproduces byte-identical outputs.
"""
import csv
import hashlib
import io
import os
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "v1-commval-tax")

COMM = "attribution/captures/e14-commval-ward-universe.csv"
PANEL = "attribution/analysis/renttax-ecological/e22-blockgroup-panel.csv"
BUILD_E22 = "attribution/analysis/renttax-ecological/build_renttax_ecological.py"
BLOCKS = "verified/stage-1/M5-census-blocks-2020.csv"
AXIS = "attribution/analysis/n2-corridor/n2-corridor-axis.csv"
E22_CLOSE = "attribution/analysis/renttax-ecological/e22-close.md"
CROSSWALK = "attribution/analysis/r1-rent/r1-pin-block-crosswalk.csv"
CHUNKLOG = "attribution/captures/crs-deeds-wrecking-v1/chunk-log.csv"

FROZEN = {
    COMM: "439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211",
    PANEL: "1c9dc8fceb685b749eca2addb9ab7710ee950df604ec33f58ba4444b389f52d9",
    BUILD_E22: "0e349a04f88029f6f9521b36255ff8ccfdcbe8c299eff7418bd231da10fc38d7",
    BLOCKS: "fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278",
    AXIS: "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    E22_CLOSE: "d9af0fa835d50ab27faaf9e5258f372af753f8e88f15dccbf7e083d9ed294c66",
    CROSSWALK: "4da090b2cbfa047f7b768d09024710cf1b4a3c3f662c0630267c85b7e0188671",
    CHUNKLOG: "69857cedf04b276ddaad3a47d1c286d7ecf53413a4ac3ac97e2efc808eb99a49",
}

CLASSES = (
    "CORRIDOR-COMMERCIAL",
    "RESIDENTIAL-STREET",
    "OTHER",
    "UNCLASSIFIABLE-ADDRESS",
)
VALUE_FIELDS = ("finalmarketvalue", "incomemarketvalue", "noi", "caprate", "egi")

SS_CAVEAT = ("[SS] corridor classes derive from the 2026 stage-8 situs snapshot "
             "(parcel-addresses-stage8.csv); year-of-address is not asserted, so a "
             "class reflects today's address, not necessarily the address at "
             "deed/permit/onset year.")
LEG_A_BASIS = ("ASSESSOR-MODEL finalmarketvalue at two snapshots (2021, 2024) — "
               "level and paired two-point delta only, NOT a trend, NOT a market-sale "
               "observation; selection onto the assessor commercial universe is a "
               "basis fact; taxpayer counted (taxpayer_present_n) never quoted; e14 "
               "has NO tax column; paired columns reported once per corridor on the "
               "2024 row (blank on 2021 is declared, not missing); all values "
               "as-recorded, never imputed.")
PROXY_LABEL = ("APPROX-PRODUCT | APPEAL-REDUCTION PROXY | mean_certified_value x "
               "mean_effective_rate = mean appeal-reduction dollars per event; "
               "NOT a tax bill, NOT a tax rate, NOT a burden; ecological product of "
               "two published panel means; bounds nothing at parcel grain")
LEG_B_BASIS = ("e22 mean_effective_rate = reduction_dollars / certified_value_sum "
               "(e22-close.md l.102) — an APPEAL-REDUCTION fraction, NOT a "
               "property-tax/levy rate; NO tax amount or levy rate exists in any "
               "frozen input; all means are e22 published panel means")
COVERAGE_CAVEAT = ("CLUSTER-level assignment carried to parcels: 2,856 ASSIGNED + "
                   "2,277 UNASSIGNED = 5,133 pins; 2,277 pins carry no block group; "
                   "pin counts are cluster-assignment facts, NOT parcel-centroid "
                   "measurements; panel grain is the 12-digit block GROUP; where "
                   "n_pins_total=0 the dominant class is the declared zero-count "
                   "tie-break and denotes ABSENT composition, never an inference")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs():
    for rel, pinned in FROZEN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        if sha256(path) != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel)


def load(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def number(value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


def fmt(value):
    if value is None or (isinstance(value, float) and value != value):
        return ""
    if isinstance(value, float):
        return format(value, ".10f").rstrip("0").rstrip(".")
    return str(value)


def median(values):
    if not values:
        return None
    s = sorted(values)
    n = len(s)
    return float(s[n // 2]) if n % 2 else (float(s[n // 2 - 1]) + float(s[n // 2])) / 2.0


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def axis_class_map():
    with open(os.path.join(ROOT, AXIS), encoding="utf-8") as fh:
        body = "".join(line for line in fh if not line.startswith("#"))
    rows = list(csv.DictReader(io.StringIO(body)))
    return {r["pin10"]: r["class"] for r in rows}


def pin10_of(keypin):
    return "".join(ch for ch in keypin if ch.isdigit())[:10]


def representative(cell_rows, field):
    """First row by (keypin, file order) among rows where field is present."""
    for idx, row in sorted(cell_rows, key=lambda t: (t[1]["keypin"], t[0])):
        if row[field].strip() != "":
            return row[field]
    return None


def paired_stats(pool):
    v21, v24, deltas, pcts, pct_excluded = [], [], [], [], 0
    for pin in sorted(pool):
        a = number(pool[pin][0])
        b = number(pool[pin][1])
        v21.append(a)
        v24.append(b)
        deltas.append(b - a)
        if a == 0:
            pct_excluded += 1
        else:
            pcts.append((b - a) / a * 100.0)
    n = len(deltas)
    return {
        "n": n,
        "mean_2021": sum(v21) / n if n else None,
        "mean_2024": sum(v24) / n if n else None,
        "mean_delta": sum(deltas) / n if n else None,
        "median_delta": median(deltas),
        "mean_pct": sum(pcts) / len(pcts) if pcts else None,
        "pct_excluded": pct_excluded,
    }


def build_leg_a(axis_class):
    rows = load(COMM)
    cells = defaultdict(list)
    unresolvable = []
    for idx, row in enumerate(rows):
        p = pin10_of(row["keypin"])
        cls = axis_class.get(p)
        if cls is None:
            unresolvable.append((p, row["keypin"], row["year"]))
            continue
        cells[(cls, row["year"])].append((idx, row))

    paired = defaultdict(dict)
    years_seen = defaultdict(set)
    for (cls, year), cell in cells.items():
        by_pin = defaultdict(list)
        for item in cell:
            by_pin[pin10_of(item[1]["keypin"])].append(item)
        for pin, items in by_pin.items():
            years_seen[(cls, pin)].add(year)
            rep = representative(items, "finalmarketvalue")
            if rep is not None:
                paired[(cls, pin)][year] = rep

    pstat = {}
    for cls in CLASSES:
        pool = {}
        for (c, pin), yrs in paired.items():
            if c == cls and "2021" in yrs and "2024" in yrs:
                pool[pin] = (yrs["2021"], yrs["2024"])
        pstat[cls] = paired_stats(pool)
    all_pool = {}
    for (c, pin), yrs in paired.items():
        if "2021" in yrs and "2024" in yrs:
            all_pool[(c, pin)] = (yrs["2021"], yrs["2024"])
    pstat["=ALL-CORRIDORS-TOTAL"] = paired_stats(all_pool)

    both_year = defaultdict(set)
    for (cls, pin), yrs in years_seen.items():
        if "2021" in yrs and "2024" in yrs:
            both_year[cls].add(pin)

    header = [
        "corridor", "year", "row_count",
        "finalmarketvalue_present_n", "finalmarketvalue_mean", "finalmarketvalue_median",
        "incomemarketvalue_present_n", "incomemarketvalue_mean",
        "noi_present_n", "noi_mean",
        "caprate_present_n", "caprate_mean",
        "egi_present_n", "egi_mean",
        "taxpayer_present_n",
        "paired_fmv_n", "paired_fmv_mean_2021", "paired_fmv_mean_2024",
        "paired_fmv_mean_delta", "paired_fmv_median_delta",
        "paired_fmv_mean_pct_delta", "paired_fmv_pct_excluded_n",
        "basis_caveat", "ss_caveat",
    ]

    def cell_row(label, year, cell, stats):
        rec = [
            label, year, len(cell),
        ]
        for f in VALUE_FIELDS:
            vals = [number(r[f]) for _, r in cell if r[f].strip() != ""]
            rec.append(len(vals))
            rec.append(fmt(sum(vals) / len(vals) if vals else None))
            if f == "finalmarketvalue":
                rec.append(fmt(median(vals)))
        rec.append(sum(1 for _, r in cell if r["taxpayer"].strip() != ""))
        if year == "2024":
            rec.extend([
                stats["n"], fmt(stats["mean_2021"]), fmt(stats["mean_2024"]),
                fmt(stats["mean_delta"]), fmt(stats["median_delta"]),
                fmt(stats["mean_pct"]), stats["pct_excluded"],
            ])
        else:
            rec.extend(["", "", "", "", "", "", ""])
        rec.extend([LEG_A_BASIS, SS_CAVEAT])
        return rec

    out = []
    for cls in CLASSES:
        for year in ("2021", "2024"):
            out.append(cell_row(cls, year, cells.get((cls, year), []), pstat[cls]))
    for year in ("2021", "2024"):
        cell = [item for cls in CLASSES for item in cells.get((cls, year), [])]
        out.append(cell_row("=ALL-CORRIDORS-TOTAL", year, cell,
                            pstat["=ALL-CORRIDORS-TOTAL"]))
    write_csv("v1-commval-by-corridor.csv", header, out)
    both_year_total = sum(len(v) for v in both_year.values())
    all_fmv_pins = {(c, p) for (c, p), yrs in paired.items() if yrs}
    paired_pins = {(c, p) for (c, p), yrs in paired.items()
                   if "2021" in yrs and "2024" in yrs}
    unpaired_pins = all_fmv_pins - paired_pins
    if paired_pins & unpaired_pins or \
            len(all_fmv_pins) != len(paired_pins) + len(unpaired_pins):
        raise SystemExit("PAIRED-POOL-XOR-STOP")
    pool_census = {
        "paired": len(paired_pins),
        "unpaired_fmv": len(unpaired_pins),
        "total_fmv_pins": len(all_fmv_pins),
    }
    return out, unresolvable, pstat, both_year_total, pool_census


def dominant_class(counts):
    return max(CLASSES, key=lambda k: (counts[k], -CLASSES.index(k)))


def role_of(variant, mode):
    if (variant, mode) == ("WARD44_ONLY", "INCLUDING_APPROX"):
        return "PRIMARY"
    if (variant, mode) == ("CITYWIDE_IN_UNIVERSE", "INCLUDING_APPROX"):
        return "BASELINE"
    return "SENSITIVITY"


def build_leg_b(crosswalk_rows):
    comp = defaultdict(Counter)
    for pin, cid, geoid, status, reason, cls, ss in crosswalk_rows:
        if status == "ASSIGNED":
            comp[geoid][cls] += 1
    panel = load(PANEL)
    header = [
        "variant", "boundary_mode", "slice_role", "geoid", "tract", "block_group",
        "n_parcels", "mean_certified_value", "mean_effective_rate",
        "n_effective_rate_blank",
        "n_pins_commercial", "n_pins_residential", "n_pins_other",
        "n_pins_unclassifiable", "n_pins_total",
        "dominant_corridor_class", "mixed_class_flag",
        "approx_product_appeal_reduction_proxy", "proxy_label",
        "basis_caveat", "coverage_caveat", "ss_caveat",
    ]
    out = []
    for r in panel:
        counts = comp.get(r["geoid"], Counter())
        dom = dominant_class(counts)
        n_present = sum(1 for k in CLASSES if counts[k] > 0)
        mcv = number(r["mean_certified_value"])
        mer = number(r["mean_effective_rate"])
        prod = mcv * mer if (mcv is not None and mer is not None) else None
        out.append([
            r["variant"], r["boundary_mode"],
            role_of(r["variant"], r["boundary_mode"]),
            r["geoid"], r["tract"], r["block_group"],
            int(r["n_parcels"]), fmt(mcv), fmt(mer),
            int(r["n_effective_rate_blank"]),
            counts["CORRIDOR-COMMERCIAL"], counts["RESIDENTIAL-STREET"],
            counts["OTHER"], counts["UNCLASSIFIABLE-ADDRESS"],
            sum(counts.values()), dom, "YES" if n_present > 1 else "NO",
            fmt(prod), PROXY_LABEL, LEG_B_BASIS, COVERAGE_CAVEAT, SS_CAVEAT,
        ])
    write_csv("v1-tax-basis-by-corridor.csv", header, out)
    return out


def build_gap(slice_counts, both_year_total, paired_total, prod_blank):
    lines = [
        "# V1 — commercial value and property-tax basis: gap statement",
        "",
        "## Lane / billing (verbatim, as directed)",
        "",
        "This seat runs on the opencode lane via OpenRouter, model "
        "openrouter/tencent/hy4-flash. Not commandcode/GOAT, not Nous, not Xiaomi.",
        "",
        "## What the frozen data CAN say",
        "",
        "- Leg A: e14 assessor-model `finalmarketvalue` at two assessment "
        "snapshots (2021, 2024), by corridor and year, with row counts, "
        "present-n/mean/median, income-approach fields (`incomemarketvalue`, "
        "`noi`, `caprate`, `egi`), a `taxpayer`-present COUNT only, and an "
        "as-recorded paired 2021→2024 two-point delta (raw dollars, percent, "
        "median) over %d both-year pin10s (%d with finalmarketvalue in both "
        "years)." % (both_year_total, paired_total),
        "- Leg B: the e22 block-GROUP panel (12-digit geoid, one period) "
        "carries `mean_certified_value`, `mean_effective_rate` (defined as "
        "reduction_dollars / certified_value_sum — an APPEAL-REDUCTION "
        "fraction, e22-close.md l.102), and `n_effective_rate_blank`, "
        "annotated with corridor composition from the R1 crosswalk. Primary "
        "slice WARD44_ONLY / INCLUDING_APPROX = %d rows; EXCLUDING_APPROX "
        "%d and all WARD44 %d are declared sensitivity slices, never mixed "
        "into the primary; CITYWIDE_IN_UNIVERSE is the labeled comparison "
        "baseline." % (slice_counts[("WARD44_ONLY", "INCLUDING_APPROX")],
                       slice_counts[("WARD44_ONLY", "EXCLUDING_APPROX")], 97),
        "- APPROX-PRODUCT: `mean_certified_value x mean_effective_rate` is "
        "computed ONLY as the product of two published panel means. It equals "
        "mean appeal-reduction DOLLARS PER EVENT — an appeal-reduction proxy, "
        "NOT a tax bill, NOT a tax rate, NOT a burden. %d primary-slice rows "
        "carry a blank product because at least one panel mean is blank; "
        "blanks are never imputed." % prod_blank,
        "",
        "## What the frozen data CANNOT say",
        "",
        "- NO property-tax amount, NO levy rate, and NO tax-bill series exist "
        "in any frozen input. e14 carries only `taxdist` / `taxpayer` labels "
        "(counted, never quoted) and has no tax column; e22 carries an "
        "appeal-reduction fraction, not a tax rate.",
        "- NO year-over-year tax-paid series exists in any frozen input.",
        "- Two assessment snapshots are NOT a series: 2021→2024 straddles a "
        "reassessment cycle, so a level change mixes market movement with "
        "reassessment mechanics. The two are stated, never separated here.",
        "- The panel is ecological at block-GROUP grain for one period; the "
        "crosswalk is CLUSTER-level (pin inherits its cluster's block-group "
        "geoid), so 2,277 of 5,133 pins carry no block group. The "
        "APPROX-PRODUCT is an ecological product of two means and bounds "
        "nothing at parcel grain.",
        "- Exemptions, appeals (e22 `appeal_success_rate` exists at "
        "block-GROUP grain), and the E19 renovation universe interact with "
        "property taxes in ways this charge does not model — named, not "
        "computed.",
        "- Commercial-universe selection (e14) and the assessor-model basis "
        "of `finalmarketvalue` are basis facts, not market-sale observations.",
        "",
        "## Named capture required for a full tax-bill series (later capture charge)",
        "",
        "Route and schema are specified here; this seat FETCHED NOTHING. No "
        "endpoint is resolved or requested by this seat.",
        "",
        "- Capture A — Cook County Treasurer tax-bill history, per PIN.",
        "  - Route: county open-data portal (Socrata) Treasurer tax-bill "
        "history dataset; exact resource ID pinned at the named capture's "
        "gate, never fetched here.",
        "  - Grain: (pin, tax_year), one row per bill/installment as "
        "published; pin14 → pin10 derivation recorded.",
        "  - Columns: pin14, pin10, tax_year, bill_amount, tax_amount, "
        "levy_rate by taxing district, taxing_district_id, installment, "
        "payment_status, exemption_adjustment, appeal_flag, source_row_id.",
        "- Capture B (alternative) — Assessor tax-calculation export.",
        "  - Route: county assessor tax-calculation export, pinned at the "
        "named capture's gate, never fetched here.",
        "  - Grain: (pin, tax_year, taxing_district).",
        "  - Columns: pin, tax_year, taxing_district_id, certified_value, "
        "exemption_amount, levy_rate, extension_tax_amount, source_row_id.",
        "- Both routes require a chunk-log gate and source manifest under "
        "the standing capture law; neither is a V1 deliverable.",
        "",
        "## OPEN — named, never narrated",
        "",
        "- No tax-bill, levy, or tax-paid series is present in any gated "
        "input; the 2021→2024 reassessment cycle's tax effect is invisible "
        "here. No causal or burden-fairness claim is made.",
        "- R-B3 facts only: `taxpayer` / `owner` columns are counted for "
        "presence only and never quoted as identities.",
        "- NO-FETCH LAW absolute: zero network requests by this seat; the "
        "only host text in any frozen input is inert prose.",
        "",
    ]
    path = os.path.join(OUT, "v1-tax-gap-statement.md")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write("\n".join(lines))
    return path


def main():
    verify_inputs()
    crosswalk = load(CROSSWALK)
    assigned = [r for r in crosswalk if r["assignment_status"] == "ASSIGNED"]
    unassigned = [r for r in crosswalk if r["assignment_status"] == "UNASSIGNED"]
    if len(crosswalk) != 5133 or len(assigned) != 2856 or len(unassigned) != 2277:
        raise SystemExit("CROSSWALK-COVERAGE-STOP")
    if not all(len(r["geoid"]) == 12 and r["geoid"].isdigit() for r in assigned):
        raise SystemExit("CROSSWALK-GRAIN-STOP")

    axis_class = axis_class_map()
    leg_a, unresolvable, pstat, both_year_total, pool_census = build_leg_a(axis_class)
    leg_b = build_leg_b(crosswalk)
    panel = load(PANEL)
    slice_counts = Counter((r["variant"], r["boundary_mode"]) for r in panel)
    prod_blank = sum(1 for r in leg_b
                     if (r[0], r[1]) == ("WARD44_ONLY", "INCLUDING_APPROX")
                     and r[17] == "")
    build_gap(slice_counts, both_year_total, pstat["=ALL-CORRIDORS-TOTAL"]["n"],
              prod_blank)

    # ---- acceptance assertions (STOP on any gap) ----
    if unresolvable:
        raise SystemExit("LEG-A-UNRESOLVED-STOP: " + str(unresolvable[:3]))
    conserved = sum(int(r[2]) for r in leg_a if r[0] in CLASSES)
    if conserved != 1553:
        raise SystemExit("LEG-A-CONSERVATION-STOP: " + str(conserved))
    if pstat["=ALL-CORRIDORS-TOTAL"]["n"] != 649 or both_year_total != 693:
        raise SystemExit("PAIRED-CENSUS-STOP")
    if pool_census["paired"] != 649 or \
            pool_census["paired"] + pool_census["unpaired_fmv"] != \
            pool_census["total_fmv_pins"]:
        raise SystemExit("PAIRED-POOL-XOR-STOP: " + str(pool_census))
    if slice_counts[("WARD44_ONLY", "INCLUDING_APPROX")] != 51:
        raise SystemExit("LEG-B-SLICE-STOP: " + str(dict(slice_counts)))
    if slice_counts[("WARD44_ONLY", "EXCLUDING_APPROX")] != 46:
        raise SystemExit("LEG-B-SLICE-STOP: " + str(dict(slice_counts)))
    ward44_total = (slice_counts[("WARD44_ONLY", "INCLUDING_APPROX")] +
                    slice_counts[("WARD44_ONLY", "EXCLUDING_APPROX")])
    if ward44_total != 97:
        raise SystemExit("LEG-B-SLICE-STOP: " + str(dict(slice_counts)))
    if len(leg_b) != 196:
        raise SystemExit("LEG-B-ROW-STOP: " + str(len(leg_b)))
    if not all(r[17] == "" or "APPROX-PRODUCT" in r[18] for r in leg_b):
        raise SystemExit("APPROX-LABEL-STOP")
    return {
        "conserved": conserved,
        "both_year": both_year_total,
        "paired": pstat["=ALL-CORRIDORS-TOTAL"]["n"],
        "pool_census": pool_census,
        "prod_blank": prod_blank,
        "slices": dict(slice_counts),
    }


if __name__ == "__main__":
    print(main())
