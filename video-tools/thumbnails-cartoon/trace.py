"""Turns a flat 1920x1080 drawing into a sharp 3840x2160 one: finds each flat colour's true edges and redraws them."""
import cv2,numpy as np,sys
from collections import Counter
def trace(img,S=6,sig=.6):
    H,W=img.shape[:2]; code=(img[...,0].astype(np.int64)<<16)|(img[...,1].astype(np.int64)<<8)|img[...,2]
    solid=np.ones((H,W),bool)                         # a pixel equal to a neighbour block is a real colour
    same=np.zeros((H,W),bool)
    for dy in(0,1):
        for dx in(0,1):
            q=np.ones((H,W),bool)
            for a in(0,1):
                for b in(0,1): q&=np.roll(code,(-(a-dy),-(b-dx)),(0,1))==code
            same|=q
    cnt=Counter(code[same].tolist()); pal=[c for c,n in cnt.items() if n>=24]
    idx={c:i for i,c in enumerate(pal)}; P=np.array([[c>>16,(c>>8)&255,c&255] for c in pal],float)
    lab=np.full((H,W),-1,np.int32); srt=np.argsort(pal); sp=np.array(pal)[srt]; k=np.clip(np.searchsorted(sp,code),0,len(sp)-1); hit=(sp[k]==code)&same; lab[hit]=srt[k][hit]
    cov={}
    ys,xs=np.where(lab<0)
    extra=[]
    for y,x in zip(ys,xs):
        c=img[y,x].astype(float); best=None
        for r in(1,2,3):
            w=lab[max(0,y-r):y+r+1,max(0,x-r):x+r+1]; L=[v for v in np.unique(w) if v>=0]
            for i,a in enumerate(L):
                for b in L[i:]:
                    d=P[b]-P[a]; n=(d*d).sum(); t=0 if n==0 else min(1,max(0,((c-P[a])*d).sum()/n)); e=((P[a]+t*d-c)**2).sum()
                    if best is None or e<best[0]-1: best=(e,a,b,t)
            if best and best[0]<60: break
        if best is None: continue
        extra.append((y,x,best[1],best[2],best[3]))
    E=np.array(extra) if extra else np.zeros((0,5))
    bv=np.zeros((H*S,W*S),np.float32); bl=np.zeros((H*S,W*S),np.uint8 if len(pal)<256 else np.uint16)
    for i in range(len(pal)):
        m=(lab==i).astype(np.float32)
        q=E[E[:,2]==i]; np.add.at(m,(q[:,0].astype(int),q[:,1].astype(int)),1-q[:,4]); q=E[(E[:,3]==i)&(E[:,2]!=i)]; np.add.at(m,(q[:,0].astype(int),q[:,1].astype(int)),q[:,4])
        q=E[(E[:,2]==i)&(E[:,3]==i)]; m[q[:,0].astype(int),q[:,1].astype(int)]=1
        yy,xx=np.where(m>0)
        if not len(yy): continue
        y0,y1,x0,x1=max(0,yy.min()-4),min(H,yy.max()+5),max(0,xx.min()-4),min(W,xx.max()+5)
        c=cv2.GaussianBlur(m[y0:y1,x0:x1],(0,0),sig,borderType=cv2.BORDER_REPLICATE); c=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
        V=bv[y0*S:y1*S,x0*S:x1*S]; B=bl[y0*S:y1*S,x0*S:x1*S]; g=c>V; V[g]=c[g]; B[g]=i
    out=P.astype(np.uint8)[bl]; return cv2.resize(out,(W*2,H*2),interpolation=cv2.INTER_AREA),len(pal),len(ys)
if __name__=='__main__':
    for n in sys.argv[1:]:
        o,p,a=trace(cv2.imread(f'o{n}.png')); cv2.imwrite(f't{n}.png',o); print(n,'colours',p,'edge pixels',a,flush=True)
