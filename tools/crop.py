import sys, numpy as np
from PIL import Image, ImageOps
ROOT='/home/giulio/Desktop/bassi-napoli-su-doppio-rigo'
def systems(n, out, scale=3):
    im=Image.open(f'{ROOT}/IMMAGINI_BASSI/basso_{n:02d}.png').convert('L')
    a=np.array(im)<120
    ink=a[:,100:800].sum(1)
    on=ink>6
    # chiudi buchi piccoli (<14px), poi segmenta
    ys=np.where(on)[0]; segs=[]
    for y in ys:
        if segs and y-segs[-1][1]<=16: segs[-1][1]=y
        else: segs.append([y,y])
    segs=[s for s in segs if s[1]-s[0]>25]
    res=[]
    for i,(s0,s1) in enumerate(segs):
        y0=max(0,s0-12); y1=min(a.shape[0],s1+12)
        c=ImageOps.autocontrast(im.crop((0,y0,im.width,y1)),cutoff=1).resize((im.width*scale,(y1-y0)*scale),Image.LANCZOS)
        p=f'{out}/{n}_{i+1}.png'; c.save(p); res.append(p)
    return res
if __name__=='__main__':
    for n in sys.argv[2:]: print(n, len(systems(int(n), sys.argv[1])))
