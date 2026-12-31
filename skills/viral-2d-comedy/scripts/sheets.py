"""Usage: python sheets.py "<episodes glob, e.g. .../episodes/ep16[0-4]_*>" <tag>  -> _sheets/thumbs<tag>.jpg + qa<tag>.jpg"""
import glob,sys
from PIL import Image
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
os.makedirs(paths.SHEETS,exist_ok=True); sp=paths.SHEETS+'/'
pre=sys.argv[1]; tag=sys.argv[2]
def sheet(pat,out,w,cols):
    ims=[Image.open(f) for f in sorted(glob.glob(pat))]; ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
    h=max(i.height for i in ims); rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(w*cols,h*rows),'white')
    for k,i in enumerate(ims): S.paste(i,((k%cols)*w,(k//cols)*h))
    S.save(sp+out,quality=85); print(out,len(ims))
sheet(pre+'/youtube_pack/thumbnail_*.jpg','thumbs'+tag+'.jpg',480,3)
sheet(pre+'/verify/qa_*.jpg','qa'+tag+'.jpg',600,4)
