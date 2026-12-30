"""YouTube thumbnails, 1920x1080, one look for the whole set. Run after recording (it uses the memo and report pictures)."""
from kit import *
import glob
S='file:///home/claude/auctrail/v2/public/sample-photos/'; M='file://'+ROOT
pg=lambda n:'file://'+sorted(glob.glob(f'{ROOT}cap/v{n:02d}/m-*.png'))[0]
photo=lambda t,pos='50% 50%':f'<div class=ph style="background:url({S}{t}-1.webp) {pos}/cover"></div>'
chip=lambda t,c='#009A5C',s='',f='#fff':f'<div class=chip style="background:{c};color:{f};{s}">{t}</div>'
ck='<svg width=58 height=58 viewBox="0 0 24 24" fill=none stroke=#fff stroke-width=3.4><path d="M4 13l5 5L20 6"/></svg>'
paper=lambda n,h=1000:f'<div class=paper style="height:{h}px"><img src="{pg(n)}"></div>'
row=lambda a,b,c='#009A5C':f'<div class=row><b style="background:{c}">{a}</b><span>{b}</span></div>'
T={1:('Start<br>Here','A quick tour',photo('FD-00412')+chip('6 stages, 1 trail',s='left:40px;bottom:-30px')),
2:('Set Up<br>In 9 Steps','Your organization',f'<div class=card>{row(ck,"Approval rule")}{row(ck,"Departments")}{row(ck,"Locations")}{row(ck,"Auction sites")}{row(9,"Done","#0A2239")}</div>'),
3:('Add Your<br>Team','Users and lists',f'<div class=card>{row("DO","Surplus Manager","#0A2239")}{row("MB","Public Works")}{row("EP","Fire, Police")}{row("+","Add A User","#54585A")}</div>'),
4:('Add An<br>Asset','From photo to ticket',photo('PW-01482')+chip('Ticket 26-00071',s='left:40px;bottom:-30px')),
5:('Send The<br>Memo','Review and create',paper(5)+chip('Email For Signature','#0A2239','left:-20px;bottom:40px')),
6:('Sign The<br>Memo','For Approval Officers',f'<div class=card style="padding:60px 56px"><div class=small>Your Full Name</div><div class=sig>Grace Holloway</div><div class=small style="margin-top:56px">6-digit code</div><div class=code>{"".join(f"<i>{x}</i>" for x in "941463")}</div></div>'+chip('Approved '+'&#10003;',s='right:10px;bottom:-34px')),
7:('Receive<br>Assets','What’s in your yard',photo('PW-01311')+chip('Received &#10003;',s='left:40px;bottom:-30px')+chip('Not Receiving?','#FFDF4F','right:-10px;top:-30px','#0A2239')),
8:('Dispose<br>Of Assets','Record the sale',photo('PW-00961')+chip('Auction','#0A2239','left:-20px;bottom:150px')+chip('Transfer','#009A5C','left:40px;bottom:10px')),
9:('Record A<br>Release','Who took it, and how',photo('PW-01290')+chip('Released &#10003;',s='left:40px;bottom:-30px')),
10:('Import<br>And Report','Excel in, reports out',paper(10).replace('<img ','<img style="width:1300px" ')+chip('Excel','#107C41','left:-30px;top:120px')+chip('PDF','#0A2239','left:-30px;top:270px')),
11:('Tags, Photos<br>And iPad','Work in the yard',f'<div class=pad><img src="{M}ipad/L-item-sold1.png"></div><div class=tagc><img src="{M}cap/v11/tag.png"></div>')}
CS='''<style>body{background:#0A2239}body:before{background:radial-gradient(1000px 900px at 92% 0,#17497c 0,transparent 70%),radial-gradient(1000px 800px at 0 110%,#00764699 0,transparent 70%),linear-gradient(#ffffff0a 1px,transparent 1px) 0 0/60px 60px,linear-gradient(90deg,#ffffff0a 1px,transparent 1px) 0 0/60px 60px}
.t{position:absolute;left:96px;top:300px;font-weight:850;letter-spacing:-.045em;line-height:.98;color:#fff;white-space:nowrap}.s{position:absolute;left:100px;bottom:120px;font-size:62px;font-weight:650;color:#5FE0A6;letter-spacing:-.01em}
.n{position:absolute;left:96px;top:84px;display:flex;align-items:center;gap:36px}.n b{background:#009A5C;color:#fff;font-size:72px;font-weight:800;height:116px;min-width:116px;padding:0 26px;border-radius:26px;display:grid;place-items:center}
.r{position:absolute;right:96px;top:150px;width:800px;height:780px}.ph{width:100%;height:100%;border-radius:44px;border:10px solid #fff;box-shadow:0 40px 90px #000a}
.chip{position:absolute;font-size:62px;font-weight:780;padding:20px 40px;border-radius:24px;box-shadow:0 18px 44px #0009;white-space:nowrap;letter-spacing:-.02em}
.card{background:#fff;border-radius:44px;height:100%;padding:44px 50px;display:flex;flex-direction:column;justify-content:space-around;box-shadow:0 40px 90px #000a;color:#0A2239}
.row{display:flex;align-items:center;gap:36px;font-size:64px;font-weight:740;letter-spacing:-.025em}.row b{width:104px;height:104px;border-radius:50%;color:#fff;font-size:46px;display:grid;place-items:center;flex:none}
.small{font-size:40px;font-weight:600;color:#54585A}.sig{font:italic 98px 'Times New Roman',Times,serif;border-bottom:6px solid #0A2239;white-space:nowrap}.code{display:flex;gap:14px}.code i{font-style:normal;flex:1;height:130px;border:5px solid #009A5C;border-radius:18px;font-size:80px;font-weight:780;display:grid;place-items:center}
.paper{position:absolute;left:40px;top:-60px;width:740px;overflow:hidden;border-radius:18px;background:#fff;box-shadow:0 40px 90px #000b;transform:rotate(3deg)}.paper img{width:100%}
.pad{position:absolute;right:-20px;top:-20px;width:900px;border:26px solid #0b0d0f;border-radius:56px;overflow:hidden;box-shadow:0 0 0 4px #6b7580,0 40px 90px #000b}.pad img{width:100%;display:block}.tagc{position:absolute;left:-60px;bottom:-10px;width:640px;background:#fff;padding:18px;border-radius:22px;box-shadow:0 24px 60px #000b;transform:rotate(-4deg)}.tagc img{width:100%;display:block}</style>'''
def main():
    os.makedirs(ROOT+'thumb',exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1080})
        for n,(t,s,r) in T.items():
            w=max(len(x) for x in t.split('<br>')); fs=min(210,int(1560/w)); f=ROOT+'cap/_t.html'
            open(f,'w').write(f'<!doctype html><meta charset=utf-8>{CSS}{CS}<div class=n><b>{n}</b><span style="font-size:92px">{LOGO}</span></div><div class=t style="font-size:{fs}px">{t}</div><div class=s>{s}</div><div class=r>{r}</div>')
            g.goto('file://'+f); g.wait_for_timeout(300); o=f'{ROOT}thumb/Surtrail {n:02d} thumbnail.jpg'; g.screenshot(path=o,type='jpeg',quality=92); print(o,os.path.getsize(o)//1024,'KB')
main()
