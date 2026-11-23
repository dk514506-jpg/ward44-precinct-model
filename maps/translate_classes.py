#!/usr/bin/env python
"""Stage 8b Task 1: official CCAO class-code translation.

Source of truth: raw/stage-8b/ccao-classcode-2024-12-16.pdf (CCAO, revised
12/16/24), text extracted to raw/stage-8b/ccao-classcode-2024-12-16.txt.
Descriptions are taken VERBATIM from that document; buckets are assigned by
matching the document's own wording (documented per code in the census).
Codes absent from the doc -> special_unclear. No memory-based mapping.
"""
import collections
import csv
import hashlib
import os
import re

ROOT = '/home/greenknight/ward44-model'
DOC = f'{ROOT}/raw/stage-8b/ccao-classcode-2024-12-16.pdf'
TXT = f'{ROOT}/raw/stage-8b/ccao-classcode-2024-12-16.txt'
PARCELS = f'{ROOT}/tables/w44_parcels_stage8.csv'
OUT = f'{ROOT}/tables/class_translation.csv'

CODE_RE = re.compile(r'^(EX|RR|[1-9]-\d{2})\b\s*(.*)$')
# section headers used to attribute a bare code (EX/RR/1-00/1-90) that the PDF
# prints with no inline description
SECTION_HINTS = {
    'EX': 'Exempt Property',
    'RR': 'Railroad Property',
}


def parse_doc():
    lines = [ln.strip() for ln in open(TXT, encoding='utf-8').read().splitlines()]
    out = {}
    order = []
    i = 0
    while i < len(lines):
        m = CODE_RE.match(lines[i])
        if not m:
            i += 1
            continue
        code, first = m.group(1), m.group(2).strip()
        parts = [first] if first else []
        j = i + 1
        while j < len(lines):
            nxt = lines[j]
            if CODE_RE.match(nxt):
                break
            # stop at section / class headers and page furniture
            if re.match(r'^(Major Class|Regression Classes|Non-Regression Classes|'
                        r'[IVX]+\.|Exempt and Railroad|Residential$|Vacant$|'
                        r'Multi-Family$|Commercial$|Industrial$|Not-For-Profit|'
                        r'Class (6b|7a|7b|7c|3)\b|Historic Residence|'
                        r'Affordable Housing|CDU =)', nxt):
                break
            if nxt == '':
                # blank line only terminates if the next non-blank is a header/code
                k = j
                while k < len(lines) and lines[k] == '':
                    k += 1
                if k < len(lines) and (CODE_RE.match(lines[k]) or
                                       re.match(r'^(Major Class|[IVX]+\.)', lines[k])):
                    break
                j += 1
                continue
            if re.fullmatch(r'\d{1,2}', nxt):  # page number
                j += 1
                continue
            parts.append(nxt)
            j += 1
        desc = ' '.join(parts).strip()
        desc = re.sub(r'\s+', ' ', desc)
        if code not in out:
            out[code] = desc
            order.append(code)
        i = j
    for code, hint in SECTION_HINTS.items():
        if code in out and not out[code]:
            out[code] = hint
    return out, order


def norm(code):
    """Observed CSV codes are 3 digits without a dash (211) or EX/RR/NO-R5."""
    c = str(code).strip()
    if c in ('EX', 'RR', 'NO-R5'):
        return c
    if re.fullmatch(r'[1-9]\d{2}', c):
        return f'{c[0]}-{c[1:]}'
    return c


# Bucket rules — each anchored in the document's own language. Keyed by code.
# Rationale recorded inline; census reproduces it as a table.
SINGLE = 'single_family'
FLAT = 'flat_2_6'
CONDO = 'condominium'
MULTI7 = 'multifamily_7plus'
COMM = 'commercial_mixed'
VACANT = 'vacant_special'
EXEMPT = 'institutional_exempt'
UNCLEAR = 'special_unclear'

BUCKETS = {
    # --- single-family residential (one- to four-unit detached/rowhouse forms)
    '2-02': SINGLE, '2-03': SINGLE, '2-04': SINGLE,
    '2-05': SINGLE, '2-06': SINGLE, '2-07': SINGLE, '2-08': SINGLE,
    '2-09': SINGLE, '2-10': SINGLE, '2-34': SINGLE, '2-78': SINGLE,
    '2-95': SINGLE,   # "Individually owned townhome or row house"
    # --- 2-11 is the doc's flat/2-6 apartment class; 2-12 is mixed use w/ <=6 units
    '2-11': FLAT,
    '2-12': COMM,     # mixed-use commercial/residential (doc wording)
    # --- condominium: doc names 2-99 "Residential condominium"
    '2-99': CONDO,
    # --- 2-97 special residential (condo building pre-division): doc wording says
    # condominium-in-formation, so condominium
    '2-97': CONDO,
    # --- other 2-series: garages, land, cooperative, B&B, SRO, farm, ag, misc
    '2-00': VACANT, '2-01': VACANT, '2-24': VACANT, '2-39': VACANT,
    '2-40': VACANT, '2-41': VACANT,
    '2-13': UNCLEAR,  # cooperative: ownership form not a bucket the doc defines
    '2-18': FLAT, '2-19': FLAT,   # B&B with <=6 rentable units
    '2-25': MULTI7,   # SRO rental building
    '2-36': COMM,     # "residential area on a parcel used primarily for commercial"
    '2-88': UNCLEAR,  # home improvement exemption
    '2-90': VACANT,   # minor improvement
    # --- 1-series vacant
    '1-00': VACANT, '1-90': VACANT,
    # --- major class 3: multi-family. 3-13/3-14/3-15/3-91/3-96/3-97 = 7+ units
    '3-00': VACANT, '3-01': VACANT,
    '3-13': MULTI7, '3-14': MULTI7, '3-15': MULTI7, '3-91': MULTI7,
    '3-96': MULTI7, '3-97': MULTI7,
    '3-18': COMM,     # mixed-use 7+ units / 20k-100k sf, <=35% commercial
    '3-99': CONDO,    # "Rental condominium"
    # --- major class 4: not-for-profit -> institutional
    '4-00': EXEMPT, '4-01': EXEMPT, '4-17': EXEMPT, '4-18': EXEMPT,
    '4-22': EXEMPT, '4-23': EXEMPT, '4-26': EXEMPT, '4-27': EXEMPT,
    '4-28': EXEMPT, '4-29': EXEMPT, '4-30': EXEMPT, '4-31': EXEMPT,
    '4-32': EXEMPT, '4-33': EXEMPT, '4-80': EXEMPT, '4-81': EXEMPT,
    '4-83': EXEMPT, '4-87': EXEMPT, '4-89': EXEMPT, '4-90': EXEMPT,
    '4-91': EXEMPT, '4-92': EXEMPT, '4-93': EXEMPT, '4-96': EXEMPT,
    '4-97': EXEMPT, '4-99': EXEMPT,
    # --- major class 5A commercial
    '5-00': COMM, '5-01': COMM, '5-16': COMM, '5-17': COMM, '5-22': COMM,
    '5-23': COMM, '5-26': COMM, '5-27': COMM, '5-28': COMM, '5-29': COMM,
    '5-30': COMM, '5-31': COMM, '5-32': COMM, '5-33': COMM, '5-35': COMM,
    '5-90': COMM, '5-91': COMM, '5-92': COMM, '5-97': COMM,
    '5-99': CONDO,    # "Commercial condominium unit" — doc says condominium
    # --- major class 5B industrial
    '5-50': COMM, '5-80': COMM, '5-81': COMM, '5-83': COMM, '5-87': COMM,
    '5-89': CONDO, '5-93': COMM,
    # --- incentive classes 6/7/8/9 -> keep their use; all are commercial or
    # industrial incentive unless the doc says multi-family (9-series)
    '6-37': COMM, '6-38': COMM, '6-51': COMM, '6-54': COMM, '6-55': COMM,
    '6-63': COMM, '6-66': COMM, '6-68': COMM, '6-69': COMM, '6-70': COMM,
    '6-71': COMM, '6-73': COMM, '6-77': COMM, '6-79': COMM, '6-81': COMM,
    '7-00': COMM, '7-01': COMM, '7-16': COMM, '7-17': COMM, '7-22': COMM,
    '7-23': COMM, '7-26': COMM, '7-27': COMM, '7-28': COMM, '7-29': COMM,
    '7-30': COMM, '7-31': COMM, '7-32': COMM, '7-33': COMM, '7-35': COMM,
    '7-42': COMM, '7-43': COMM, '7-45': COMM, '7-46': COMM, '7-47': COMM,
    '7-48': COMM, '7-52': COMM, '7-53': COMM, '7-56': COMM, '7-57': COMM,
    '7-58': COMM, '7-60': COMM, '7-61': COMM, '7-62': COMM, '7-64': COMM,
    '7-65': COMM, '7-67': COMM, '7-72': COMM, '7-74': COMM, '7-90': COMM,
    '7-92': COMM, '7-97': COMM, '7-98': CONDO, '7-99': CONDO,
    '8-00': COMM, '8-01': COMM, '8-16': COMM, '8-17': COMM, '8-22': COMM,
    '8-23': COMM, '8-27': COMM, '8-28': COMM, '8-29': COMM, '8-30': COMM,
    '8-31': COMM, '8-32': COMM, '8-33': COMM, '8-35': COMM, '8-80': COMM,
    '8-81': COMM, '8-90': COMM, '8-91': COMM, '8-92': COMM, '8-93': COMM,
    '8-97': COMM, '8-99': CONDO,
    '9-00': VACANT, '9-01': VACANT,
    '9-13': MULTI7, '9-14': MULTI7, '9-15': MULTI7, '9-18': COMM,
    '9-59': CONDO, '9-90': VACANT, '9-91': MULTI7, '9-96': MULTI7,
    '9-97': MULTI7,
    # --- exempt
    'EX': EXEMPT, 'RR': EXEMPT,
}

# Codes whose doc wording does not settle the bucket unambiguously. Per the
# brief, an ambiguous top-5 class (211, 299, 206, 315, EX) is declared here and
# assigned the doc's NEAREST definition.
AMBIGUOUS = {
    '3-14': ('multifamily_7plus',
             'Doc: "Two-or-three-story, non-fireproof building with corridor '
             'apartment or California type apartments, no corridors, exterior '
             'entrance" — gives NO unit count, so the flat(2-6)/multifamily(7+) '
             'boundary is not settled by the text. Nearest definition = Major '
             'Class 3 "Multi-Family" (rental apartments; 3-13 in the same section '
             'is explicitly 7+ units).'),
    '3-15': ('multifamily_7plus',
             'Doc: "Two-or-three story, non-fireproof corridor apartments or '
             'California type apartments, interior entrance" — gives NO unit count '
             '(this is a TOP-5 class, 244 parcels). Flat(2-6) vs multifamily(7+) '
             'is therefore AMBIGUOUS in the doc; nearest definition = Major Class 3 '
             '"Multi-Family", whose sibling 3-13 is explicitly seven-or-more units.'),
    '5-99': ('condominium',
             'Doc: "Commercial condominium unit" — condominium by ownership form, '
             'commercial by use. Bucket follows the doc noun "condominium"; the '
             'use axis would put it in commercial_mixed. Mixed axis, declared.'),
    '2-13': ('special_unclear',
             'Doc: "Cooperative" — a distinct ownership form with no unit-count or '
             'use detail; not resolvable to a bucket from the text alone.'),
}


def bucket_for(code, desc):
    """Bucket for a doc code: explicit AMBIGUOUS assignment wins, else BUCKETS."""
    if code in AMBIGUOUS:
        return AMBIGUOUS[code][0]
    return BUCKETS.get(code, UNCLEAR)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    doc, order = parse_doc()
    with open(f'{ROOT}/raw/stage-8b/ccao-classcode-codes.tsv', 'w',
              encoding='utf-8') as f:
        for c in order:
            f.write(f'{c}\t{doc.get(c, "")}\n')

    counts = collections.Counter(
        r['property_class'] for r in csv.DictReader(open(PARCELS)))
    observed = sorted(counts, key=lambda c: -counts[c])

    rows = []
    missing = []
    for code in observed:
        key = norm(code)
        if code == 'NO-R5':
            desc = 'No R5 class record joined for this PIN10 (declared gap, not a CCAO code)'
            bucket = UNCLEAR
        elif key in doc:
            desc = doc[key]
            bucket = bucket_for(key, desc)
        else:
            desc = 'NOT IN DOC'
            bucket = UNCLEAR
            missing.append(code)
        rows.append({'code': code, 'official_code': key,
                     'official_description': desc, 'bucket': bucket,
                     'ambiguous': 'YES' if key in AMBIGUOUS else '',
                     'parcels': counts[code]})

    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['code', 'official_code',
                                          'official_description', 'bucket',
                                          'ambiguous', 'parcels'])
        w.writeheader()
        w.writerows(rows)

    print(f'doc codes parsed: {len(doc)}')
    print(f'observed codes: {len(observed)}')
    print(f'unmapped (not in doc): {missing}')
    print(f'wrote {OUT} sha256={sha256(OUT)}')
    bc = collections.Counter(r['bucket'] for r in rows)
    print('bucket distribution (distinct codes):', dict(bc))
    print('bucket parcels:', dict(collections.Counter(
        {r['bucket']: 0 for r in rows})))
    agg = collections.Counter()
    for r in rows:
        agg[r['bucket']] += r['parcels']
    print('bucket parcels:', dict(agg))
    print('doc sha256:', sha256(DOC))
    print('txt sha256:', sha256(TXT))


if __name__ == '__main__':
    main()
