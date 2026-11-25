import csv
import glob
import hashlib
import json
import os
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import pearsonr, spearmanr
from shapely.geometry import Point
from shapely.strtree import STRtree
from shapely import wkt
import statsmodels.api as sm

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "attribution", "analysis", "renttax-ecological")
MANIFEST = os.path.join(ROOT, "attribution", "analysis", "wave-manifest.csv")

APPEAL = "dossier-2e/dossier-work/d-ownership/appeal_reductions.csv"
PIP = "attribution/analysis/portfolio-geography/pip_audit.csv"
CLUSTER = "attribution/analysis/cluster-portfolio/pin10_cluster_map.csv"
ROLLUP = "attribution/analysis/portfolio-geography/precinct_rollup.csv"
BLOCKS = "verified/stage-1/M5-census-blocks-2020.csv"
CHAR = "attribution/captures/e13-reschar-ward-universe.csv"
COMM = "attribution/captures/e14-commval-ward-universe.csv"
ACS_DIR = "verified/stage-4"

SHA_PIN = {
    APPEAL: "525c5ef3e9e24523c0b08a3cbf3af727b4adb7966309ee6ade3e7f1ed474e691",
    PIP: "0cddeea38ef22e5df8d20e40fb8585691c41b4504fc45a8b0673d7f61831d9ae",
    CLUSTER: "e0186d2c9546e5471aa2fead8f513da0ab0ee060571134a11d36487ffb1780ce",
    ROLLUP: "6e3e0c235a7479a1ee69d671cf6fbc11e35a8e58a06e13703c8c9449cd1e480c",
    BLOCKS: "fe280065fec35e65a34ce5b112cdcef45c06903de890a6768105999e5f60d278",
    CHAR: "84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662",
    COMM: "439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211",
}
ACS_SHA = {
    "acs_17031060400.json": "a9475492401e5a3ffeca76a7037cd5028567b294fc8bb333cdb3f27ef6905214",
    "acs_17031060500.json": "67f65e3b9ddff6e4151b90f14dd1274f17a31a94140f4f9d90665841bdba1f98",
    "acs_17031061000.json": "5e9ee3d42ae7b6df031b600f8a19fa8987ff47ab5dbc6de89169f7e677777d86",
    "acs_17031061100.json": "244fc4a4f0227fa6ba30c1620bc7713122e2cf5f9fd5851c2fd6202e57a03fcf",
    "acs_17031061200.json": "cad796e5fbd2f3db5a272252fd978937b9720cc3393cd479b44209b8bb54df61",
    "acs_17031061500.json": "e0076ec708be844b45f400d54f450c7711fd68f9d2f0fe05848c7b2782af3584",
    "acs_17031061901.json": "49be9d6737156712c12e8d75e5c8226e5f7ada22510c8f4232df0d617ab467c4",
    "acs_17031061902.json": "1d0491dbf188976137be82bb6238feb71632cbb37848f285e428c0fa9b3f3172",
    "acs_17031062000.json": "e392cdec249fe31a2ed2d602c039c4ae95fdf8a14e5771ec1dbd3354a417ff4e",
    "acs_17031062100.json": "b337eedd94cb8f136c11edeff126a4edf0339847d0be76d752767c3e68e97300",
    "acs_17031062200.json": "36b9a8eb8761fd3e073e9e971c3180311c9700ee68d6a2041051885b984e09c9",
    "acs_17031062300.json": "d78f821ea3c6b1d59673e9e578b8b3ab911c0a87430525c3a97f0448b60a096b",
    "acs_17031062400.json": "fc4833666c9aa7957f46520886aa9e84bf4322cd371b2e5f284af22978211ba6",
    "acs_17031062900.json": "151bc3320bda784f3950b3a71c6a62f0504efed66ba25538fbd17a9876f2fa32",
    "acs_17031063000.json": "b8fa28b4cf6632267138201d34c4f883dfce9c787b51e5da2e723811f2dedda8",
    "acs_17031063100.json": "b1196c588122c5dc097e7d4ad1274fcb4ca7d9356c94348c78f82689252a1181",
    "acs_17031063200.json": "c71882040fccddab0086093c5dc7bbe723a8d089a79319a9bb05810c86a3594b",
    "acs_17031063301.json": "925241be6e789dda28958d30a771d87f921edd75c5664228e79a8145238fab3e",
    "acs_17031063302.json": "064a57325a865f5b4a1f0ba6c69e44f63303c47cd749e44d46d050e26d043e01",
    "acs_17031063303.json": "b26103a5aae07433389e0d34be94c998a936c22677c56eea248a6e826bf36bac",
    "acs_17031063400.json": "b75eedf6294a23c0e1663fd53e59c19d4eed11e209d0580325655695496ee235",
    "acs_17031831900.json": "257206b9e55d38e739ca8bb04371eb65580a8cd38a6bc78b222a3cb26182dc9a",
    "acs_17031832000.json": "96700327c2fd6d4531547a8d0dd67abd8dd0979be630e964b196737635be5382",
}

VARIANTS = ("WARD44_ONLY", "CITYWIDE_IN_UNIVERSE")
MODES = ("INCLUDING_APPROX", "EXCLUDING_APPROX")
CLASS_CODES = ("211", "295", "212", "206")
REGRESSORS = ("mean_certified_value", "mean_age", "class_share_211", "class_share_295",
              "class_share_212", "class_share_206")
MODEL_TERMS = ("OUTCOME_APPEAL_SUCCESS", "OUTCOME_EFFECTIVE_RATE")
METRICS = (("CERTIFIED_VALUE", "mean_certified_value"),
           ("APPEAL_SUCCESS", "appeal_success_rate"),
           ("EFFECTIVE_RATE", "mean_effective_rate"))
REFERENCE_YEAR = 2024

PANEL_HEADER = [
    "variant", "boundary_mode", "geoid", "tract", "block_group",
    "n_parcels", "n_appeal_events", "n_approx_parcels",
    "appeal_success_rate", "n_appeal_success_blank",
    "mean_mailed_certified_ratio", "n_ratio_blank",
    "mean_effective_rate", "n_effective_rate_blank",
    "median_gross_rent", "n_rent_blank",
    "mean_age", "n_age_blank",
    "class_share_211", "class_share_295", "class_share_212", "class_share_206",
    "class_share_other", "n_class_blank",
    "apt_share", "n_apt_blank",
    "mean_market_value", "n_market_value_blank",
    "mean_certified_value", "n_certified_value_blank",
]
CORR_HEADER = ["variant", "boundary_mode", "print_order", "metric", "stat",
               "value", "p_value", "n", "blank_pairs"]
OLS_HEADER = ["variant", "boundary_mode", "model", "term", "coefficient",
              "std_error", "t_value", "p_value", "n", "r_squared"]
SENS_HEADER = ["variant", "kind", "metric", "stat", "including_approx",
               "excluding_approx", "delta_excluding_minus_including",
               "n_including", "n_excluding"]

BLANKS = Counter()


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_inputs():
    for rel, pinned in SHA_PIN.items():
        path = os.path.join(ROOT, rel)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + rel)
        actual = sha256(path)
        if actual != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + rel + " " + actual)
    for name, pinned in ACS_SHA.items():
        path = os.path.join(ROOT, ACS_DIR, name)
        if not os.path.isfile(path):
            raise SystemExit("INPUT-MISSING-STOP: " + path)
        actual = sha256(path)
        if actual != pinned:
            raise SystemExit("SHA-MISMATCH-STOP: " + name + " " + actual)


def load(rel):
    with open(os.path.join(ROOT, rel), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write_csv(name, header, rows):
    path = os.path.join(OUT, name)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return path


def number(value):
    if value is None or str(value).strip() == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


def fmt(value):
    if value is None or (isinstance(value, float) and not np.isfinite(value)):
        return ""
    if isinstance(value, float):
        return format(value, ".10f").rstrip("0").rstrip(".")
    return str(value)


def load_rent():
    rent = {}
    for name in sorted(ACS_SHA):
        with open(os.path.join(ROOT, ACS_DIR, name), encoding="utf-8") as fh:
            data = json.load(fh)
        header = data[0]
        ridx = header.index("B25064_001E")
        sidx, cidx, tidx, bidx = (header.index(k) for k in
                                  ("state", "county", "tract", "block group"))
        for row in data[1:]:
            geoid = row[sidx] + row[cidx] + row[tidx] + row[bidx]
            value = number(row[ridx])
            if value is None or value < 0:
                BLANKS["acs_rent_bg"] += 1
                value = None
            rent[geoid] = {"rent": value, "tract": row[tidx],
                           "block_group": row[bidx]}
    return rent


def load_block_geometries():
    polys = []
    geoids = []
    with open(os.path.join(ROOT, BLOCKS), newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            geoid = row["block_full"]
            if not geoid:
                continue
            polys.append(wkt.loads(row["the_geom"]))
            geoids.append(geoid)
    return polys, geoids, STRtree(polys)


def assign_block_groups(rent):
    polys, geoids, tree = load_block_geometries()
    cluster_bg = {}
    for row in load(PIP):
        cid = row["cluster_id"]
        lon, lat = number(row["lon"]), number(row["lat"])
        geoid = None
        if lon is None or lat is None:
            BLANKS["cluster_coordinates"] += 1
        else:
            point = Point(lon, lat)
            hits = sorted((geoids[i] for i in tree.query(point)
                           if polys[i].contains(point)))
            if hits:
                geoid = hits[0][:12]
            else:
                BLANKS["cluster_no_polygon"] += 1
        if geoid is not None and geoid not in rent:
            BLANKS["cluster_outside_acs_bg"] += 1
            geoid = None
        cluster_bg[cid] = geoid
    return cluster_bg


def load_appeal():
    agg = defaultdict(lambda: {"events": 0, "success": 0, "success_valid": 0,
                               "ratio_sum": 0.0, "ratio_n": 0,
                               "effective_sum": 0.0, "effective_n": 0,
                               "value_sum": 0.0, "value_n": 0})
    for row in load(APPEAL):
        if row["stage"] != "CERTIFIED":
            continue
        pin = row["pin10"]
        mailed, certified = number(row["mailed_value_sum"]), number(row["certified_value_sum"])
        reduction = number(row["reduction_dollars"])
        a = agg[pin]
        a["events"] += 1
        if mailed is None:
            BLANKS["mailed"] += 1
        if certified is None:
            BLANKS["certified"] += 1
        if reduction is None:
            BLANKS["certified_dollars"] += 1
        if mailed is not None and certified is not None:
            a["success_valid"] += 1
            if certified < mailed:
                a["success"] += 1
            if certified > 0:
                a["ratio_sum"] += mailed / certified
                a["ratio_n"] += 1
            else:
                BLANKS["ratio_zero_denominator"] += 1
        if certified is not None:
            a["value_sum"] += certified
            a["value_n"] += 1
            if certified > 0 and reduction is not None:
                a["effective_sum"] += reduction / certified
                a["effective_n"] += 1
            else:
                BLANKS["effective_rate_undefined"] += 1
    return agg


def load_controls():
    char = {}
    for row in load(CHAR):
        pin = row["pin"][:10]
        year = number(row["year"])
        card = number(row["card"])
        key = (-(year if year is not None else -1),
               card if card is not None else float("inf"), row["row_id"])
        prev = char.get(pin)
        if prev is None or key < prev[0]:
            char[pin] = (key, row)
    comm = {}
    for row in load(COMM):
        digits = "".join(ch for ch in row["keypin"] if ch.isdigit())[:10]
        year = number(row["year"])
        value = number(row["finalmarketvalue"])
        prev = comm.get(digits)
        if value is None:
            BLANKS["market_value"] += 1
        item = (value is None, -(year if year is not None else -1),
                value if value is not None else 0.0)
        if prev is None or item < prev:
            comm[digits] = item
    return char, comm


def build_parcels():
    rent = load_rent()
    cluster_bg = assign_block_groups(rent)
    appeal = load_appeal()
    char, comm = load_controls()
    ward = {row["precinct_id"]: row["in_ward44"] for row in load(ROLLUP)}
    pin_cluster = {row["pin10"]: row["cluster_id"] for row in load(CLUSTER)}
    pip = {row["cluster_id"]: row for row in load(PIP)}
    parcels = []
    for pin in sorted(appeal):
        cid = pin_cluster.get(pin)
        if cid is None:
            BLANKS["pin_without_cluster"] += 1
            continue
        piprow = pip.get(cid)
        if piprow is None:
            BLANKS["cluster_without_pip"] += 1
            continue
        geoid = cluster_bg.get(cid)
        if geoid is None:
            BLANKS["pin_without_bg"] += 1
            continue
        a = appeal[pin]
        c = char.get(pin)
        yrblt = number(c[1]["char_yrblt"]) if c else None
        age = REFERENCE_YEAR - yrblt if yrblt is not None and yrblt > 0 else None
        if age is None:
            BLANKS["building_age"] += 1
        cls = c[1]["class"] if c else ""
        if not cls:
            BLANKS["class"] += 1
        apts = c[1]["char_apts"] if c else ""
        if not apts:
            BLANKS["apts"] += 1
        market = comm.get(pin)
        value = market[2] if market else None
        if value is None:
            BLANKS["market_value_parcel"] += 1
        p = {
            "pin10": pin,
            "geoid": geoid,
            "ward44": ward.get(piprow["precinct_id"]) == "TRUE",
            "approx": piprow["approx_boundary"] == "TRUE",
            "events": a["events"],
            "success_rate": a["success"] / a["success_valid"] if a["success_valid"] else None,
            "ratio": a["ratio_sum"] / a["ratio_n"] if a["ratio_n"] else None,
            "effective": a["effective_sum"] / a["effective_n"] if a["effective_n"] else None,
            "certified_value": a["value_sum"] / a["value_n"] if a["value_n"] else None,
            "rent": rent[geoid]["rent"],
            "age": age,
            "class": cls,
            "apt": apts not in ("", "None", "0"),
            "market_value": value,
        }
        for key in ("success_rate", "ratio", "effective", "certified_value", "rent"):
            if p[key] is None:
                BLANKS["parcel_" + key] += 1
        parcels.append(p)
    return parcels, rent


def mean_or_none(values):
    vals = [v for v in values if v is not None]
    return (sum(vals) / len(vals), len(vals)) if vals else (None, 0)


def build_panel(parcels, rent):
    panel = []
    for variant in VARIANTS:
        cohort = [p for p in parcels if p["ward44"]] if variant == "WARD44_ONLY" else parcels
        for mode in MODES:
            rows = [p for p in cohort if not (mode == "EXCLUDING_APPROX" and p["approx"])]
            groups = defaultdict(list)
            for p in rows:
                groups[p["geoid"]].append(p)
            for geoid in sorted(groups):
                ps = groups[geoid]
                success, ns = mean_or_none(p["success_rate"] for p in ps)
                ratio, nr = mean_or_none(p["ratio"] for p in ps)
                effective, ne = mean_or_none(p["effective"] for p in ps)
                age, na = mean_or_none(p["age"] for p in ps)
                value, nv = mean_or_none(p["certified_value"] for p in ps)
                market, nm = mean_or_none(p["market_value"] for p in ps)
                classified = [p["class"] for p in ps if p["class"]]
                n_class_blank = len(ps) - len(classified)
                shares = {code: sum(1 for c in classified if c == code) / len(classified)
                          if classified else None for code in CLASS_CODES}
                other = (sum(1 for c in classified if c not in CLASS_CODES) / len(classified)
                         if classified else None)
                apts = [p["apt"] for p in ps]
                r = rent[geoid]
                row = [variant, mode, geoid, r["tract"], r["block_group"],
                       len(ps), sum(p["events"] for p in ps),
                       sum(1 for p in ps if p["approx"]),
                       fmt(success), len(ps) - ns,
                       fmt(ratio), len(ps) - nr,
                       fmt(effective), len(ps) - ne,
                       fmt(r["rent"]), 0 if r["rent"] is not None else 1,
                       fmt(age), len(ps) - na,
                       fmt(shares["211"]), fmt(shares["295"]),
                       fmt(shares["212"]), fmt(shares["206"]),
                       fmt(other), n_class_blank,
                       fmt(sum(apts) / len(apts)) if apts else "", 0 if apts else len(ps),
                       fmt(market), len(ps) - nm,
                       fmt(value), len(ps) - nv]
                panel.append(row)
    return panel


def panel_lookup(panel):
    out = {}
    for row in panel:
        out[(row[0], row[1], row[2])] = {
            "geoid": row[2],
            "rent": number(row[14]),
            "appeal_success_rate": number(row[8]),
            "mean_effective_rate": number(row[12]),
            "mean_certified_value": number(row[26]),
            "mean_age": number(row[16]),
            "class_share_211": number(row[18]),
            "class_share_295": number(row[19]),
            "class_share_212": number(row[20]),
            "class_share_206": number(row[21]),
        }
    return out


def correlation_rows(lookup):
    rows = []
    for variant in VARIANTS:
        for mode in MODES:
            keys = sorted(k for k in lookup if k[0] == variant and k[1] == mode)
            for order, (label, field) in enumerate(METRICS, start=1):
                pairs = [(lookup[k]["rent"], lookup[k][field]) for k in keys
                         if lookup[k]["rent"] is not None and lookup[k][field] is not None]
                blanks = len(keys) - len(pairs)
                if len(pairs) >= 3:
                    x = [a for a, _ in pairs]
                    y = [b for _, b in pairs]
                    pr, pp = pearsonr(x, y)
                    sr, sp = spearmanr(x, y)
                else:
                    pr = pp = sr = sp = None
                for stat, value, pvalue in (("PEARSON_R", pr, pp), ("SPEARMAN_RHO", sr, sp)):
                    rows.append([variant, mode, order, label, stat,
                                 fmt(value), fmt(pvalue), len(pairs), blanks])
    return rows


def ols_rows(lookup):
    rows = []
    for variant in VARIANTS:
        for mode in MODES:
            keys = sorted(k for k in lookup if k[0] == variant and k[1] == mode)
            fields = ("rent",) + REGRESSORS + ("appeal_success_rate", "mean_effective_rate")
            cases = []
            for key in keys:
                vals = [lookup[key][f] for f in fields]
                if all(v is not None for v in vals):
                    cases.append(vals)
            for model, outcome in zip(MODEL_TERMS, ("appeal_success_rate", "mean_effective_rate")):
                if len(cases) < len(REGRESSORS) + 2:
                    rows.append([variant, mode, model, "INSUFFICIENT_CASES", "", "", "", "",
                                 len(cases), ""])
                    continue
                y = np.array([c[0] for c in cases], dtype=float)
                names = list(REGRESSORS) + [outcome]
                xcols = []
                for idx, term in enumerate(fields[1:], start=1):
                    if term in names:
                        xcols.append(np.array([c[idx] for c in cases], dtype=float))
                X = sm.add_constant(np.column_stack(xcols), has_constant="add")
                fit = sm.OLS(y, X).fit()
                terms = ["CONSTANT"] + names
                for term, coef, se, t, p in zip(terms, fit.params, fit.bse, fit.tvalues, fit.pvalues):
                    rows.append([variant, mode, model, term, fmt(coef), fmt(se), fmt(t),
                                 fmt(p), len(cases), fmt(fit.rsquared)])
    return rows


def sensitivity_rows(corr, ols):
    rows = []
    index = {}
    for r in corr:
        index.setdefault((r[0], r[3], r[4], "CORRELATION"), {})[r[1]] = (r[5], r[7])
    for r in ols:
        key = (r[0], r[2], r[3], "OLS")
        index.setdefault(key, {})[r[1]] = (r[4], r[8])
    for key in sorted(index):
        entry = index[key]
        inc = entry.get("INCLUDING_APPROX", ("", 0))
        exc = entry.get("EXCLUDING_APPROX", ("", 0))
        a, b = number(inc[0]), number(exc[0])
        rows.append([key[0], key[3], key[1] + "|" + key[2], "value",
                     inc[0], exc[0], fmt(b - a) if a is not None and b is not None else "",
                     inc[1], exc[1]])
    return rows


def upsert_manifest(path, row):
    with open(path, newline="", encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    header = lines[0]
    kept = [line for line in lines[1:] if not line.startswith("E22-RENTTAX,")]
    kept.append(",".join(row))
    kept.sort(key=lambda line: line.split(",")[0])
    with open(path, "w", newline="", encoding="utf-8") as fh:
        fh.write(header + "\n")
        for line in kept:
            fh.write(line + "\n")


def main():
    for key in ("mailed", "certified", "certified_dollars", "acs_rent_bg",
                "cluster_coordinates", "cluster_no_polygon", "cluster_outside_acs_bg",
                "pin_without_cluster", "cluster_without_pip", "pin_without_bg",
                "ratio_zero_denominator", "effective_rate_undefined",
                "building_age", "class", "apts", "market_value", "market_value_parcel"):
        BLANKS[key] += 0
    verify_inputs()
    parcels, rent = build_parcels()
    panel = build_panel(parcels, rent)
    lookup = panel_lookup(panel)
    corr = correlation_rows(lookup)
    ols = ols_rows(lookup)
    sens = sensitivity_rows(corr, ols)
    write_csv("e22-blockgroup-panel.csv", PANEL_HEADER, panel)
    write_csv("e22-correlations.csv", CORR_HEADER, corr)
    write_csv("e22-ols.csv", OLS_HEADER, ols)
    write_csv("e22-sensitivity.csv", SENS_HEADER, sens)
    panel_path = os.path.join(OUT, "e22-blockgroup-panel.csv")
    upsert_manifest(MANIFEST, [
        "E22-RENTTAX", "ANALYSIS", "ATTR-ANA-E22", "", "",
        ";".join(PANEL_HEADER), "1", "2026-11-25",
        os.path.relpath(panel_path, ROOT), sha256(panel_path), str(len(panel)),
    ])
    census = {
        "parcels": len(parcels),
        "ward44_parcels": sum(1 for p in parcels if p["ward44"]),
        "approx_parcels": sum(1 for p in parcels if p["approx"]),
        "acs_bg": len(rent),
        "panel_rows": len(panel),
        "correlation_rows": len(corr),
        "ols_rows": len(ols),
        "sensitivity_rows": len(sens),
        "blanks": dict(sorted(BLANKS.items())),
    }
    print(json.dumps(census, sort_keys=True))


if __name__ == "__main__":
    main()
