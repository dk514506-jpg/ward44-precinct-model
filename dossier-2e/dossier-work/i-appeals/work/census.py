#!/usr/bin/env python3
"""G3 census + integrity. Pure facts, no analysis."""
import csv, collections, sys

universe=set(l.strip() for l in open('work/universe_pin10.txt') if l.strip())

def report(name, path, pinnorm):
    rows=0
    keys=collections.Counter()
    yrs=collections.Counter()
    pins=set()
    outof=0
    fill=collections.Counter()
    practcols=sys.argv[2].split(',') if len(sys.argv)>2 else []
    with open(path,newline='') as f:
        r=csv.DictReader(f)
        for row in r:
            rows+=1
            pk=pinnorm(row)
            pins.add(pk)
            if pk not in universe: outof+=1
            y=row.get('tax_year') or row.get('year')
            yrs[y]+=1
            key=row.get('rowid') or row.get('row_id')
            keys[key]+=1
            for c in practcols:
                v=(row.get(c) or '').strip()
                if v: fill[c]+=1
    dups=sum(1 for k,v in keys.items() if v>1)
    duprows=sum(v-1 for k,v in keys.items() if v>1)
    print(f"### {name}")
    print(f"  rows={rows}")
    print(f"  distinct_pin10={len(pins)}")
    print(f"  out_of_universe_rows={outof}")
    print(f"  subset_ok={outof==0}")
    print(f"  distinct_keys(primary id)={len(keys)} duplicate_keys={dups} duplicate_extra_rows={duprows}")
    print(f"  years={len(yrs)}")
    for y in sorted(yrs): print(f"    {y}: {yrs[y]}")
    if practcols:
        print("  practitioner_fill_rates:")
        for c in practcols:
            n=fill[c]; print(f"    {c}: {n}/{rows} = {100.0*n/rows:.2f}%")
    print()
    return rows,len(pins),outof,yrs,dups,duprows,fill

if __name__=='__main__':
    pass
