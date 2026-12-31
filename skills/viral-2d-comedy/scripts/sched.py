"""Usage: python sched.py <batchN_specs.json> <first publish date YYYY-MM-DD>
Writes tools/schedule_epA_to_epB.ps1 (one per day, 19:00 IST) and adds the rows to tools/PENDING_UPLOADS.md.
Uploads nothing."""
import json,re,sys,os,datetime as dt
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
sp=paths.SPECS+'/'
os.chdir(paths.TOOLS)
spec,start=sys.argv[1],dt.date.fromisoformat(sys.argv[2])
src=open('schedule_ep123_to_ep129.ps1',encoding='utf-8-sig').read()
L=open('PENDING_UPLOADS.md',encoding='utf-8').read().split('\n')
S=json.load(open(spec if os.path.exists(spec) else sp+spec,encoding='utf-8')); name=f'schedule_ep{S[0]["n"]}_to_ep{S[-1]["n"]}.ps1'; rows=[];md=[]
for i,s in enumerate(S):
    d=start+dt.timedelta(days=i)
    rows.append(f'    @{{ Tag = "EP-{s["n"]}"; Dir = "{s["dir"]}"; Base = "{s["base"]}"; Slug = "{s["slug"]}"; PublishAt = "{d}T19:00:00+05:30" }}')
    md.append(f'| EP-{s["n"]} | {d} 19:00 | {s["dir"]} | {name} |')
out=re.sub(r'\$jobs = @\(.*?\n\)',lambda m:'$jobs = @(\n'+'\n'.join(rows)+'\n)',src,count=1,flags=re.S); assert out!=src
open(name,'w',encoding='utf-8-sig').write(out)
L=[l for l in L if not any(l.startswith(f'| EP-{s["n"]} ') for s in S)]
i=max(k for k,l in enumerate(L) if l.startswith('| EP-')); L[i+1:i+1]=md
open('PENDING_UPLOADS.md','w',encoding='utf-8').write('\n'.join(L)); print(md[0]); print(md[-1])
