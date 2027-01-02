import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
for d in sys.argv[1:]:
    ep = d if os.path.isdir(d) else os.path.join(paths.EPISODES, d)
    c=json.load(open(os.path.join(ep,'storyboard','raw_vtt_cues.json'),encoding='utf-8'))
    if isinstance(c,dict): c=c.get('cues',c)
    prev='';print('=====',d)
    for x in c:
        t=(x.get('text') or '').strip(); s=x.get('start',x.get('s'))
        w=t.split(); pw=prev.split(); k=0
        for n in range(min(len(w),len(pw)),0,-1):
            if pw[-n:]==w[:n]: k=n;break
        new=' '.join(w[k:])
        if new: print(f"{s:6.2f} {new}")
        prev=t
