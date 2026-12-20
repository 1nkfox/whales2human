"""Post-score diagnostic only. Keep the original picked links, do not rescan."""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import re
from statistics import mean
import wave


def main(data, cases, distances):
    text = distances.read_text()
    real, reverse = text.split("\nReal\n")[1].split("\nReverse\n")
    detail = lambda s: [(int(c),int(r)) for c,r in re.findall(r"^clip (\d+) row (\d+) ",s,re.M)]
    decoys = {c for c,_ in detail(reverse)}
    with (data / "S01/sperm-whale-dialogues.csv").open() as f:
        rows = dict(enumerate(csv.DictReader(f), 2))
    lengths = {}
    with cases.open() as f:
        for rec in csv.DictReader(f):
            if rec["clip"]!=rec["group"] or rec["clip"]=="1301" or rec["rate"]!="120000" or rec["channel"]!="1":
                continue
            with wave.open(str(data / f"S07/{rec['clip']}.wav")) as wav:
                lengths[int(rec["clip"])] = F(wav.getnframes(),wav.getframerate())-1
    if len(lengths)!=148:
        raise ValueError("Representative set changed")
    groups, records = defaultdict(list),defaultdict(list)
    print("clip,row,error_in_samples,other_matches_1ms,nearest_clip,nearest_error_ms,hidden,decoy")
    for clip,row in detail(real):
        r=rows[row]
        duration=sum(F(r[f"ICI{j}"]) for j in range(1,int(r["nClicks"])))
        delta=(lengths[clip]-duration)*120000
        hit=abs(delta)<=120
        hidden=duration>F(1,2) and lengths[clip]>F(1,2)
        alternatives=sorted((abs(l-duration),i) for i,l in lengths.items() if i!=clip)
        print(clip,row,round(float(delta),5),sum(v<=F(1,1000) for v,_ in alternatives),
              alternatives[0][1],round(float(alternatives[0][0])*1000,4),int(hidden),int(clip in decoys),sep=',')
        groups["all"].append(hit)
        groups["one frame"].append(abs(delta)<=1)
        if hidden:
            groups["both ends hidden"].append(hit)
        if clip not in decoys:
            groups["no reverse link"].append(hit)
            if hidden:
                groups["both guards"].append(hit)
        records[r['REC']].append(hit)
    for name,values in groups.items():
        print(name,sum(values),len(values))
    for rec,values in records.items():
        print(rec,sum(values),len(values))
    print("Equal recording-label mean",mean(mean(g) for g in records.values()))
    hits,n=sum(groups["all"]),len(groups["all"])
    print("Remove one hit",hits-1,n-1,"recode one hit",hits-1,n)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("data","cases","distances"):
        p.add_argument(key,type=Path)
    args=p.parse_args()
    main(args.data,args.cases,args.distances)
