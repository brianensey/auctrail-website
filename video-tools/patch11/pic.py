import sys,json,math,subprocess,numpy as np,cv2
D='/home/claude/v11/'; W,H=3840,2160; FPS=30
X0,X1,Y0,Y1=400,1760,2032,2120
from playwright.sync_api import sync_playwright
src=open('/home/claude/vt/video-tools/eng.py').read(); CSS=src[src.index("CSS='''")+7:src.index("</style>'''")+8]
NEW='Free in the App Store, for iPadOS 18.6 or later'
def band(hint):
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(device_scale_factor=2)
        def shot(html,f,w,h): g.set_viewport_size({'width':w,'height':h}); open(D+'_h.html','w').write('<!doctype html><meta charset=utf-8>'+CSS+html); g.goto('file://'+D+'_h.html'); g.wait_for_timeout(300); g.screenshot(path=f,omit_background=True)
        shot('',D+'bg.png',1920,1080)
        k=2; dots=''.join(f'<i style="width:{44 if i==k else 14}px;height:14px;border-radius:9px"></i>' for i in range(6))
        shot(f'<style>body,html{{background:transparent!important;width:1920px;height:132px}}body:before{{display:none}}</style><div style="position:absolute;left:144px;right:144px;top:0;height:132px;display:flex;align-items:center;gap:30px"><b style="flex:none;width:58px;height:58px;border-radius:50%;background:#009A5C;color:#fff;font-size:30px;display:grid;place-items:center">3</b><div style="display:flex;flex-direction:column;gap:3px"><span style="font-size:36px;font-weight:700;color:#fff;letter-spacing:-.01em">A look at the iPad app</span><span style="font-size:27px;color:#A9B6C1;font-weight:500">{hint}</span></div></div>',D+'b.png',1920,132); b.close()
    bg=cv2.imread(D+'bg.png').astype('float32')[1896:2160]; im=cv2.imread(D+'b.png',-1).astype('float32'); a=im[...,3:]/255
    return im[...,:3]*a+bg*(1-a)
o=band('In testing: a first look'); n=band(NEW)
s=(slice(Y0-1896,Y1-1896),slice(X0,X1)); o,n=o[s],n[s]
# the same colour conversion the video had
M=np.array([[.0722,.7152,.2126],[.5,-.3854,-.1146],[-.0458,-.4542,.5]])*np.array([[219/255],[224/255],[224/255]])
def planes(x):
    y=x@M.T; return [y[...,0]]+[cv2.resize(y[...,c],((X1-X0)//2,(Y1-Y0)//2),interpolation=cv2.INTER_AREA) for c in(1,2)]
DL=[a-b for a,b in zip(planes(n),planes(o))]; OY=planes(o)[0]+16
rd=subprocess.Popen(['ffmpeg','-v','error','-i',D+'old.mp4','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
wr=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-s',f'{W}x{H}','-r','30','-i','-','-i',D+'new.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','224k','-t','133.6','-movflags','+faststart',D+'out.mp4'],stdin=subprocess.PIPE)
N=W*H*3//2; A=int(53.3*FPS); B=int(64.9*FPS); buf=[]; i=0
def reg(f): return f[:W*H].reshape(H,W)[Y0:Y1,X0:X1].astype('float32')
def flush():
    Rs=[reg(f) for f in buf]; first,last=Rs[0],Rs[-1]; al=[]
    for r in Rs:
        best=(1e18,0)
        for other in(first,last):
            d=(OY-other).ravel(); q=float(np.dot((r-other).ravel(),d)/np.dot(d,d)); q=min(1,max(0,q)); e=float(((r-other).ravel()-q*d).__pow__(2).mean())
            if e<best[0]: best=(e,q)
        al.append(0 if best[1]<.01 else 1 if best[1]>.97 else best[1])
    on=[k for k,q in enumerate(al) if q>0]; print('caption frames',(A+on[0])/FPS,(A+on[-1])/FPS,'partial',[round(q,2) for q in al if 0<q<1],'match error',float(np.abs(Rs[len(Rs)//2]-OY).mean()))
    for f,q in zip(buf,al):
        if q:
            y=f[:W*H].reshape(H,W); u=f[W*H:W*H*5//4].reshape(H//2,W//2); v=f[W*H*5//4:].reshape(H//2,W//2)
            for pl,dl,(a,b,c,d) in((y,DL[0],(Y0,Y1,X0,X1)),(u,DL[1],(Y0//2,Y1//2,X0//2,X1//2)),(v,DL[2],(Y0//2,Y1//2,X0//2,X1//2))): pl[a:b,c:d]=np.clip(pl[a:b,c:d]+q*dl+.5,0,255).astype('uint8')
        wr.stdin.write(f.tobytes())
while True:
    b=rd.stdout.read(N)
    if len(b)<N: break
    f=np.frombuffer(b,'uint8').copy()
    if A<=i<B:
        buf.append(f)
        if i==B-1: flush(); buf=[]
    else: wr.stdin.write(f.tobytes())
    i+=1
wr.stdin.close(); wr.wait(); print('frames',i)
# subtitles
S=json.load(open(D+'sents.json')); sys.path.insert(0,D)
from make import beats
E=[]; k=0
for a,z,t in beats:
    m=len(__import__('re').split(r'(?<=[.?!])\s+',t.strip())); g=S[k:k+m]; k+=m; a,z,tx=g[0][0],g[-1][1],' '.join(x[2] for x in g); w=tx.split(); L=max(1,math.ceil(len(w)/13)); ch=[' '.join(w[j*len(w)//L:(j+1)*len(w)//L]) for j in range(L)]; tot=sum(map(len,ch)); c=0
    for x in ch: E.append((a+(z-a)*c/tot,a+(z-a)*(c+len(x))/tot,x)); c+=len(x)
ts=lambda x:f'{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}'
open(D+'new.srt','w').write('\n'.join(f'{q}\n{ts(a)} --> {ts(b)}\n{x}\n' for q,(a,b,x) in enumerate(E,1)))
