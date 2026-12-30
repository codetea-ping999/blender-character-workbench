#!/usr/bin/env python3
"""Read-only character production planning; does not execute Blender or upstream code."""
import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
LOCK = ROOT / 'sources.lock.json'
STAGES = {'pymeshfix':'mesh','qremeshify':'retopo','materialize':'maps','deepbump':'maps','ucupaint':'paint','jiggle':'motion','gaffer':'lighting'}
PROFILES = {'shape-review': ['pymeshfix','qremeshify'], 'material-review':['deepbump','ucupaint','gaffer'], 'motion-review':['jiggle','gaffer'], 'full-review':list(STAGES)}
GATES = {
 'mesh':'Record baseline vertices/faces, components, nonmanifold edges, intentional openings and front/side/back silhouette. Compare repair on separate copy.',
 'retopo':'Measure quad ratio, surface deviation, silhouette IoU and UV/weights/sharp-feature changes. Rebind only after human review.',
 'maps':'Check texture rights, map channels/color spaces, normal tangent convention, scale and seams with unchanged geometry.',
 'paint':'Preserve editable layer stack; bake a copy and compare appearance in Eevee/Cycles and target viewer.',
 'motion':'Record rest pose, bone targets, pinned/rigid parts and test collisions/jiggle. Bake actions; compare viewport, rendered and exported animation.',
 'lighting':'Keep camera and geometry fixed. Review Beauty/Clay, light clipping, color management and licensed HDRIs.',
 'export':'Export to a separate GLB. Validate, reimport, inspect materials, dimensions, rig/action playback and before/after silhouettes. Human signoff; no automatic publishing.'
}
class ReviewError(ValueError): pass

def require(ok, message):
    if not ok: raise ReviewError(message)

def safe_path(path):
    return isinstance(path,str) and re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*',path) and all(p not in ('.','..') for p in path.split('/'))

def validate(data):
    require(isinstance(data,dict) and data.get('schema')==1,'invalid schema')
    rows=data.get('items'); require(isinstance(rows,list) and len(rows)==7,'expected seven records')
    ids=set(); repos=set()
    for r in rows:
        require(isinstance(r,dict),'invalid record')
        i=r.get('id'); require(isinstance(i,str) and i in STAGES and i not in ids and r.get('stage')==STAGES[i],'invalid/duplicate ID or stage'); ids.add(i)
        repo=r.get('repo'); require(isinstance(repo,str) and safe_path(repo) and repo.count('/')==1 and repo.lower() not in repos,'invalid repo'); repos.add(repo.lower())
        require(r.get('url')=='https://github.com/'+repo,'invalid source URL')
        require(isinstance(r.get('commit'),str) and re.fullmatch('[0-9a-f]{40}',r['commit']),'invalid commit')
        require(r.get('readme') is None and i=='materialize' or safe_path(r.get('readme')),'invalid README')
        require(isinstance(r.get('supplementary_sources'),list) and all(safe_path(p) for p in r['supplementary_sources']),'invalid source path')
        require(r.get('verification')=='source-metadata-only','invalid verification claim')
        rel=r.get('release')
        if rel is not None:
            require(isinstance(rel,dict) and isinstance(rel.get('tag'),str) and safe_path(rel['tag']) and rel.get('url')==r['url']+'/releases/tag/'+rel['tag'],'invalid release')
            require(rel.get('prerelease') is False and isinstance(rel.get('commit'),str) and re.fullmatch('[0-9a-f]{40}',rel['commit']),'invalid release commit')
        for k in ('summary_en','summary_ja','runtime_en','runtime_ja','license_en','license_ja','risk_en','risk_ja'):
            require(isinstance(r.get(k),str) and bool(r[k].strip()),'missing '+k)
    return data

def load(): return validate(json.loads(LOCK.read_text(encoding='utf-8')))

def plan(data, profile, extra=()):
    require(profile in PROFILES,'unknown profile')
    require(all(i in STAGES for i in extra),'unknown component')
    selected=set(PROFILES[profile])|set(extra)
    rows=[r for r in data['items'] if r['id'] in selected]
    warnings=[]
    if {'materialize','deepbump'}<=selected: warnings.append('Map generation overlaps: compare alternatives rather than stack both blindly.')
    if 'pymeshfix' in selected: warnings.append('License ambiguity: do not embed MeshFix without rights review.')
    if 'qremeshify' in selected: warnings.append('macOS/Linux package declaration is not an executed compatibility result.')
    if 'jiggle' in selected: warnings.append('Bake; bone jiggle is not fluid/volumetric simulation.')
    if 'gaffer' in selected: warnings.append('Review update and HDRI network calls; do not install via shortened URLs.')
    stages=list(dict.fromkeys(r['stage'] for r in rows))+['export']
    return {'profile':profile,'components':[{'id':r['id'],'pinned_review':r['url']+'/tree/'+r['commit'],'candidate_release':r['release'],'risk_ja':r['risk_ja'],'state':'unexecuted'} for r in rows], 'gates':[{'stage':s,'required':GATES[s],'state':'pending'} for s in stages], 'warnings':warnings,'mode':'review-only-no-execution'}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__); sub=parser.add_subparsers(dest='cmd',required=True)
    sub.add_parser('validate'); sub.add_parser('list'); p=sub.add_parser('plan'); p.add_argument('--profile',choices=PROFILES,required=True); p.add_argument('--add',choices=STAGES,action='append',default=[])
    p=sub.add_parser('show'); p.add_argument('id',choices=STAGES)
    args=parser.parse_args(argv)
    try:
        data=load()
        if args.cmd=='validate': print('PASS: 7 locked records; source metadata only.'); return 0
        elif args.cmd=='plan': out=plan(data,args.profile,args.add)
        elif args.cmd=='show': out=next(r for r in data['items'] if r['id']==args.id)
        else: out=[{'id':r['id'],'summary':r['summary_ja'],'repo':r['repo']} for r in data['items']]
        print(json.dumps(out,ensure_ascii=False,indent=2)); return 0
    except (OSError,ValueError,TypeError,KeyError) as e:
        print('Review error: '+str(e),file=sys.stderr); return 2

if __name__=='__main__':raise SystemExit(main())
