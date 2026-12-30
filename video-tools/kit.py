"""Pieces the scripts share: cards, finding things on a page, PDF pictures, the mail window and the iPad pictures."""
from eng import *
Q=DPR/2; q_=lambda v:int(round(v*Q))
import time
ICON=dict(user='<path d="M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-4 3.600-7 8-7s8 3 8 7"/>',mail='<path d="M3 6h18v12H3zM3 7l9 6 9-6"/>',eye='<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx=12 cy=12 r=3 />',pen='<path d="M4 20l4-1L19 8l-3-3L5 16zM13 21h8"/>',box='<path d="M12 3l9 5v8l-9 5-9-5V8zM3 8l9 5 9-5M12 13v8"/>',cash='<path d="M3 6h18v12H3z"/><circle cx=12 cy=12 r=3 /><path d="M6 9v0M18 15v0"/>',cam='<path d="M4 7h4l2-3h4l2 3h4v12H4z"/><circle cx=12 cy=13 r=4 />',truck='<path d="M2 6h12v10H2zM14 9h4l4 4v3h-8z"/><circle cx=7 cy=18 r=2 /><circle cx=17 cy=18 r=2 />',check='<path d="M4 13l5 5L20 6"/>')
def ic(n,s=44,c='#2FBF7F'): return f'<svg width={s} height={s} viewBox="0 0 24 24" fill=none stroke="{c}" stroke-width=1.700 stroke-linecap=round stroke-linejoin=round style="flex:none">{ICON[n]}</svg>'
H=lambda t,s='':f'<div class=r0 style="position:absolute;left:150px;right:150px;top:104px"><div style="font-size:74px;font-weight:750;letter-spacing:-.03em;color:#fff">{t}</div><div style="font-size:34px;color:#A9B6C1;margin-top:12px">{s}</div></div>'
BOX='background:#101b27;border:2px solid #27425a;border-radius:24px;'
def two(v,title,sub,cols,text,n=4):
    """Two boxes side by side; each line appears at its own marker."""
    k=0; out=''
    for t,who,lines in cols:
        k+=1; li=f''; kk=k
        for x in lines: li+=f'<div class=r{kk} style="display:flex;gap:18px;align-items:center;font-size:37px;margin-top:28px;color:#dfe7ee">{ic("check",34)}{x}</div>'
        out+=f'<div class=r{kk} style="{BOX}flex:1;padding:46px 50px;min-height:470px"><div style="display:flex;gap:22px;align-items:center">{ic(who,64)}<div style="font-size:50px;font-weight:720;color:#fff;letter-spacing:-.02em">{t}</div></div><div style="margin-top:34px">{li}</div></div>'
    v.card(H(title,sub)+f'<div style="position:absolute;left:150px;right:150px;top:340px;display:flex;gap:36px">{out}</div>',text)
nav=lambda v,n:v.p.locator('nav[aria-label=Main] a',has_text=n).first
P=lambda n:ROOT+'three/'+n
btn=lambda v,n,**k:v.p.get_by_role('button',name=n,**k).first
lnk=lambda v,n,**k:v.p.get_by_role('link',name=n,**k).first
sec=lambda v,h:v.p.locator('main section,main .card,main fieldset,main form',has=v.p.locator('h2,h3,legend',has_text=h)).last
fld=lambda v,t,k='input,select,textarea':v.p.locator('main label',has_text=t).locator(k).first
item=lambda tag:sql(f"select id from items where tag='{tag}'")
def pdf(v,scroll=True):
    d=sql("select id from documents order by created_at desc limit 1") if sql("select to_regclass('auctrail_v2.documents') is not null")=='t' else ''
    u=v.p.locator('main a',has_text='Save PDF').first.get_attribute('href'); r=v.c.request.get(B+u); open(v.dir+'m.pdf','wb').write(r.body())
    subprocess.run(['pdftoppm','-r',str(int(150*Q*1.35)),'-png','-f','1','-l','1',v.dir+'m.pdf',v.dir+'m'],check=True); f=[x for x in sorted(os.listdir(v.dir)) if x.startswith('m-')][0]
    im=cv2.imread(v.dir+f); PW=q_(1700) if im.shape[0]>im.shape[1] else q_(2080); s=np.full((VH*DPR,VW*DPR,3),(29,20,13),'uint8'); h=int(im.shape[0]*PW/im.shape[1]); im=cv2.resize(im,(PW,h),interpolation=cv2.INTER_AREA if h<im.shape[0] else cv2.INTER_CUBIC); x=(VW*DPR-PW)//2; top=q_(90) if h>q_(1548) else (VH*DPR-h)//2; fr=[]
    for i in range(26):
        t=i/25; e=t*t*(3-2*t); y0=int(top-(max(0,h-q_(1560)) if scroll else 0)*e); c=s.copy(); a=max(0,y0); z=min(VH*DPR,y0+h); c[a:z,x:x+PW]=im[a-y0:z-y0]; v.n+=1; g=f'{v.dir}{v.n:04d}.jpg'; cv2.imwrite(g,c,[1,94]); fr.append(g)
    v.op('ring',None); v.op('img',fr[0],.25); v.op('wait',2.6); v.op('frames',fr,2.6/FPS)

def mails(sub,wait=25):
    for _ in range(wait*2):
        L=[json.loads(x) for x in open(ROOT+'mail.jsonl')]; L=[m for m in L if re.search(sub,m['subject']+' '.join(m['to']))]
        if L: return L[-1]
        time.sleep(.5)
    raise SystemExit('no mail '+sub)
def inbox(v,m,who):
    """Shows a real Auctrail email inside a plain mail window."""
    f=v.dir+'mail.html'; open(v.dir+'mbody.html','w').write(m['html'])
    open(f,'w').write(f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:IT;src:url(file:///home/claude/t/node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2);font-weight:100 900}}</style><body style="margin:0;background:#dfe5ea;font-family:IT;height:864px;overflow:hidden"><div style="position:absolute;inset:26px 150px 0;background:#fff;border-radius:14px 14px 0 0;box-shadow:0 10px 50px #0003;overflow:hidden"><div style="padding:20px 32px;border-bottom:1px solid #e3e7eb"><div style="font-size:23px;font-weight:700;color:#0a2239">{m["subject"]}</div><div style="display:flex;gap:14px;align-items:center;margin-top:12px"><span style="width:40px;height:40px;border-radius:50%;background:#0a2239;color:#fff;display:grid;place-items:center;font-weight:800">s</span><div style="font-size:14px;color:#374151"><b>Surtrail</b><br><span style="color:#6b7280">to {who}</span></div></div></div><iframe src="mbody.html" style="border:0;width:100%;height:660px"></iframe></div>''')
    v.p.goto('file://'+f); v.p.wait_for_timeout(500)
SX,SY,SW,SH=203,38,1130,784
def padpic(v,name):
    im=cv2.imread(f'{ROOT}ipad/L-{name}.png'); c=np.zeros((VH*DPR,VW*DPR,3),'uint8'); yy=np.linspace(0,1,VH*DPR)[:,None,None]; c[:]=(np.array([34,24,14])*(1-yy)+np.array([20,13,8])*yy).astype('uint8')
    def rr(img,x0,y0,x1,y1,r,col): cv2.rectangle(img,(x0+r,y0),(x1-r,y1),col,-1); cv2.rectangle(img,(x0,y0+r),(x1,y1-r),col,-1); [cv2.circle(img,p,r,col,-1,cv2.LINE_AA) for p in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r))]
    x0,y0,x1,y1=[int(k*DPR) for k in(SX,SY,SX+SW,SY+SH)]; rr(c,x0-q_(46),y0-q_(46),x1+q_(46),y1+q_(46),q_(84),(112,104,98)); rr(c,x0-q_(41),y0-q_(41),x1+q_(41),y1+q_(41),q_(80),(16,14,12))
    m=np.zeros(c.shape[:2],'uint8'); rr(m,x0,y0,x1-1,y1-1,q_(42),255); s=c.copy(); g_=cv2.resize(im,(x1-x0,y1-y0),interpolation=cv2.INTER_LANCZOS4); s[y0:y1,x0:x1]=cv2.addWeighted(g_,1.45,cv2.GaussianBlur(g_,(0,0),1.6),-.45,0); c=np.where(m[...,None]>127,s,c)
    v.n+=1; f=f'{v.dir}{v.n:04d}.jpg'; cv2.imwrite(f,c,[1,94]); return f
def pad(v,name,fade=.25): v.op('ring',None); v.cam(); v.op('img',padpic(v,name),fade)
PX=lambda x,y:(SX+x*SW/1640,SY+y*SH/1138)
def tap(v,x,y): a,b=PX(x,y); v.cam(); v.op('move',a,b); v.op('click')
def pring(v,x0,y0,x1,y1,z=1.3):
    a,b=PX(x0,y0); c,d=PX(x1,y1); r=[a,b,c,d]; v.op('ring',r); (v.cam(r,0,z),v.group.__setitem__(-1,('cam',[(VW-(v.view[2]-v.view[0]))/2,v.view[1],(VW+v.view[2]-v.view[0])/2,v.view[3]]))) if (c-a)<VW*.5 else v.cam()
