import json,sys
M={'angry','laugh','happy','shock','sad','neutral','surprised','awkward'}
G={'laugh','point','plead','hands-on-hips','nod','explain','cower','slap-swing','wave','facepalm','shrug','gossip-point','clap','think'}
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
from add_sfx import FILES as _F
SFX_KINDS=set(_F)
ep=paths.EPISODES+'/'
bad=0
for s in json.load(open(sys.argv[1] if os.path.exists(sys.argv[1]) else os.path.join(paths.SPECS,sys.argv[1]),encoding='utf-8')):
    d=json.load(open(ep+s['dir']+'/audio/audio_env.json'))['duration']; e=[]; c=s['captions']
    for a,b in zip(c,c[1:]):
        if b[0]<a[1]: e.append(f'cap overlap {a[0]}')
    for x in c:
        if x[2]!='outro' and x[2] not in s['cast']: e.append('spk '+x[2])
        if x[1]>d: e.append(f'cap past end {x[0]}')
    if c[-1][2]!='outro': e.append('outro')
    A=s['acts']
    if A[0]['t'][0]!=0: e.append('start')
    for a,b in zip(A,A[1:]):
        if a['t'][1]!=b['t'][0]: e.append('gap')
    if abs(A[-1]['t'][1]-d)>0.01: e.append(f'end {A[-1]["t"][1]} vs {d}')
    sk={k[0] for k in s['stickers']}
    # the outro caption must start exactly where the last act starts: add_sfx fires the punchline sting at the act start
    if c[-1][2]=='outro' and abs(c[-1][0]-A[-1]['t'][0])>0.01: e.append(f"outro cap {c[-1][0]} != last act {A[-1]['t'][0]}")
    for a in A:
        if len(a['who'])>3: e.append('>3')
        if a.get('bg') and not os.path.isfile(os.path.join(paths.PACK,a['bg'])): e.append('bg missing '+a['bg'])
        for w in a['who']:
            if w[0] not in s['cast']: e.append('who '+w[0])
            if w[1] not in M or w[2] not in M: e.append('mood '+str(w))
            if w[3] not in G or w[4] not in G: e.append('gest '+str(w))
        for k in a.get('stk',[]):
            if k[0] not in sk: e.append('stk '+k[0])
            # a sticker shown outside its act would pop over the wrong scene
            elif not (a['t'][0]-0.01<=k[1]<k[2]<=(a['t'][1] or d)+0.01): e.append(f"stk time {k[0]} {k[1]}-{k[2]}")
    if not os.path.isfile(os.path.join(paths.PACK,s['scene'])): e.append('scene missing')
    for t in s['thumb']['actors']:
        if t[0] not in s['cast'] or t[1] not in M or t[2] not in G: e.append('thumb '+str(t))
    if len(s['title'])>100: e.append('title len')
    for x in s.get('sfx',[]):
        if x[0] not in SFX_KINDS: e.append('sfx kind '+str(x[0]))
        if not 0<=x[1]<d: e.append(f'sfx time {x[1]}')
    if f"EP-{s['n']}" not in s['title'] or not s['dir'].startswith(f"ep{s['n']}_"): e.append('number')
    bad+=bool(e); print(s['n'], d, e or 'OK')
sys.exit(1 if bad else 0)
