#!/usr/bin/env python3
"""VP1 independent verifier: byte-identical rebuild, parent integrity, invariants."""
import csv, hashlib, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(ROOT)
WORKSPACE = os.path.dirname(os.path.dirname(BASE))
DERIVED = ["vp1-assessed-panel.csv", "vp1-market-panel.csv", "vp1-sales-panel.csv",
           "vp1-crosscheck.csv", "vp1-gap-census.csv"]
PARENTS = {
    "attribution/analysis/n2-corridor/n2-corridor-axis.csv": "bd462753ef01a4ff24a7a2df74ef94e63bb06e7cdea1500427ee54049c588a79",
    "attribution/captures/crs-deeds-wrecking-v1/deeds-parcels-wave1.csv": "b6cfe3476591c486d074d2f885a51eeb2cc701b2077f670812d7070bf45af697",
    "attribution/captures/e6e7-source-manifest.csv": "a94264ee20f7fc7603bdd846e042ae08447f67fa19ae2bc398708272faa4e2d6",
    "attribution/captures/e13-reschar-ward-universe.csv": "84c6c79b49728cada2da0953c20ef2b5fb06ea499deab3c2cc007981cd16d662",
    "attribution/captures/e14-commval-ward-universe.csv": "439ddeba08c538660904e979772f4dd0158a1f9a4bb672008c71f33bc3b87211",
    "attribution/CHARGE-ATTR-VP1-VALUE-PANEL-CAPTURE-v1.md": "bbc3e95138dc27fa72c364fcc5ff7df536ebc924d94c0771676317c6fb96c194",
    "attribution/CHARGE-ATTR-T13R-PINPLACEMENT-v1.md": "ce477628f02a3011eca700f3b0a63f67a38537394b74d9614221aeca3d040a74",
}
ALLOWED = {"datacatalog.cookcountyil.gov", "crs.cookcountyclerkil.gov"}
fails = []
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

# 1. parents unchanged
for rel, want in PARENTS.items():
    got = sha(os.path.join(WORKSPACE, rel))
    if got != want:
        fails.append("PARENT DRIFT " + rel)
n = sum(1 for _ in os.listdir(os.path.join(BASE, "e6-details")))
if n != 318:
    fails.append("E6-DETAILS COUNT " + str(n))

# 2. probe byte-stable
snap = "/tmp/vp1-probe-snapshot.md"
if os.path.exists(snap) and sha(snap) != sha(os.path.join(ROOT, "vp1-source-probe.md")):
    fails.append("PROBE BYTE DRIFT")

# 3. byte-identical rebuild
tmp = tempfile.mkdtemp(prefix="vp1-verify-")
subprocess.run([sys.executable, os.path.join(ROOT, "build_vp1.py"), tmp],
               check=True, capture_output=True)
for name in DERIVED:
    if sha(os.path.join(ROOT, name)) != sha(os.path.join(tmp, name)):
        fails.append("DERIVED SHA DRIFT " + name)
shutil.rmtree(tmp)

# 4. chunk-log discipline
rows = list(csv.DictReader(open(os.path.join(ROOT, "chunk-log.csv"), newline="")))
if any(r["host"] not in ALLOWED for r in rows):
    fails.append("FOREIGN HOST")
if any(r["attempt"] not in ("1", "2", "3") for r in rows):
    fails.append("RETRY > 3")
for r in rows:
    if r["status"] not in ("CAPTURED", "FAILED", "FAILED-AFTER-3"):
        fails.append("BAD STATUS " + r["fetch_id"])

# 5. derived invariants
axis = {r["pin10"] for r in csv.DictReader(
    (l for l in open(os.path.join(WORKSPACE, "attribution/analysis/n2-corridor/n2-corridor-axis.csv"), newline="") if not l.startswith("#")))}
for name, col in (("vp1-assessed-panel.csv", "pin10"), ("vp1-market-panel.csv", "pin10"),
                  ("vp1-sales-panel.csv", "pin10")):
    for r in csv.DictReader(open(os.path.join(ROOT, name), newline="")):
        if r[col] not in axis:
            fails.append("NON-AXIS " + name + " " + r[col]); break
sales = list(csv.DictReader(open(os.path.join(ROOT, "vp1-sales-panel.csv"), newline="")))
if sum(1 for r in sales if not r["sale_price"].strip()) != 136:
    fails.append("BLANK COUNT")
if len({(r["pin10"], r["year"], r["pin14"], r["row_id"]) for r in
        csv.DictReader(open(os.path.join(ROOT, "vp1-assessed-panel.csv"), newline=""))}) != 457565:
    fails.append("ASSESSED GRAIN DUP")

print("VERIFY", "PASS" if not fails else "FAIL", "checks=parents7+details+probe+derived5+log+invariants")
for f in fails:
    print(" -", f)
sys.exit(1 if fails else 0)
