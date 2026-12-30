"""Surtrail thumbnails from the Dec 25 Auctrail ones (o1..o11.png): only the logo, changed words and numbers are redrawn."""
from playwright.sync_api import sync_playwright
from PIL import Image
import numpy as np
W='#ffffff'; N='#0A2239'; Y='#FFD778'; G='#5CE0A4'
# new number: (old picture, lines [(text,y,size,colour)], area to clear, new pill (fill,text) or None)
S={1:(1,[('Surtrail',547,170,G)],(78,405,700,562),None),2:(2,[],None,None),3:(3,[],None,None),
4:(4,[('asset',574,195,Y)],(78,412,520,590),None),5:(5,[],None,None),6:(6,[],None,None),
7:(7,[('Receive',375,174,N),('assets',553,174,N)],(78,215,705,600),None),
8:(8,[('Dispose of',375,174,W),('an asset',553,174,Y)],(78,235,860,575),None),
9:(11,[('Record',375,184,N),('a release',562,184,N)],(78,235,790,605),(N,W)),10:(9,[],None,(N,W)),11:(10,[],None,(N,W))}
def clear(a,k,r):
    x0,y0,x1,y1=r
    if k!=8: a[y0:y1,x0:x1]=a[300,60]; return
    yy,xx=np.mgrid[y0:y1,x0:x1]; acc=0 # rays: 15 degree wedges round (1440,570)
    A,B=[np.array(c,float) for c in(a[300,60],a[60,60])]
    for dy in(.125,.375,.625,.875):
        for dx in(.125,.375,.625,.875):
            acc=acc+(np.floor(np.degrees(np.arctan2(570-(yy+dy),1440-(xx+dx)))/15).astype(int)%2==0)
    m=(acc/16)[...,None]; a[y0:y1,x0:x1]=np.round(A*m+B*(1-m))
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1920,'height':1080})
    for n,(k,L,r,pill) in S.items():
        a=np.array(Image.open(f'o{k}.png').convert('RGB'))
        if r: clear(a,k,r)
        if pill: a[100:192,88:345]=a[300,60]
        a[918:1012,84:450]=255; Image.fromarray(a).save(f'b{n}.png')
        t=''.join(f'<text x=88 y={y} font-size={s} fill="{c}" letter-spacing="-.04em" font-weight=800>{x}</text>' for x,y,s,c in L)
        if pill: w=217.5 if n<10 else 240; t+=f'<rect x=96 y=108 width={w} height=75 rx=37.5 fill="{pill[0]}"/><text x={96+w/2} y=158.5 text-anchor=middle font-size=40 font-weight=750 letter-spacing="-.02em" fill="{pill[1]}">Video {n}</text>'
        open('t.html','w').write(f'<!doctype html><style>@font-face{{font-family:IT;src:url(file:///home/claude/t/node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2);font-weight:100 900}}body{{margin:0}}svg{{position:absolute;left:0;top:0;font-family:IT}}img{{position:absolute}}</style><img src=b{n}.png style="left:0;top:0"><svg width=1920 height=1080>{t}</svg><img src=logo.svg style="left:93px;top:932px;width:342px">')
        g.goto('file:///home/claude/media/th/t.html'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(150); g.screenshot(path=f'../send/Surtrail {n:02d} thumbnail.png')
