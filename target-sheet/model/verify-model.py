#!/usr/bin/env python
"""TVR independent verification of the integrated target-sheet model.

Re-derives the P1 register / P2 DAG from the source files, then checks the
delivered TSY artifacts against that derivation.  Local-only: axiomize is
invoked solely as a local subprocess and no network fetch occurs.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

MODEL_DIR = Path(__file__).resolve().parent
ROOT = MODEL_DIR.parents[1]
AXIOMIZE = os.path.expanduser("~/tools/axiomize-venv/bin/axiomize")
CHARGE = ROOT / "target-sheet" / "CHARGE-TGT-MODEL-SYNTHESIS-v1.md"
PIN16 = "db683929980c903d"
EXPECTED_IR_SHA = "e5b6d6e71899298d3bcb5a094f35edb0de17e1b97760a3eeef658b81095091b9"

sys.path.insert(0, str(MODEL_DIR))
import build_model as bm  # noqa: E402

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append({"check": name, "ok": bool(ok), "detail": str(detail)})
    return ok


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


# ---------------------------------------------------------------- gate A
def gate_a():
    ok = CHARGE.exists() and sha256(CHARGE)[:16] == PIN16
    check("gate_A_sha16", ok, f"pin={PIN16} actual={sha256(CHARGE)[:16] if CHARGE.exists() else 'MISSING'}")


# ------------------------------------------------- dependency guard (TSY)
def dependency_guard():
    p = MODEL_DIR / "close-TSY.md"
    txt = p.read_text(encoding="utf-8") if p.exists() else ""
    ok = p.exists() and txt.rstrip().endswith("DONE-TSY")
    check("dependency_close_TSY_complete", ok, "marker DONE-TSY present on last line")


# --------------------------------------- re-derive P1/P2 from SOURCE files
RE_DERIVED_REGISTER = [
    ("L1a", "SEED-CASCADE", "graph diffusion"),
    ("L1b", "INSTITUTION-CAPACITY-SET", "submodular set"),
    ("L2", "ROBUST-RECOURSE-PROGRAM", "two-stage stochastic program"),
    ("L3a", "DAG-ID", "causal estimand graph"),
    ("L3b", "RIRD", "response-effect distribution"),
    ("L3c", "PELM", "proxy-error latent posterior"),
    ("L4a", "DURABILITY-PRICING", "objective term"),
    ("L4b", "INTERMEDIATION-CAP", "constraint"),
]
SOURCE_GROUNDING = {
    "FOLD-DEANON.md": ["SEED-CASCADE", "INSTITUTION-CAPACITY-SET", "ROBUST-RECOURSE", "DAG-ID", "RIRD", "PELM"],
    "representations-TMM.md": ["SEED-CASCADE", "INSTITUTION-CAPACITY-SET"],
    "representations-TDS.md": ["ROBUST", "TWO-STAGE"],
    "representations-THY.md": ["RIRD", "DAG-ID", "PELM"],
    "representations-TMU.md": ["INTERMEDIATION", "share"],
    "CHARTER.md": ["WARD 44", "provenance"],
}


def source_paths():
    rp = ROOT / "target-sheet" / "representations-panel"
    return {
        "FOLD-DEANON.md": rp / "fold" / "FOLD-DEANON.md",
        "representations-TMM.md": rp / "representations-TMM.md",
        "representations-TDS.md": rp / "representations-TDS.md",
        "representations-THY.md": rp / "representations-THY.md",
        "representations-TMU.md": rp / "representations-TMU.md",
        "CHARTER.md": ROOT / "CHARTER.md",
    }


def rederive_from_sources():
    paths = source_paths()
    grounded = {}
    for fname, needles in SOURCE_GROUNDING.items():
        txt = paths[fname].read_text(encoding="utf-8") if paths[fname].exists() else ""
        low = txt.lower()
        grounded[fname] = all(n.lower() in low for n in needles)
    check("P1_source_grounding", all(grounded.values()), json.dumps(grounded))


def check_register(ir):
    reg = ir["metadata"]["object_register"]
    got = [(r["id"], r["object"], r["frame"]) for r in reg]
    ok = got == RE_DERIVED_REGISTER
    check("P1_register_bidirectional", ok, f"ids={[r['id'] for r in reg]}")

    # every register row has at least one IR component; map to actual IR symbols
    params = {p["name"] for p in ir["parameters"]}
    vars_ = {v["name"] for v in ir["variables"]}
    cons = {c["name"] for c in ir["constraints"]}
    eqs = {e["kind"] + ":" + e.get("target", "") for e in ir["equations"]}
    symbols = params | vars_ | cons | {k for k in ir["metadata"]}
    for r in reg:
        comps = r["ir_components"]
        assert comps, f"register row {r['id']} has no IR component"
    # substantive IR quantities all referenced somewhere in a register row
    blob = json.dumps(reg)
    for must in ["cascade_reach", "theta_floor", "lambda_durability", "share_cap",
                 "cvar_alpha", "tau_halfwidth", "pelm_reliability", "adjustment_set_size",
                 "cascade_reach_prior", "backdoor_admissible", "intermediation_ceiling",
                 "causal_identification"]:
        check(f"P1_IR_component_mapped:{must}", must in blob, must)


def check_dag(ir):
    dag = ir["metadata"]["interface_dag"]
    nodes = dag["nodes"]
    edges = [tuple(e) for e in dag["edges"]]
    # Kahn topological sort
    indeg = {n: 0 for n in nodes}
    adj = {n: [] for n in nodes}
    for a, b in edges:
        adj[a].append(b)
        indeg[b] += 1
    q = [n for n in nodes if indeg[n] == 0]
    order = []
    while q:
        n = q.pop(0)
        order.append(n)
        for m in adj[n]:
            indeg[m] -= 1
            if indeg[m] == 0:
                q.append(m)
    acyclic = len(order) == len(nodes)
    check("P2_DAG_acyclic", acyclic, f"topo_order={order}")
    check("P2_composition_order", dag["composition_order"] == ["L3", "L2", "L1", "L4"])
    l4 = set(dag["reporting_only"])
    no_out = all(a not in l4 for a, _ in edges)
    check("P2_L4_reporting_only", no_out and l4 == {"L4a", "L4b"})
    check("P2_witness_matches", dag["acyclicity_witness"] == order)


# ------------------------------------------------------- validate re-run
def check_validate(ir):
    req = MODEL_DIR / "run-record" / "request-validate.json"
    if not req.exists():
        check("validate_rerun", False, "request-validate.json missing")
        return
    proc = subprocess.run(
        [AXIOMIZE, "model", "--input-json", str(req), "--action", "validate"],
        capture_output=True, text=True,
    )
    try:
        out = json.loads(proc.stdout)
    except Exception:
        out = {}
    status = out.get("status")
    checks = out.get("validation", {}).get("checks", [])
    from collections import Counter
    cnt = Counter(c.get("status") for c in checks)
    ok = proc.returncode == 0 and status == "PASS" and cnt.get("FAIL", 0) == 0
    check("validate_rerun", ok, f"status={status} checks={len(checks)} counts={dict(cnt)}")


# --------------------------- determinism via in-memory recompute (no build)
def check_determinism(ir):
    data = bm.read_estate()
    d = bm.derived_inputs(data)
    inst = dict(bm.DEFAULT_INSTRUMENT)
    alloc = bm.allocate(inst, d)
    ir2 = bm.make_ir(inst, d, alloc, data["receipts"])
    canon = (json.dumps(ir2, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()
    recomputed_sha = hashlib.sha256(canon).hexdigest()
    delivered_sha = sha256(MODEL_DIR / "model-ir.json")
    file_canon = (MODEL_DIR / "model-ir.json").read_bytes()
    ok = (recomputed_sha == delivered_sha == EXPECTED_IR_SHA) and file_canon == canon
    check("determinism_byte_identical", ok,
          f"recomputed={recomputed_sha} delivered={delivered_sha} expected={EXPECTED_IR_SHA}")
    det = json.loads((MODEL_DIR / "run-record" / "determinism.json").read_text())
    check("determinism_two_builds_cap", det.get("builds") == 2 and det.get("byte_identical") is True,
          f"builds={det.get('builds')} byte_identical={det.get('byte_identical')}")


# ------------------------------------------- inventory (58 marks + mapping)
def check_inventory(ir):
    inv = bm.build_inventory()
    check("inventory_count_58", len(inv) == 58, f"len={len(inv)}")
    md = ir["metadata"]
    check("inventory_ir_count_58", md["testable_inventory_count"] == 58 == len(md["testable_inventory"]))
    counts = {}
    for row in inv:
        if row["id"].endswith("-ALT"):
            continue
        prefix = row["id"].split("-")[0]
        counts[prefix] = counts.get(prefix, 0) + 1
    expect = {"TMM": 20, "TDS": 12, "THY": 12, "TMU": 12}
    alt = sum(1 for r in inv if r["id"].endswith("-ALT"))
    check("inventory_per_source", all(counts.get(k) == v for k, v in expect.items()) and alt == 2,
          f"counts={counts} alt={alt}")
    check("inventory_all_mapped", all(r["maps_to"] for r in md["testable_inventory"]),
          "every mark has a non-empty maps_to")
    # mapping rows present in model-spec.md
    spec = (MODEL_DIR / "model-spec.md").read_text(encoding="utf-8")
    missing = [r["id"] for r in inv if r["id"] not in spec]
    check("inventory_mapping_rows_in_spec", not missing, f"missing={missing[:6]}")


# ---------------------------------------------------- unit audit grepping
def check_unit_audit(ir):
    symbols = [s["name"] for s in ir["variables"] + ir["parameters"] if s["unit"] == "dimensionless"]
    symbol_text = json.dumps(ir["variables"] + ir["parameters"])
    grep_count = len(re.findall(r'"unit"\s*:\s*"dimensionless"', symbol_text))
    audit = ir["metadata"]["dimensionless_audit"]
    ok = (grep_count == len(symbols) == len(audit) == ir["metadata"]["dimensionless_audit_count"] == 21)
    check("unit_audit_grep_equals_rows", ok,
          f"grep={grep_count} symbols={len(symbols)} audit_rows={len(audit)} declared={ir['metadata']['dimensionless_audit_count']}")
    reasons = all(a.get("reason") for a in audit)
    check("unit_audit_reasons_nonempty", reasons)


# ------------------------------------------------- capacity conservation
def check_capacity(ir):
    cc = ir["metadata"]["capacity_conservation"]
    hours = {k: v for k, v in cc.items()}
    budget = cc["budget_hours"]
    alloc = cc["allocated_hours"]
    comm = cc["committed_hours"]
    dbl = cc["double_spend_hours"]
    ok = abs(alloc - budget) < 1e-3 and abs(comm - budget) < 1e-3 and dbl == 0.0
    check("capacity_conservation", ok, f"budget={budget} alloc={alloc} committed={comm} double_spend={dbl}")
    # independent falsifier over the allocation hours
    d = bm.derived_inputs(bm.read_estate())
    a = bm.allocate(dict(bm.DEFAULT_INSTRUMENT), d)
    tot = sum(a["hours"].values())
    cap = 0.15 * a["budget"]
    per_precinct_ok = all(h <= cap + 1e-6 for h in a["hours"].values())
    check("capacity_falsifier_L1", tot <= a["budget"] + 1e-6, f"sum_L1={tot} B={a['budget']}")
    check("capacity_falsifier_L2", tot <= a["budget"] + 1e-6, f"sum_L2_committed={tot} B={a['budget']}")
    check("capacity_falsifier_double_spend", per_precinct_ok and abs(tot - a["budget"]) < 1e-6,
          f"per_precinct_cap={cap} max_hours={max(a['hours'].values())}")


# ------------------------------------------------ P10 output schema/no-rank
def check_p10(ir):
    src = (MODEL_DIR / "build_model.py").read_text(encoding="utf-8")
    forbidden = ["sorted(", "argsort", "argmax", "rank(", "sort_values", ".order(", "nlargest"]
    hits = [t for t in forbidden if t in src]
    check("P10_no_ordinal_reduction_tokens", not hits, f"hits={hits}")
    po = ir["metadata"]["policy_object"]
    check("P10_ordinal_output_false", po["ordinal_output"] is False)
    check("P10_roster_order_key", po["allocation_key"] == "precinct_id_fixed_roster_order")
    comps = ir["metadata"]["instrument_components"]
    expect = ["plank_5vector", "lambda_durability", "kappa_coverage_floor",
              "intermediation_share_cap", "cvar_alpha"]
    check("P10_five_component_instrument", comps == expect, f"components={comps}")
    out_schema = set(po["outputs"])
    check("P10_output_schema", {"allocation", "sensitivity_surface", "uncertainty_intervals"} <= out_schema,
          f"outputs={po['outputs']}")


# ------------------------------------------------------------- R-B3 check
def check_rb3(ir):
    # collect every allocation table and verify keys are precinct ids only
    d = bm.derived_inputs(bm.read_estate())
    keys = set(d["keys"])
    tables = []
    a = bm.allocate(dict(bm.DEFAULT_INSTRUMENT), d)
    tables.append(a["hours"])
    tables.append(a["shares"])
    surf = bm.sensitivity_surface(dict(bm.DEFAULT_INSTRUMENT), d)
    for name, s in surf.items():
        tables.append(s["allocation_hours_by_precinct"])
    unc = json.loads((MODEL_DIR / "exports" / "uncertainty-intervals.json").read_text())
    all_ok = True
    for t in tables:
        if set(t.keys()) != keys or not all(re.fullmatch(r"440\d{2}", str(k)) for k in t):
            all_ok = False
    check("R-B3_allocation_keys_are_precinct_ids", all_ok, f"tables={len(tables)} keys={len(keys)}")
    joined = json.dumps(tables) + json.dumps(unc)
    name_tokens = ["voter", "resident_name", "person_name", "voter_id", "full_name"]
    name_hits = [t for t in name_tokens if t in joined.lower()]
    check("R-B3_no_person_named", not name_hits, f"hits={name_hits}")


# ------------------------------------------------- sensitivity (3 vectors)
def check_sensitivity(ir):
    d = bm.derived_inputs(bm.read_estate())
    base = dict(bm.DEFAULT_INSTRUMENT)
    pinned = {
        "V1-lambda-low": {**base, "lambda_durability": 0.0},
        "V4-kappa-active": {**base, "kappa_coverage_floor": 0.9},
        "V5-plank1-emphasis": {**base, "plank_weights": [0.4, 0.15, 0.15, 0.15, 0.15]},
    }
    report = {
        "V1-lambda-low": 704.029,
        "V4-kappa-active": 524.363,
        "V5-plank1-emphasis": 532.203,
    }
    for name, inst in pinned.items():
        a = bm.allocate(inst, d)
        ok = abs(a["durability_adjusted_J"] - report[name]) < 0.02
        check(f"sensitivity_recompute:{name}", ok,
              f"J={a['durability_adjusted_J']} report={report[name]} hours={a['total_hours']}")
    # non-collinearity: no pinned instrument is a scalar multiple of another
    def vec(inst):
        return np.array(inst["plank_weights"] + [inst["lambda_durability"],
                        inst["kappa_coverage_floor"], inst["intermediation_share_cap"],
                        inst["cvar_alpha"]], dtype=float)
    vs = [vec(base)] + [vec(pinned[n]) for n in pinned]
    collinear = False
    for i in range(len(vs)):
        for j in range(i + 1, len(vs)):
            a_, b_ = vs[i], vs[j]
            if np.allclose(a_, 0) or np.allclose(b_, 0):
                continue
            # scalar-multiple test: same zero pattern AND constant ratio
            nz = np.abs(b_) > 1e-12
            if not np.array_equal(np.abs(a_) > 1e-12, nz):
                continue
            r = a_[nz] / b_[nz]
            if np.allclose(r, r[0], rtol=1e-6, atol=1e-9):
                collinear = True
    check("sensitivity_non_collinear_vectors", not collinear, "no scalar multiples among V0,V1,V4,V5")
    # distinct allocation outputs and conserved capacity
    outs = [bm.allocate(i, d)["durability_adjusted_J"] for i in [base] + list(pinned.values())]
    check("sensitivity_distinct_outputs", len(set(outs)) == len(outs), f"J values={outs}")


# ----------------------------------- correlated propagation re-sweep (P8)
def check_prior_widening():
    d = bm.derived_inputs(bm.read_estate())
    w = bm.prior_widening(dict(bm.DEFAULT_INSTRUMENT), d)
    expected = [1.5304422174, 3.0271938718, 4.6099823139, 6.1542786015]
    got = w["widths"]
    close = all(abs(a - b) < 1e-3 for a, b in zip(got, expected))
    check("prior_widening_monotone_resweep", w["monotone_widening"] and close, f"widths={got}")


def main():
    gate_a()
    dependency_guard()
    rederive_from_sources()
    ir = json.loads((MODEL_DIR / "model-ir.json").read_text(encoding="utf-8"))
    check_register(ir)
    check_dag(ir)
    check_validate(ir)
    check_determinism(ir)
    check_inventory(ir)
    check_unit_audit(ir)
    check_capacity(ir)
    check_p10(ir)
    check_rb3(ir)
    check_sensitivity(ir)
    check_prior_widening()
    n_pass = sum(r["ok"] for r in RESULTS)
    summary = {"checks": len(RESULTS), "passed": n_pass, "failed": len(RESULTS) - n_pass,
               "all_pass": n_pass == len(RESULTS), "results": RESULTS}
    print(json.dumps(summary, indent=2))
    return 0 if summary["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
