"""The 11 Surtrail thumbnails at 3840x2160, from the Dec 25 originals (o1..o11.png)."""
import cv2,numpy as np,io,sys
from scipy.optimize import minimize
from scipy import ndimage as nd
from PIL import Image
from playwright.sync_api import sync_playwright
from trace import trace
W_='#ffffff'; N='#0A2239'; Y='#FFD778'; G='#5CE0A4'; E='#009A5C'
# new number: old picture, [(old words, new words, baseline, colour, new size or None)], areas to clear, pill colours
S={1:(1,[('Welcome to','Welcome to',375,W_,None),('Auctrail','Surtrail',547,G,None)],[(78,235,985,388),(78,405,700,562)],(W_,N)),
2:(2,[('Set up in','Set up in',375,N,None),('5 minutes','5 minutes',547,E,None)],[(78,235,850,565)],(N,W_)),
3:(3,[('Add your','Add your',375,N,None),('team','team',565,N,None)],[(78,225,850,582)],(N,W_)),
4:(4,[('Add an','Add an',375,W_,None),('item','asset',574,Y,None)],[(78,222,705,592)],(W_,N)),
5:(5,[('Review it.','Review it.',375,N,None),('Send it.','Send it.',559,E,None)],[(78,225,860,576)],(N,W_)),
6:(6,[('Approve','Approve',375,W_,None),('and sign','and sign',562,G,None)],[(78,225,800,612)],(W_,N)),
7:(7,[(None,'Receive',375,N,174),(None,'assets',553,N,174)],[(78,213,706,602)],(N,W_)),
8:(8,[(None,'Dispose of',375,W_,174),(None,'an asset',553,Y,174)],[(78,225,860,576)],(W_,N)),
9:(11,[('Record','Record',375,N,None),(None,'a release',562,N,184)],[(78,225,790,610)],(N,W_)),
10:(9,[('Import and','Import and',375,N,None),('reports','reports',543,'#6A4FC0',None)],[(78,240,884,588)],(N,W_)),
11:(10,[('Tag it.','Tag it.',375,N,None),('Scan it.','Scan it.',580,W_,None)],[(78,212,752,598)],(N,W_))}
FONT='@font-face{font-family:IT;src:url(file:///home/claude/t/node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2);font-weight:100 900}'
def tx(t,x,y,s,c): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" letter-spacing="-.04em" font-weight="800">{t}</text>'
def page(g,svg,extra=''):
    open('t.html','w').write(f'<!doctype html><style>{FONT}body{{margin:0;background:#000}}svg{{position:absolute;left:0;top:0;font-family:IT}}img{{position:absolute}}</style>{extra}<svg width=1920 height=1080>{svg}</svg>'); g.goto('file:///home/claude/media/th4/t.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(60)
def shot(g): return np.array(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
hexc=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)])
def fit(g,o,t,y,c,lim):
    """Finds the size and place of words in the old picture."""
    bg=o[300,60].astype(int); d=hexc(c)-bg; a=((o.astype(int)-bg)@d)/(d@d); m=(a>.5); m[:y-175]=0; m[y+50:]=0; m[:,:80]=0; m[:,lim:]=0
    if t in('Welcome to','Import and'): m[:,985:]=0
    m[:y-160]=0
    lb,k=nd.label(m); keep=np.zeros_like(m)
    for i,s in enumerate(nd.find_objects(lb),1):
        if (lb[s]==i).sum()>60 and s[0].start>195 and s[0].stop>y-140: keep|=(lb==i)
    xs=np.where(keep.any(0))[0]; w=xs.max()-xs.min(); page(g,tx(t,88,y,170,'#fff')); r=shot(g)[...,0]>127; q=np.where(r.any(0))[0]; s0=170*w/(q.max()-q.min()); best=None
    for s in(s0-1,s0-.5,s0,s0+.5,s0+1):
        for yy in(y-2,y-1,y,y+1,y+2):
            page(g,tx(t,88,yy,s,'#fff')); r=shot(g)[...,0]>127; q=np.where(r.any(0))[0]; dx=int(round((xs.max()+xs.min()-q.max()-q.min())/2)); e=(np.roll(r,dx,1)^keep).sum()
            if best is None or e<best[0]: best=(e,round(s,2),yy,88+dx)
    return best,keep.sum()
def clear(a,k,r):
    x0,y0,x1,y1=r
    if k!=8: a[y0:y1,x0:x1]=a[300,60]; return
    yy,xx=np.mgrid[y0:y1,x0:x1]; acc=0; A,B=[np.array(c,float) for c in(a[300,60],a[60,60])]
    for dy in np.arange(.0625,1,.125):
        for dx in np.arange(.0625,1,.125): acc=acc+(np.floor(np.degrees(np.arctan2(570-(yy+dy),1440-(xx+dx)))/15).astype(int)%2==0)
    m=(acc/64)[...,None]; a[y0:y1,x0:x1]=np.round(A*m+B*(1-m))
def truck():
    """The large truck of picture 4, cut out, facing right."""
    o=cv2.imread('o4.png'); c=o[665:985,1050:1810]; big,_,_=trace(c,8,.45); big=cv2.resize(trace(c,8,.45)[0],None,fx=1,fy=1)
    bgc=[o[y,x] for y,x in((640,1210),(640,1100),(500,1210),(570,1100),(1000,1440),(1000,1030),(980,1440),(900,1040),(899,1040),(840,1040),(705,1100),(773,1100),(636,1100))]
    m=np.ones(big.shape[:2],bool)
    for b in bgc: m&=(np.abs(big.astype(int)-b.astype(int)).sum(2)>14)
    m=nd.binary_opening(m,iterations=2); lb,k=nd.label(m); sz=nd.sum(m,lb,range(1,k+1)); m=lb==1+int(np.argmax(sz)); m=nd.binary_fill_holes(m)
    out=np.dstack([big,(m*255).astype('uint8')]); return out[:,::-1].copy()
WHITE=0
def place(T,o,pic4,box,rot):
    """Lines the big truck up with a small one and draws it in 4K."""
    x0,y0,x1,y1=box; tg=o[y0:y1,x0:x1].astype(np.float32); h,w=T.shape[:2]; ys,xs=np.where(T[...,3]>0); cx,cy=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2; tw=xs.max()-xs.min()
    pre=cv2.cvtColor(T,cv2.COLOR_BGRA2BGR) if 0 else T[...,:3]
    def M(p,k=1):
        s,a,dx,dy=p; c,n=np.cos(a)*s*k,np.sin(a)*s*k; return np.array([[c,-n,dx*k-c*cx+n*cy],[n,c,dy*k-n*cx-c*cy]],np.float32)
    f=max(1,int(tw/ (x1-x0))); sm=cv2.resize(T.astype(np.float32),(w//f,h//f),interpolation=cv2.INTER_AREA)
    def cost(p):
        m=M(p).copy(); m2=m.copy(); m2[:,:2]*=f; r=cv2.warpAffine(sm,m2,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); al=r[...,3]/255; e=np.abs(r[...,:3]-tg).sum(2)*al; miss=(1-al)*np.clip(tg.min(2)-200,0,60)*4*(1 if WHITE else 0); return (e.sum()+miss.sum())/1000+max(0,(.93*(x1-x0)*.9-p[0]*tw))*50+max(0,AREA*p[0]**2*f*f*.985-al.sum())*.5
    AREA=(sm[...,3]/255).sum(); best=None
    for s in(.86,.9,.94,.98):
        for a in(rot-.03,rot,rot+.03):
            for dy in(-8,0,8):
                r=minimize(cost,[s*(x1-x0)/tw,a,(x1-x0)/2,(y1-y0)/2+dy],method='Nelder-Mead',options=dict(maxiter=260,initial_simplex=None))
                if best is None or r.fun<best.fun: best=r
    p=best.x; SS=4; R=cv2.warpAffine(np.dstack([T[...,:3].astype(np.float32)*(T[...,3:]/255.),T[...,3].astype(np.float32)]),M(p,2*SS),((x1-x0)*2*SS,(y1-y0)*2*SS),flags=cv2.INTER_LINEAR); R=cv2.resize(R,((x1-x0)*2,(y1-y0)*2),interpolation=cv2.INTER_AREA)
    d=pic4[y0*2:y1*2,x0*2:x1*2]; al=R[...,3:]/255; d[:]=np.clip(d*(1-al)+R[...,:3],0,255).astype('uint8'); return best.fun,[round(float(v),3) for v in p]
PEND=[]
WORDS={2:[('Setup',(1296,474,1416,532),'#ffffff',.07),('Approval rule',(1362,570,1600,632),N,.07),('Locations',(1356,660,1538,720),N,.07),('Auction sites',(1350,750,1584,812),N,.07)],
3:[('Public Works',(962,270,1198,314),'#ffffff',0),('Surplus Manager',(1236,152,1538,204),'#ffffff',0),('Fire',(1672,270,1748,314),'#ffffff',0)],
6:[('Approval memo',(1258,186,1608,262),N,.05)],7:[('SURPLUS',(1240,280,1460,332),'#ffffff',0)],10:[('PW-01311',(1412,720,1576,770),N,.05)]}
def word(g,o,a,t,box,c,rot):
    """Finds a small word in the drawing, takes it out, and keeps its exact place to set it again in 4K."""
    x0,y0,x1,y1=box; q=o[y0:y1,x0:x1].reshape(-1,3); v,n=np.unique(q,axis=0,return_counts=True); fg=hexc(c); n=np.where(np.abs(v.astype(int)-fg).sum(1)<90,0,n); bg=v[n.argmax()].astype(int); d=fg-bg
    al=np.clip(((o[y0:y1,x0:x1].astype(int)-bg)@d)/(d@d),0,1).astype(np.float32); ys,xs=np.where(al>.5); best=None
    for w in(650,700,750,800):
        for ls in(-.03,-.02,-.01):
            page(g,f'<text x="60" y="400" font-size="200" fill="#fff" letter-spacing="{ls}em" font-weight="{w}">{t}</text>'); T=shot(g)[...,0].astype(np.float32)/255; yy,xx=np.where(T>.5); cx,cy=(xx.min()+xx.max())/2,(yy.min()+yy.max())/2; T3=cv2.GaussianBlur(T,(0,0),1.8)
            M=lambda p,k=1:np.array([[np.cos(p[1])*p[0]*k,-np.sin(p[1])*p[0]*k,p[2]*k-(np.cos(p[1])*cx-np.sin(p[1])*cy)*p[0]*k],[np.sin(p[1])*p[0]*k,np.cos(p[1])*p[0]*k,p[3]*k-(np.sin(p[1])*cx+np.cos(p[1])*cy)*p[0]*k]],np.float32)
            f=lambda p:float(np.abs(cv2.warpAffine(T3,M(p),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)-al).sum())
            sc=(xs.max()-xs.min())/(xx.max()-xx.min()); R=minimize(f,[sc,rot,(xs.min()+xs.max())/2,(ys.min()+ys.max())/2],method='Nelder-Mead',options=dict(initial_simplex=[[sc,rot,(xs.min()+xs.max())/2,(ys.min()+ys.max())/2]]+[[sc*(1.04 if i==0 else 1),rot+(.02 if i==1 else 0),(xs.min()+xs.max())/2+(2 if i==2 else 0),(ys.min()+ys.max())/2+(2 if i==3 else 0)] for i in range(4)],maxiter=300))
            if best is None or R.fun<best[0]: best=(R.fun,w,ls,R.x,cx,cy)
    print('  ',t,'off',round(best[0]),'of',round(float(al.sum())),'weight',best[1],best[2])
    m=cv2.dilate((al>.02).astype('uint8'),np.ones((3,3),'uint8'))>0; a[y0:y1,x0:x1][m]=bg; PEND.append((t,box,c,best))
def ink(t4,t,box,c,b):
    _,w,ls,p,cx,cy=b; deg=np.degrees(p[1]); INK.append(f'<g transform="translate({box[0]+p[2]} {box[1]+p[3]}) rotate({deg}) scale({p[0]}) translate({60-cx-60} {400-cy-400})"><text x="60" y="400" font-size="200" fill="{c}" letter-spacing="{ls}em" font-weight="{w}">{t}</text></g>')
INK=[]
TR={1:((1098,915,1394,1042),0,1),4:((1636,205,1828,305),.14,1),6:((1168,325,1322,398),.05,0)}
if __name__=='__main__':
    T=truck(); cv2.imwrite('truck.png',T); do=[int(x) for x in sys.argv[1:]] or list(S)
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1080}); g2=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=2)
        for n in do:
            k,L,R,(pf,pt)=S[n]; o=np.array(Image.open(f'o{k}.png').convert('RGB')); svg=''
            for old,new,y,c,s in L:
                x=88
                if old: (e,s,y,x),tot=fit(g,o,old,y,c,max(q[2] for q in R)); print(n,old,'size',s,'base',y,'x',x,'off',e,'of',tot)
                svg+=tx(new,x,y,s,c)
            a=o.copy()
            for r in R: clear(a,k,r)
            a[100:192,88:345]=a[60,60] if k==8 else a[300,60]
            for w_ in WORDS.get(k,[]): word(g,o,a,*w_)
            t,_,_=trace(a[...,::-1].copy())
            if n in TR: bx,rot,WHITE=TR[n]; print(n,'truck',place(T,o[...,::-1],t,bx,rot))
            for q in PEND: ink(t,*q)
            PEND.clear()
            cv2.imwrite(f'b{n}.png',t); w=217.5 if n<10 else 240
            svg+=f'<rect x="96" y="108" width="{w}" height="75" rx="37.5" fill="{pf}"/><text x="{96+w/2}" y="158.5" text-anchor="middle" font-size="40" font-weight="750" letter-spacing="-.02em" fill="{pt}">Video {n}</text><rect x="66" y="909" width="393" height="111" rx="24" fill="#fff"/><image href="logo.svg" x="93" y="932" width="342" height="62.5"/>'
            svg+=''.join(INK); INK.clear()
            page(g2,svg,f'<img src="b{n}.png" style="left:0;top:0;width:1920px;height:1080px">'); g2.wait_for_timeout(250); f=f'../send/Surtrail {n:02d} thumbnail.png'; g2.screenshot(path=f)
