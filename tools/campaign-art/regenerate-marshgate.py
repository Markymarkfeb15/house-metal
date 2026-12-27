#!/usr/bin/env python3
"""Single-site maintenance entry, preserving all other structure metadata."""
import importlib.util,json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
def load(n):
 spec=importlib.util.spec_from_file_location(n,root/'tools/campaign-art'/(n+'.py')); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
core=load('make-site-castles');north=load('site-castle-recipes-north')
row=next(r for r in json.loads((root/'tools/campaign-art/site-castle-designs.json').read_text()) if r['i']==37)
new=north.marshgate(core.Castle,row);new.update(siteIndex=row['i'],terrain=row['terrain'],region=row['region'],gateTurn=row['gateTurn'],priorBounds=row['priorBounds'],designConcept=row['concept'])
p=root/'tools/campaign-art/site-castle-structures.json'; old=json.loads(p.read_text()); p.write_text(json.dumps([new if r['siteIndex']==37 else r for r in old],indent=2)+'\n')
print(new['bytes'],new['stageBounds'])
