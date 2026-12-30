"""Records the private Auctrail copy step by step and turns it into a narrated video. Times come from the voice."""
import os,re,json,math,subprocess,shutil,numpy as np,cv2,soundfile as sf
from lib import *; from tts import say as speak
FPS=30; W,H=1920,1080; AX,AY,AW,AH=144,30,1632,918; VW,VH=1536,864; DPR=3; G=(127,191,47) # BGR green
ROOT='/home/claude/media/'
CSS='''<style>@font-face{font-family:IT;src:url(file:///home/claude/t/node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2);font-weight:100 900}
*{box-sizing:border-box;margin:0}html{--p:1}body{width:1920px;height:1080px;overflow:hidden;font-family:IT;color:#E8EEF3;background:#070C12;-webkit-font-smoothing:antialiased}
body:before{content:"";position:absolute;inset:0;background:radial-gradient(1100px 800px at 88% -8%,#14365a 0,transparent 70%),radial-gradient(1000px 760px at 4% 108%,#00442c 0,transparent 70%),linear-gradient(#ffffff08 1px,transparent 1px) 0 0/56px 56px,linear-gradient(90deg,#ffffff08 1px,transparent 1px) 0 0/56px 56px}
.logo{height:.98em;width:auto;display:block}
</style>'''
LOGO='<img class="logo" src="file:///home/claude/auctrail-website/video-tools/logo-dark.svg">'
class V:
    def __init__(s,num,title,steps,b,role='admin'):
        s.num,s.title,s.steps=num,title,steps; s.b=b; s.dir=f'{ROOT}cap/v{num:02d}/'; shutil.rmtree(s.dir,ignore_errors=True); os.makedirs(s.dir)
        s.view=None; s.n=0; s.beats=[]; s.cur=[VW*.55,VH*.55]; s.step=0; s.ops=None; s.kind='app'; s.scale=1; s.zoom=1.3
        s.cp=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2).new_page(); s.role(role) if role else None
    def role(s,r,**k):
        s.c=ctx(s.b,r,VW,VH,DPR,**k); s.p=s.c.new_page(); s.p.set_default_timeout(9000)
        s.c.route('**/api/vin*',lambda r:r.fulfill(json={'found':{'year':'2014','make':'Ford','model':'F-250','warning':None}}))
        return s.p
    def snap(s,p=None,q=93):
        s.n+=1; f=f'{s.dir}{s.n:04d}.jpg'; (p or s.p).screenshot(path=f,type='jpeg',quality=q,animations='disabled'); return f
    def op(s,*a): s.group.append(a)
    def show(s,fade=.18): s.op('img',s.snap(),fade)
    def rect(s,sel,pad=6):
        l=s.loc(sel); b=l.bounding_box(); return [b['x']-pad,b['y']-pad,b['x']+b['width']+pad,b['y']+b['height']+pad]
    def loc(s,sel): return s.p.locator(sel).first if isinstance(sel,str) else sel
    # ---- things a script can do ----
    def open(s,u,wait=350): s.op('ring',None); s.cam(); s.p.goto(B+u if u[0]=='/' else u); s.p.wait_for_load_state('networkidle'); s.p.wait_for_timeout(wait); s.show()
    def settle(s,ms=350):
        s.p.wait_for_load_state('networkidle'); s.p.wait_for_timeout(ms)
    def into(s,l):
        """Scroll smoothly until the thing is comfortably in view."""
        go=l.evaluate("""e=>{let p=e.parentElement;while(p&&p!==document.body&&p!==document.documentElement){const o=getComputedStyle(p).overflowY;if((o=='auto'||o=='scroll')&&p.scrollHeight>p.clientHeight+4&&p.tagName!='DIALOG'){const a=e.getBoundingClientRect(),b=p.getBoundingClientRect();if(a.top<b.top+40||a.bottom>b.bottom-8){window._sc=p;const f=p.scrollTop,t=Math.max(0,Math.min(p.scrollHeight-p.clientHeight,f+(a.top+a.bottom)/2-(b.top+b.bottom)/2));return [f,t]}return null}p=p.parentElement}return null}""")
        if go and abs(go[1]-go[0])>3:
            fr=[]; s.op('ring',None)
            for i in range(1,13): t=i/12; k=t*t*(3-2*t); s.p.evaluate(f'_sc.scrollTop={go[0]+(go[1]-go[0])*k}'); fr.append(s.snap(q=88))
            s.op('frames',fr,1.5/FPS)
        b=l.bounding_box(); y0=s.p.evaluate('scrollY'); mx=s.p.evaluate('document.documentElement.scrollHeight-innerHeight')
        if 60<b['y'] and (b['y']+b['height']<VH-90 or (b['height']>VH-190 and b['y']<300)): return
        s.scroll(min(mx,max(0,y0+b['y']-110 if b['height']>VH-190 else y0+b['y']+b['height']/2-VH*.45)))
    def scroll(s,y1):
        y0=s.p.evaluate('scrollY'); 
        if abs(y1-y0)<4: return
        fr=[]; n=16; s.op('ring',None)
        for i in range(1,n+1):
            t=i/n; e=t*t*(3-2*t); s.p.evaluate(f'scrollTo(0,{y0+(y1-y0)*e})'); fr.append(s.snap(q=88))
        fr[-1]=s.snap(); s.op('frames',fr,1.5/FPS)
    def ring(s,sel,pad=6):
        l=s.loc(sel); s.into(l); r=s.rect(l,pad); s.op('ring',r)
        if r[2]-r[0]<VW*.72 and r[3]-r[1]<VH*.7: s.cam(r,0,s.zoom,True)
        else: s.cam()
    def unring(s): s.op('ring',None)
    def whole(s,r,x,w):
        """Slides a zoom sideways so it shows the page's whole column (or pop-up) and doesn't cut words off."""
        u=s.p.evaluate('''()=>{const d=document.querySelector('dialog[open],[role=dialog]');const m=[...document.querySelectorAll('main > *')],L=document.querySelector('nav[aria-label=Main]')||!d?m:[d];let a=1e9,b=-1e9;for(const e of L){const q=e.getBoundingClientRect();if(q.width>40&&q.height>4){a=Math.min(a,q.left);b=Math.max(b,q.right)}}return b>a?[a,b]:null}''')
        if not u or not(u[0]-30<=(r[0]+r[2])/2<=u[1]+30): return x
        k=u[1]-u[0]
        return min(max(u[0]-(w-k)/2,0),VW-w) if k<=w else min(max(x,0),VW-w)
    def cam(s,sel=None,pad=40,z=1.6,fit=None):
        fit=fit if fit is not None else not isinstance(sel,(list,tuple))
        r=None if sel is None else (list(sel) if isinstance(sel,(list,tuple)) else s.rect(sel,pad))
        if r is None and s.view is None: return
        if r:
            want=r; w=min(VW,max(r[2]-r[0]+60,VW/z,(r[3]-r[1]+60)*VW/VH)); h=w*VH/VW; x=min(max((r[0]+r[2])/2-w/2,0),VW-w); y=min(max((r[1]+r[3])/2-h/2,0),VH-h); x=s.whole(want,x,w) if fit else x; r=[x,y,x+w,y+h]
        s.view=r; s.op('cam',r)
    def move(s,l,fx=.5):
        s.into(l); b=l.bounding_box(); x,y=b['x']+min(b['width']*fx,b['width']-6),b['y']+b['height']/2
        if s.view and not(s.view[0]+24<x<s.view[2]-24 and s.view[1]+24<y<s.view[3]-24): s.cam()
        s.op('move',x,y); return x,y
    def click(s,sel,then=None,wait=350,fx=.5,force=False):
        l=s.loc(sel); s.move(l,fx); s.op('click'); 
        if then=='nav': 
            u=s.p.url; l.click(force=force); s.p.wait_for_function('u=>location.href!==u',arg=u); s.settle(wait); s.cam()
        else: l.click(force=force); s.settle(wait)
        s.show()
    def type(s,sel,text,fx=.2,per=2):
        l=s.loc(sel); s.move(l,fx); s.op('click'); l.click(); fr=[]
        l.fill('')
        for i in range(0,len(text),per): l.press_sequentially(text[i:i+per]); fr.append(s.snap(q=88))
        fr[-1]=s.snap(); s.op('frames',fr,.045*per)
    def pick(s,sel,label):
        """Drop-down: headless pictures don't show the system's own list, so an identical list is drawn for the picture."""
        l=s.loc(sel); s.move(l,.6); s.op('click')
        pos=l.evaluate('''(e,label)=>{const r=e.getBoundingClientRect(),o=[...e.options].map(x=>x.text),k=Math.max(0,o.findIndex(t=>t.startsWith(label)));const n=Math.min(8,o.length),a=Math.max(0,Math.min(k-3,o.length-n));const up=r.bottom+n*34+12>innerHeight;const d=document.createElement('div');d.id='_dd';d.style.cssText=`position:fixed;left:${r.left}px;width:${r.width}px;${up?'bottom:'+(innerHeight-r.top+3)+'px':'top:'+(r.bottom+3)+'px'};background:#fff;border:1px solid #c3ccd6;border-radius:8px;padding:5px;z-index:9999;box-shadow:0 16px 40px #0a22394d;font:500 14px var(--font-inter-tight),sans-serif;color:#1b2a3a`;for(let i=a;i<a+n;i++){const q=document.createElement('div');q.textContent=o[i];q.style.cssText='height:34px;line-height:34px;padding:0 12px;border-radius:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis';if(i==k)q.id='_dk';d.append(q)}(e.closest('dialog')||document.body).append(d);return k}''',label)
        s.show(.1); t=s.p.locator('#_dk'); s.p.evaluate("document.getElementById('_dk').style.cssText+=';background:#009A5C;color:#fff'"); b=t.bounding_box(); s.op('move',b['x']+min(90,b['width']/2),b['y']+17); s.op('img',s.snap(),.08); s.op('click')
        s.p.evaluate("document.getElementById('_dd').remove()"); l.select_option(index=pos); s.settle(250); s.show(.1)
    def files(s,sel,paths,wait=1800):
        s.loc(sel).set_input_files(paths); s.settle(wait); s.show()
    def wait(s,t): s.op('wait',t)
    # ---- narration ----
    def chapter(s,i): s.step=i
    def say(s,text,*acts,hint=None,gap=.38,lead=0):
        """'|' in the text marks where each action starts."""
        parts=text.split('|'); assert len(parts)-1==len(acts) or not acts,(text,len(acts)); clean=re.sub(r'\s+',' ',' '.join(parts)).strip()
        a,r=speak(clean); dur=len(a)/r; tot=len(''.join(parts)); pos=0; groups=[]
        for i,f in enumerate(acts):
            pos+=len(parts[i]); s.group=[]; f(); groups.append((dur*pos/tot,s.group))
        s.beats.append(dict(kind=s.kind,text=clean,dur=dur,groups=groups,step=s.step,hint=hint,gap=gap,lead=lead))
        print(f'  v{s.num} {len(s.beats):2d} {dur:4.1f}s {clean[:70]}',flush=True)
    def mute(s,dur,*acts,gap=.25):
        """A silent beat; each action starts at its own second: (at, action)."""
        g=[]
        for at,f in acts: s.group=[]; f(); g.append((at,s.group))
        s.beats.append(dict(kind='app',text='',dur=dur,groups=g,step=s.step,hint=None,gap=gap,lead=0)); print('  mute',len(s.beats),flush=True)
    def card(s,html,text,gap=.45):
        """Full-screen graphic. Elements with class r1, r2... appear at each '|' in the text; r0 at the start."""
        f=s.dir+'c.html'; n=text.count('|')
        css=CSS+''.join(f'<style>.r{i}{{opacity:var(--p{i},0);transform:translateY(calc((1 - var(--p{i},0))*26px))}}</style>' for i in range(n+1))
        open(f,'w').write('<!doctype html><meta charset=utf-8>'+css+html); s.cp.goto('file://'+f); s.cp.wait_for_timeout(250)
        def rev(i):
            fr=[]
            for k in range(1,11):
                t=k/10; s.cp.evaluate(f"document.documentElement.style.setProperty('--p{i}',{1-(1-t)**3})"); fr.append(s.snap(s.cp,91))
            s.op('frames',fr,1/FPS)
        s.kind='card'; first=s.snap(s.cp); s.say('|'+text,lambda:(s.op('img',first,.3),rev(0)),*[(lambda i=i:rev(i)) for i in range(1,n+1)],gap=gap); s.kind='app'
    # ---- standard cards ----
    def intro(s,text,sub,on=None):
        st=['Submitted','Pending','Approved','Disposal','Pickup','Sold/Closed']; on=on or []
        strip=''.join(f'<div style="flex:1;text-align:center;padding:20px 0;border-radius:99px;font-size:27px;font-weight:650;border:2px solid {"#00B56C" if i in on else "#27425a"};background:{"#009A5C" if i in on else "#0d1822"};color:{"#fff" if i in on else "#8FA0AE"}">{x}</div>'+('<div style="align-self:center;width:34px;height:3px;background:#27425a"></div>' if i<5 else '') for i,x in enumerate(st))
        s.card(f'''<div style="position:absolute;left:150px;right:150px;top:150px"><div class=r0 style="font-size:64px">{LOGO}</div>
        <div class=r0 style="margin-top:120px;font-size:30px;font-weight:650;letter-spacing:.14em;color:#2FBF7F">TRAINING VIDEO {s.num}</div><div class=r0 style="font-size:112px;font-weight:750;letter-spacing:-.035em;line-height:1.04;margin-top:16px;color:#fff;max-width:1560px">{s.title}</div><div class=r0 style="font-size:38px;color:#A9B6C1;margin-top:26px;max-width:1400px;line-height:1.35">{sub}</div></div>
        <div class=r0 style="position:absolute;left:150px;right:150px;bottom:120px;display:flex;gap:14px">{strip}</div>''',text)
    def outro(s,text,points,nxt=None):
        li=''.join(f'<div class=r{i+1} style="display:flex;gap:26px;align-items:center;font-size:40px;font-weight:550;margin-top:30px"><span style="width:52px;height:52px;border-radius:50%;background:#009A5C;display:grid;place-items:center;flex:none"><svg width=28 height=28 viewBox="0 0 24 24" fill=none stroke=#fff stroke-width=3.4><path d="M4 13l5 5L20 6"/></svg></span>{x}</div>' for i,x in enumerate(points))
        k=len(points)+1; n=f'<div style="font-size:26px;font-weight:650;letter-spacing:.14em;color:#2FBF7F">PROCEED TO VIDEO {s.num+1}</div><div style="font-size:56px;font-weight:700;margin-top:10px;color:#fff">{nxt}</div>' if nxt else f'<div style="font-size:56px;font-weight:700;color:#fff">Questions? support@surtrail.com</div><div style="font-size:32px;color:#A9B6C1;margin-top:10px">Or click your name at the top right, then Help Center.</div>'
        s.card(f'<div style="position:absolute;left:150px;right:150px;top:110px"><div class=r0 style="font-size:52px">{LOGO}</div><div class=r0 style="margin-top:64px;font-size:68px;font-weight:750;letter-spacing:-.03em;color:#fff">What you learned</div>{li}</div><div class=r{k} style="position:absolute;left:150px;right:150px;bottom:96px;padding:36px 48px;border:2px solid #00B56C;border-radius:22px;background:#0c1f1a">{n}</div>',text,gap=2.4)
    def save(s): json.dump(dict(num=s.num,title=s.title,steps=s.steps,beats=s.beats),open(s.dir+'v.json','w')); print('saved',s.num,len(s.beats),'beats',s.n,'pictures')
