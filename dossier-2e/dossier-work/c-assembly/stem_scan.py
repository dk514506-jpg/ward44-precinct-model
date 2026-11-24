#!/usr/bin/env python3
# Seat C — facts-only stem scan (charge A6). Writes stem-scan.log and reports quoted-vs-prose.
import re, sys

BASE="/home/greenknight/ward44-model/dossier-2e/dossier-work/c-assembly"
STEMS=["gentrif","corrupt","pay-to-play","kickback","upscale","displac","speculat",
       "patronage","shady","scheme","tied to","linked to","bought the alderman","capture"]
FILES=[f"{BASE}/donor-development-dossier.md", f"{BASE}/donor_news_ties.csv",
       f"{BASE}/close-report-2e.md"]

lines=[]
lines.append("FACTS-ONLY STEM SCAN — charge A6 (case-insensitive)")
lines.append("Date: 2026-11-24. Seat C.")
lines.append("Stems: "+", ".join(STEMS))
lines.append("")
for path in FILES:
    txt=open(path,encoding="utf-8").read()
    lines.append(f"=== {path.split('/')[-1]} ===")
    for s in STEMS:
        n=len(re.findall(re.escape(s), txt, re.I))
        if n:
            # show context for each hit
            for m in re.finditer(re.escape(s), txt, re.I):
                ctx=txt[max(0,m.start()-80):m.start()+80].replace("\n"," ")
                lines.append(f"  HIT {s} x{n}: ...{ctx}...")
        else:
            lines.append(f"  {s:<22} 0")
    lines.append("")

# classify: is each hit inside a quotation mark span?
def quoted_spans(t):
    # Pair curly opening/closing quotes, and treat straight-quote pairs per line.
    spans=[]
    for lm in re.finditer(r"[^\n]+", t):
        line=lm.group(0); base=lm.start()
        open_at=None
        for m in re.finditer(r"[\u201c\u201d\"]", line):
            ch=m.group(0)
            if ch=="\u201c":
                if open_at is None: open_at=base+m.start()
            elif ch=="\u201d":
                if open_at is not None:
                    spans.append((open_at, base+m.end())); open_at=None
            else:  # straight quote: alternate
                if open_at is None: open_at=base+m.start()
                else: spans.append((open_at, base+m.end())); open_at=None
    return spans

lines.append("=== QUOTED-VS-PROSE CLASSIFICATION ===")
for path in FILES:
    txt=open(path,encoding="utf-8").read()
    sp=quoted_spans(txt)
    for s in STEMS:
        for m in re.finditer(re.escape(s), txt, re.I):
            inside=any(a<=m.start()<b for a,b in sp)
            lines.append(f"  {path.split('/')[-1]}: {s} at {m.start()} -> {'QUOTED' if inside else 'PROSE'}")
lines.append("")
lines.append("Charter requirement: zero hits outside verbatim-quoted news sentences.")
open(f"{BASE}/stem-scan.log","w").write("\n".join(lines)+"\n")
print("\n".join(lines[-25:]))
