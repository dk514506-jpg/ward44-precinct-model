#!/usr/bin/env python3
"""CHARGE-ATTR-CAP-D2-EXTRACT-v1 parser (pure capture, local tool only).

Parses the D-2 text (pdftotext -layout) into itemized-contribution rows.
Verbatim capture only: no normalization, no name cleaning, no repair.
"""
import csv, hashlib, re, sys, os

CAP = "attribution/captures"
TXT = os.path.join(CAP, "isbe-d2-text")

INPUTS = [
    ("38699", "2026-04-01_2026-06-30"),
    ("38699", "2026-07-01_2026-09-30"),
    ("18257", "2026-04-01_2026-06-30"),
    ("18257", "2026-07-01_2026-09-30"),
]

DATELINE = re.compile(r'^\s*(\d{1,2}/\d{1,2}/\d{4})\s+(\$[\d,]+\.\d{2})\s+(\$[\d,]+\.\d{2})\s*$')
PAGENUM = re.compile(r'^\s*\d{1,3}\s*$')
HDR = "NAME OF POLITICAL COMMITTEE"
PART1 = "PART 1: INDIVIDUAL CONTRIBUTIONS"
TOTALPART = "TOTAL FOR THIS PART:"

def split_annot(line):
    """Return (left_text, employer, occupation) with annotation labels kept verbatim."""
    emp = occ = ""
    left = line
    for lbl, key in (("Employer:", "emp"), ("Occupation:", "occ")):
        i = left.find(lbl)
        if i != -1:
            val = left[i + len(lbl):].strip()
            if key == "emp": emp = val
            else: occ = val
            left = left[:i]
    return left.rstrip(), emp, occ

def parse_file(committee_id, period):
    path = os.path.join(TXT, f"{committee_id}-{period}.txt")
    raw = open(path, encoding="utf-8").read()
    pages = raw.split(HDR)
    rows = []
    anomalies = []
    filer_name = ""
    part1_pages = []
    page_totals = {}
    total_datel / None
    return rows, anomalies

# placeholder - real implementation below
