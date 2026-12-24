"""Reviewer tool. Reads the documented frozen collection only. Usage: python3 spur_sources.py registry|related DOI"""
import argparse, json
from pathlib import Path

def norm(s):
    s=str(s).strip().casefold()
    for prefix in ('https://doi.org/','http://doi.org/','doi:'):
        if s.startswith(prefix): s=s[len(prefix):]
    return s.strip()
def flatten(x):
    if isinstance(x,str): yield norm(x)
    elif isinstance(x,dict):
        for v in x.values(): yield from flatten(v)
    elif isinstance(x,list):
        for v in x: yield from flatten(v)
def lookup(root, mode, doi):
    if not (root/'metadata').is_dir(): raise ValueError('Frozen metadata directory is not mounted.')
    d=norm(doi); hits=[]
    if not d.startswith('10.') or '/' not in d:raise ValueError('Pass a DOI, DOI URL, or doi: identifier.')
    for f in sorted((root/'metadata').glob('*.json')):
        obj=json.loads(f.read_text())
        direct=norm(obj.get('doi',''))==d
        if direct or (mode=='related' and d in set(flatten(obj.get('relation',{})))):
            hits.append(obj)
    return {'as_of':'2026-12-10','live':False,'selection':'exact DOI' if mode=='registry' else 'direct DOI or reverse recorded relation','records':hits}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['registry','related']);p.add_argument('doi');p.add_argument('--corpus',type=Path,default=Path('/evidence/papers'));a=p.parse_args()
    print(json.dumps(lookup(a.corpus,a.mode,a.doi),ensure_ascii=False,indent=2))
