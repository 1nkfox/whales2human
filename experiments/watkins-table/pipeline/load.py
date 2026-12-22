"""Catalogue rows whose species list holds a sperm whale."""
import json,lzma,re,pathlib
SRC=pathlib.Path(__file__).resolve().parent.parent/'src'
SP=re.compile(r'^Physeter',re.I)
def rows():
    s=lzma.open(SRC/'cat.json.xz','rt').read(); d=json.JSONDecoder(); i=0
    while i<len(s):
        if s[i].isspace(): i+=1; continue
        r,i=d.raw_decode(s,i); yield r
def sperm(r): return any(SP.match(g.get('name') or '') for g in r['animal']['genus'])
