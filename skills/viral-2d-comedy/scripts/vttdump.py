import glob,re,sys
for f in sorted(glob.glob(sys.argv[1]+'/*.vtt')):
    seen=[];out=[]
    for blk in open(f,encoding='utf-8').read().split('\n\n'):
        m=re.search(r'(\d+):(\d+):([\d.]+) -->',blk)
        if not m: continue
        t=int(m[1])*3600+int(m[2])*60+float(m[3])
        for l in blk.split('\n')[1:]:
            l=re.sub(r'<[^>]+>','',l).strip()
            if l and '-->' not in l and l not in seen:
                seen.append(l); out.append(f'{t:6.2f} {l}')
    print('=====',f.split('/')[-1].split('\\')[-1]); print('\n'.join(out))
