#!/usr/bin/env python3
import csv
import hashlib
import importlib.util
import re
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

BASE = Path("/home/greenknight/ward44-model")
CAP = BASE / "attribution/captures/crs-deeds-wrecking-v1"
spec = importlib.util.spec_from_file_location("fetch_crs_deeds", CAP / "fetch_crs_deeds.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

PUNCT = set(".,#&'()-/_")
UNIT_TOKENS = {"#", "APT", "APARTMENT", "UNIT", "STE", "SUITE", "FL", "FLOOR"}


def rows(path):
    with path.open(newline="", encoding="utf-8-sig") as fh:
        yield from csv.DictReader(fh)


def name_norm(raw):
    s = (raw or "").upper()
    s = "".join(" " if c in PUNCT else c for c in s)
    toks = s.split()
    for i in range(1, len(toks) - 1):
        if toks[i] in UNIT_TOKENS and toks[i + 1].isdigit():
            toks = toks[:i]
            break
    return " ".join(toks)


def parse_date(raw):
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", (raw or "").strip())
    if not m:
        return None
    try:
        return datetime(int(m.group(3)), int(m.group(1)), int(m.group(2))).date()
    except ValueError:
        return None


def universe(path, field, entity_field):
    out = defaultdict(lambda: {"entities": set(), "verbatim": set()})
    for r in rows(path):
        raw = r.get(field, "")
        if not raw.strip():
            continue
        key = name_norm(raw)
        out[key]["entities"].add(r.get(entity_field, ""))
        out[key]["verbatim"].add(raw)
    return out


def flags(norm, uni):
    f = []
    if len(norm.split()) == 1:
        f.append("COMMON-NAME-SINGLE-TOKEN")
    ent = len(uni[norm]["entities"])
    if ent > 1:
        f.append(f"MULTI-ENTITY-{ent}")
    if ent >= 5:
        f.append(f"HIGH-FREQ-{ent}")
    return ";".join(f) if f else "NONE"


def write(name, header, records):
    path = CAP / name
    with path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(records)
    return path


def main():
    wave = list(rows(CAP / "wave1-universe.csv"))
    chunk = list(csv.reader((CAP / "chunk-log.csv").open(newline="")))
    summaries = {}
    for r in chunk:
        if len(r) > 12 and r[3] == "result-summary":
            summaries[r[1]] = r[12]
    bridge = list(rows(BASE / "attribution/analysis/t13r-pin-placement/t13r-placed-wrecking-address-bridge.csv"))
    permit_dates = defaultdict(list)
    for r in bridge:
        if r["ward_precinct"] in {"44002", "44016"}:
            permit_dates[r["pin10"]].append((r["permit_id"], r["issue_date"][:10]))
    permit_dates["1420311011"].append(("N2975507", "2026-10-28"))

    parcel_rows = []
    catalog = {}
    no_text = []
    class_counter = Counter()
    excluded_counter = Counter()
    pin_meta = {}
    for pin in wave:
        p10, p14 = pin["pin10"], pin["pin14"]
        result_path = CAP / f"{p10}.html"
        if not result_path.exists():
            continue
        total, docs = F.parse_result(result_path.read_bytes())
        extra_paths = sorted(CAP.glob(f"{p10}-page*.html"))
        for path in extra_paths:
            _, extra = F.parse_result(path.read_bytes())
            known = {d["doc_number"] for d in docs}
            docs.extend(d for d in extra if d["doc_number"] not in known)
        result_sha = F.sha_bytes(result_path.read_bytes())
        pin_meta[p10] = {"result_total": total, "page_rows": len(docs), "result_sha": result_sha}
        for d in docs:
            d["class"], d["type_normalized"] = F.classify(d["doc_type"])
            if d["class"] == "EXCLUDED-CLASS":
                excluded_counter[d["type_normalized"]] += 1
                continue
            class_counter[d["class"]] += 1
            docnum = d["doc_number"]
            detail_path = CAP / f"crs-doc-{docnum}.html"
            text_path = CAP / f"crs-doc-{docnum}.txt"
            if not detail_path.exists() or not text_path.exists():
                continue
            fields = F.detail_fields(detail_path.read_bytes())
            dump = text_path.read_text(encoding="utf-8")
            if fields["no_text_layer"]:
                no_text.append(docnum)
            names = fields["grantors"] + fields["grantees"]
            missing = [n for n in names if n not in dump]
            if missing:
                raise RuntimeError(f"name trace failure doc {docnum}: {missing}")
            catalog[docnum] = {
                "doc_number": docnum, "doc_class": d["class"],
                "document_type": d["type_normalized"],
                "recorded_date": fields["recorded_date"],
                "grantors": ";".join(fields["grantors"]),
                "grantees": ";".join(fields["grantees"]),
                "detail_sha": F.sha_bytes(detail_path.read_bytes()),
                "text_sha": F.sha_bytes(text_path.read_bytes()),
                "text_layer": "NO-TEXT-LAYER" if fields["no_text_layer"] else "TEXT-LAYER",
            }
            ordering = []
            for permit_id, issued in permit_dates[p10]:
                dd = parse_date(fields["recorded_date"])
                if dd is None:
                    ordering.append(f"{permit_id}:NULL-DATE")
                elif dd.isoformat() > issued:
                    ordering.append(f"{permit_id}:DEMOLITION-BEFORE-SALE")
                elif dd.isoformat() < issued:
                    ordering.append(f"{permit_id}:SALE-BEFORE-DEMOLITION")
                else:
                    ordering.append(f"{permit_id}:SAME-DAY")
            parcel_rows.append([
                p10, p14, pin["ward_precinct"], pin["basis"], docnum,
                d["internal_id"], d["doc_id"], d["doc_type"], d["type_normalized"],
                d["class"], fields["document_type"], fields["recorded_date"],
                fields["execution_date"], fields["consideration"],
                ";".join(fields["grantors"]), ";".join(fields["grantees"]),
                fields["legal_reference"], "", catalog[docnum]["text_layer"],
                total, len(docs), result_sha, catalog[docnum]["detail_sha"],
                catalog[docnum]["text_sha"], ";".join(f"{i}:{v}" for i, v in permit_dates[p10]),
                ";".join(ordering),
                "T13L-[SS]-SITUS-SNAPSHOT" if pin["basis"] == "BRIDGE" else "",
            ])

    latest = {}
    for p10 in {r[0] for r in parcel_rows}:
        candidates = []
        for r in parcel_rows:
            if r[0] != p10 or r[9] != "DEED-CLASS":
                continue
            dd = parse_date(r[11])
            if dd:
                candidates.append((dd, int(r[4]) if r[4].isdigit() else -1, r))
        if candidates:
            best = max(candidates, key=lambda x: (x[0], x[1]))
            latest[p10] = id(best[2])
    for r in parcel_rows:
        r[17] = "LATEST-DEED" if id(r) in latest.values() else ""

    write("deeds-parcels-wave1.csv",
          ["pin10", "pin14", "ward_precinct", "basis", "doc_number", "internal_doc_id",
           "doc_id", "doc_type_result", "doc_type_normalized", "doc_class",
           "document_type_detail", "recorded_date", "execution_date", "consideration",
           "grantors", "grantees", "legal_reference", "latest_deed_flag", "text_layer",
           "result_total_docs", "page_rows", "result_page_sha256", "detail_page_sha256",
           "text_dump_sha256", "wrecking_permits", "sell_through_ordering", "ss_caveat"],
          parcel_rows)

    write("documents-catalog.csv",
          ["doc_number", "doc_class", "document_type", "recorded_date", "grantors",
           "grantees", "detail_sha256", "text_sha256", "text_layer"],
          [[v["doc_number"], v["doc_class"], v["document_type"], v["recorded_date"],
            v["grantors"], v["grantees"], v["detail_sha"], v["text_sha"], v["text_layer"]]
           for _, v in sorted(catalog.items())])

    donor = universe(BASE / "attribution/captures/isbe-d2-38699-contributors.csv", "donor_name_verbatim", "raw_line")
    owner = universe(BASE / "dossier-2e/dossier-work/d-ownership/owner_year.csv", "owner_name", "pin10")
    lobby = universe(BASE / "attribution/captures/lob-clients-full.csv", "name", "client_id")
    universes = [("DONOR", donor), ("OWNER", owner), ("LOBBYIST-CLIENT", lobby)]
    grantees = defaultdict(lambda: {"pins": set(), "n": 0, "verbatim": set()})
    for r in parcel_rows:
        if r[9] != "DEED-CLASS":
            continue
        for raw in [x for x in r[15].split(";") if x]:
            key = name_norm(raw)
            grantees[key]["pins"].add(r[0])
            grantees[key]["n"] += 1
            grantees[key]["verbatim"].add(raw)
    match_rows = []
    for key in sorted(grantees):
        for uname, uni in universes:
            if key not in uni:
                continue
            g = grantees[key]
            verbatim = sorted(g["verbatim"])
            match_rows.append([
                uname, key, ";".join(verbatim), name_norm(verbatim[0]),
                "EXACT-VERBATIM" if any(v in uni[key]["verbatim"] for v in verbatim) else "DECLARED-NORMALIZED",
                "VERBATIM" if any(v in uni[key]["verbatim"] for v in verbatim) else "CASE+PUNCT+WS",
                flags(key, uni), len(uni[key]["entities"]), len(uni[key]["verbatim"]),
                ";".join(sorted(uni[key]["verbatim"])[:5]),
                len(g["pins"]), g["n"], ";".join(sorted(g["pins"])),
                "NAME-MATCH-LEAD-NOT-IDENTITY",
            ])
    write("deeds-owner-name-match.csv",
          ["universe", "grantee_normalized", "grantee_verbatim", "name_norm_applied",
           "match_type", "normalization_path", "collision_flag", "universe_entity_count",
           "universe_verbatim_variants", "universe_name_verbatim_sample",
           "pin_count", "grantee_occurrence_count", "pin10s", "lead_flag"],
          match_rows)

    order_counter = Counter()
    order_pins = defaultdict(set)
    for r in parcel_rows:
        for item in r[25].split(";"):
            if ":" in item:
                cls = item.split(":", 1)[1]
                order_counter[cls] += 1
                order_pins[cls].add(r[0])
    top_grantees = Counter()
    for key, g in grantees.items():
        top_grantees[key] += g["n"]
    n_grantee_occ = sum(top_grantees.values())
    by_universe = Counter(r[0] for r in match_rows)
    all_deed_pins = {r[0] for r in parcel_rows if r[9] == "DEED-CLASS"}
    n_latest = sum(1 for r in parcel_rows if r[17] == "LATEST-DEED")
    n_zero = sum(1 for p in wave if p["pin10"] in pin_meta and pin_meta[p["pin10"]]["result_total"] == 0)
    n_failed = sum(1 for r in chunk if len(r) > 5 and r[5] == "FAILED")
    lines = [
        "# T13D deed capture — Wave 1 summary",
        "",
        "Facts only. Grantee of record is not beneficial owner. Every name match is a LEAD, never an identity.",
        "",
        "## Capture census",
        "",
        f"- Wave-1 universe: {len(wave)} distinct pin10 (all 1:1 pin14); fetched: {len(pin_meta)}; ZERO-DOCS: {n_zero}; FAILED fetch rows: {n_failed}.",
        f"- Result-page documents across fetched pins: {sum(p['result_total'] for p in pin_meta.values())}.",
        f"- In-scope document rows: {sum(class_counter.values())} = DEED-CLASS {class_counter['DEED-CLASS']} + DEED-CLASS-NEAR {class_counter['DEED-CLASS-NEAR']}.",
        f"- Distinct detail pages saved: {len(catalog)}; NO-TEXT-LAYER documents: {len(set(no_text))} ({';'.join(sorted(set(no_text)))}).",
        f"- EXCLUDED-CLASS documents counted, not captured: {sum(excluded_counter.values())}.",
        f"- LATEST-DEED flags: {n_latest} pins of {len(all_deed_pins)} pins with >=1 dated DEED-CLASS row.",
        "",
        "## Two-source count",
        "",
        "- Result-page total vs page rows parsed, per pin, is carried in `chunk-log.csv` result-summary rows; in-scope deed rows vs distinct detail pages saved is the captured-document comparison. Shared documents are stored once and referenced from every pin row.",
        "",
        "## Doc-type vocabulary actually returned (DEED-CLASS exact cells)",
        "",
    ]
    for k, v in sorted(Counter(r[8] for r in parcel_rows if r[9] == "DEED-CLASS").items()):
        lines.append(f"- {k}: {v}")
    if not any(r[9] == "DEED-CLASS" for r in parcel_rows):
        lines.append("- none")
    lines += ["", "## Grantee concentration (deed-class grantee-name occurrences)", ""]
    for key, n in top_grantees.most_common(10):
        lines.append(f"- {key}: {n}/{n_grantee_occ} = {n / n_grantee_occ:.4f}" if n_grantee_occ else f"- {key}: {n}")
    lines += [
        "",
        "## Name-match leads (never identities)",
        "",
        f"- Match rows: {len(match_rows)}; distinct grantee names matched: {len({r[1] for r in match_rows})}.",
    ]
    for uname, n in sorted(by_universe.items()):
        lines.append(f"- {uname}: {n} match rows.")
    lines += [
        "- Every match row carries a collision_flag (NONE or MULTI-ENTITY-n/HIGH-FREQ-n/COMMON-NAME-SINGLE-TOKEN) and a lead_flag.",
        "",
        "## Sell-through ordering counts (latest or dated deed vs wrecking permit issue date)",
        "",
    ]
    for cls in ("DEMOLITION-BEFORE-SALE", "SALE-BEFORE-DEMOLITION", "SAME-DAY", "NULL-DATE"):
        lines.append(f"- {cls}: {order_counter[cls]} permit-deed pairs over {len(order_pins[cls])} parcels.")
    lines += [
        "- Every bridge-derived pin row carries `T13L-[SS]-SITUS-SNAPSHOT`: the address is a situs snapshot, not a year-of-event assertion.",
        "",
        "## Excluded-class census",
        "",
    ]
    for k, v in sorted(excluded_counter.items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"- {k}: {v}")
    lines.append("")
    (CAP / "deeds-summary.md").write_text("\n".join(lines), encoding="utf-8")

    print("parcel_rows", len(parcel_rows), "catalog", len(catalog), "matches", len(match_rows),
          "latest", n_latest, "no_text", len(set(no_text)))


if __name__ == "__main__":
    main()
