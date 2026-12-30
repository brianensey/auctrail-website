from playwright.sync_api import sync_playwright
L=open('/home/claude/auctrail-website/video-tools/logo-dark.svg').read()
ck='<path d="M-8 1l6 6L9-7" fill=none stroke=#0a9f60 stroke-width=4.4 />'
def page(steps,done,w,x0,x1,extra=''):
    n=len(steps); xs=[x0+(x1-x0)*i/(n-1) for i in range(n)]; s=''
    for i,(x,(a,b)) in enumerate(zip(xs,steps)):
        ok=i<done; c='#0a9f60' if ok else '#8a94a0'
        s+=f'<g transform="translate({x} 798)"><circle r=26 fill="#070d14"/><circle r=23 fill=none stroke="{c}" stroke-width=6 />'+(f'<g transform="scale(1.25)">{ck}</g>' if ok else f'<text y=8 text-anchor=middle font-size=23 font-weight=700 fill="{c}">{i+1}</text>')+f'<text y=66 text-anchor=middle font-size={w} font-weight=700 fill="{"#fff" if ok else "#a7b0ba"}">{a}</text><text y=101 text-anchor=middle font-size=24 fill="#7f8b97">{b}</text></g>'
    return f'''<!doctype html><meta charset=utf-8><style>body{{margin:0;width:2560px;height:1440px;overflow:hidden;background:#060b12;font-family:Inter;position:relative}}
.b{{position:absolute;inset:0;background:radial-gradient(1200px 640px at 0 72%,#07402a 0,transparent 72%),radial-gradient(1500px 900px at 100% 22%,#143a63 0,transparent 70%)}}
.g{{position:absolute;inset:0;background:linear-gradient(#ffffff09 2px,transparent 2px) 0 24px/87px 87px,linear-gradient(90deg,#ffffff09 2px,transparent 2px) 0 0/87px 87px}}
.l{{position:absolute;left:0;right:0;top:528px;text-align:center}}.l svg,.l img{{height:128px;width:auto}}svg.s{{position:absolute;inset:0}}</style><div class=b></div><div class=g></div>
<div class=l><img src="file:///home/claude/auctrail-website/video-tools/logo-dark.svg"></div>
<svg class=s width=2560 height=1440><text x=1280 y=718 text-anchor=middle font-size=39 fill="#a9b4bf" letter-spacing=.6>Surplus property tracking for public agencies</text><path d="M{x0} 798H{x1}" stroke="#2b4157" stroke-width=7 />{s}</svg>{extra}'''
A=[('Submitted','staff log it'),('Pending','on a council memo'),('Approved','council said yes'),('Closed','sold or transferred')]
N=[('Submitted','by a department'),('Pending','on a memo'),('Approved','officer signed'),('Disposal','sell or transfer'),('Pickup','awaiting release'),('Sold/Closed','on the record')]
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':2560,'height':1440})
    for f,a in(('Surtrail YouTube banner',(N,5,30,700,1860)),('Surtrail YouTube banner - name only',(A,3,33,700,1860))):
        open('b.html','w').write(page(*a)); g.goto('file:///home/claude/media/ad/b.html'); g.wait_for_timeout(400); g.screenshot(path=f'../send/{f}.png')
