#!/usr/bin/env python
"""Stage 2c extraction: 2026 ENR DetailExport fixed-width -> precinct CSVs.

Streams verified/stage-2/E8-2026-detail-export.txt (never loads fully).
Layout (311 chars, UTF-8), empirically derived and cross-checked vs E8s:
  [0:1]     record type      1=turnout, 2=contest/option
  [1:6]     contest id
  [6:11]    option sequence
  [11:16]   precinct sequence
  [16:21]   votes
  [21:26]   registered
  [26:31]   ballots
  [31:101]  contest label        (70)
  [101:151] option/candidate name(50)
  [151:201] party name           (50)
  [201:204] party code           (3)
  [204:254] precinct label       (50)  "Ward NN Precinct NN"
  [254:304] jurisdiction name    (50)
  [304:311] trailing codes       (7)
"""
import csv, hashlib, os, re, collections

BASE = "/home/greenknight/ward44-model"
SRC = os.path.join(BASE, "verified/stage-2/E8-2026-detail-export.txt")
OUT = os.path.join(BASE, "tables")
BANNER = "# UNOFFICIAL until proclamation"

# manifest (form) contest id -> (file contest id, kind)
# file ids run 10 lower than the /elections/results/42 form ids for these contests.
REF_MAP = [
    ("203", "00193", "The Cook County Millionaire Amendment for Property Tax Relief"),
    ("204", "00194", "Restart Chicago Gunshot Detection"),
    ("205", "00195", "Permanent Chicago Festival Space"),
    ("206", "00196", "Chicago Cost Recovery from Midway Blitz"),
    ("207", "00197", "ADVISORY QUESTION REGARDING MILLIONAIRES SURCHARGE"),
    ("208", "00198", "ADVISORY QUESTION REGARDING CHICAGO LAND OWNERS"),
]
SB_MAP = [("121", "00111")] + [("%d" % (122 + i), "%05d" % (112 + i)) for i in range(20)]

REF_FILE = {f: (m, lab) for m, f, lab in REF_MAP}
SB_FILE = {f: m for m, f in SB_MAP}

PREC_RE = re.compile(r"Ward (\d\d) Precinct (\d\d)")

def pk(prec_label):
    m = PREC_RE.fullmatch(prec_label)
    if not m:
        return None
    return int(m.group(1)), int(m.group(2))

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        fh.write(BANNER + "\n")
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)

def main():
    ref_rows = []          # (contest_id,label,ward,precinct,wp,option,votes)
    sb_rows = []           # (contest_id,label,ward,precinct,wp,candidate,party,votes)
    turn_rows = []         # (ward,precinct,wp,registered,ballots)
    wide = {}              # (ward,precinct) -> {yes_207:.., no_207:..}
    wide_label = {}
    counts = collections.Counter()
    optlabel = collections.defaultdict(dict)   # file cid -> {opt: 'Yes'/'No'}
    issues = []

    with open(SRC, encoding="utf-8", newline="") as fh:
        for lineno, raw in enumerate(fh, 1):
            line = raw.rstrip("\r\n")
            if len(line) != 311:
                issues.append("line %d width %d" % (lineno, len(line)))
                continue
            rt = line[0]
            if rt == "1":
                pl = line[204:254].rstrip()
                k = pk(pl)
                if k is None:
                    issues.append("line %d bad precinct %r" % (lineno, pl))
                    continue
                ward, pct = k
                wp = ward * 1000 + pct
                turn_rows.append((ward, pct, wp, int(line[21:26]), int(line[26:31])))
                counts["turnout"] += 1
                continue
            if rt != "2":
                issues.append("line %d bad type %r" % (lineno, rt))
                continue
            cid = line[1:6]
            if cid not in REF_FILE and cid not in SB_FILE:
                continue
            pl = line[204:254].rstrip()
            k = pk(pl)
            if k is None:
                issues.append("line %d bad precinct %r" % (lineno, pl))
                continue
            ward, pct = k
            wp = ward * 1000 + pct
            votes = int(line[16:21])
            label = line[31:101].rstrip()
            if cid in REF_FILE:
                mid, mlab = REF_FILE[cid]
                opt = line[101:151].rstrip()
                optseq = line[6:11]
                optlabel[cid][optseq] = opt
                ref_rows.append((mid, mlab, ward, pct, wp, opt, votes))
                counts["ref:" + mid] += 1
                d = wide.setdefault((ward, pct), {})
                key = ("yes_" if opt == "Yes" else "no_") + mid
                if key in d:
                    issues.append("duplicate wide cell %s at %s" % (key, pl))
                d[key] = votes
                wide_label[mid] = mlab
            else:
                mid = SB_FILE[cid]
                cand = line[101:151].rstrip()
                party = line[151:201].rstrip()
                sb_rows.append((mid, label, ward, pct, wp, cand, party, votes))
                counts["sb:" + mid] += 1

    os.makedirs(OUT, exist_ok=True)

    # referenda long
    ref_path = os.path.join(OUT, "referenda_2026_precincts.csv")
    ref_rows.sort(key=lambda r: (int(r[0]), r[4], 0 if r[5] == "Yes" else 1))
    write_csv(ref_path,
              ["contest_id", "contest_label", "ward", "precinct", "ward_precinct", "option", "votes"],
              ref_rows)

    # referenda wide, ordered yes/no by manifest id
    ref_ids = [m for m, _, _ in REF_MAP]
    wide_header = ["ward", "precinct", "ward_precinct"]
    for mid in ref_ids:
        wide_header += ["yes_" + mid, "no_" + mid]
    wide_path = os.path.join(OUT, "referenda_2026_wide.csv")
    wide_rows = []
    for (ward, pct) in sorted(wide, key=lambda x: (x[0], x[1])):
        d = wide[(ward, pct)]
        row = [ward, pct, ward * 1000 + pct]
        for mid in ref_ids:
            row += [d.get("yes_" + mid, ""), d.get("no_" + mid, "")]
        wide_rows.append(row)
    write_csv(wide_path, wide_header, wide_rows)

    # schoolboard
    sb_path = os.path.join(OUT, "schoolboard_2026_precincts.csv")
    sb_rows.sort(key=lambda r: (int(r[0]), r[4], r[5]))
    write_csv(sb_path,
              ["contest_id", "contest_label", "ward", "precinct", "ward_precinct", "candidate", "party", "votes"],
              sb_rows)

    # turnout
    turn_path = os.path.join(OUT, "turnout_2026_precincts.csv")
    turn_rows.sort(key=lambda r: (r[0], r[1]))
    write_csv(turn_path,
              ["ward", "precinct", "ward_precinct", "registered", "ballots"],
              turn_rows)

    print("ISSUES:", len(issues))
    for x in issues[:20]:
        print("  ", x)
    print("counts:", dict(counts))
    print("turnout rows:", len(turn_rows),
          "reg=", sum(r[3] for r in turn_rows),
          "ballots=", sum(r[4] for r in turn_rows))
    print("ref long rows:", len(ref_rows), "wide rows:", len(wide_rows))
    print("sb rows:", len(sb_rows))
    print("\noption label map (file cid -> {optseq: Yes/No}):")
    for cid in sorted(optlabel):
        print("  ", cid, optlabel[cid])
    print("\nSHA256:")
    for p in (ref_path, wide_path, sb_path, turn_path):
        print("  %s  %s" % (sha256(p), os.path.basename(p)))

if __name__ == "__main__":
    main()
