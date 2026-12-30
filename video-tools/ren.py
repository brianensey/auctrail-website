"""Draws the finished video from what eng.py recorded."""
import sys,json,os,subprocess,numpy as np,cv2,soundfile as sf
from eng import *
from tts import say as speak, when
def ease(t): t=min(1,max(0,t)); return t*t*(3-2*t)
class Pics:
    def __init__(s): s.c={}; s.o=[]
    def __getitem__(s,f):
        if f not in s.c:
            s.c[f]=cv2.imread(f); s.o.append(f)
            if len(s.o)>10: s.c.pop(s.o.pop(0))
        return s.c[f]
def html_png(p,html,f,w,h): p.set_viewport_size({'width':w,'height':h}); open(ROOT+'cap/_h'+str(os.getpid())+'.html','w').write('<!doctype html><meta charset=utf-8>'+CSS+html); p.goto('file://'+ROOT+'cap/_h'+str(os.getpid())+'.html'); p.wait_for_timeout(80); p.screenshot(path=f,omit_background=True)
def timeline(d):
    """Turns beats into absolute-time events."""
    t=0.0; ev=[]; voice=[]; srt=[]; cur=None
    for b in d['beats']:
        if b['text']: a_,r_=speak(b['text']); b['groups']=[[when(b['text'],g[0]/b['dur']),g[1]] for g in b['groups']]; b['dur']=len(a_)/r_
        t0=t+b.get('lead',0); b['text'] and (voice.append((t0+.12,b['text'])),srt.append((t0+.12,t0+.12+b['dur'],b['text']))); ev.append((t,'kind',b['kind'],b['step'],b['hint']))
        x=t0
        for at,ops in b['groups']:
            first=next((i for i,o in enumerate(ops) if o[0] in('click','frames','img','ring')),0)
            x=max(x,t0+.12+at-(.65 if any(o[0]=='move' for o in ops[:first+1]) else .05)); x=max(x,t)
            for o in ops:
                hu=.72 if x>t0+at+.9 else 1  # hurry when the screen falls behind the words
                if o[0]=='img': ev.append((x,'img',o[1],o[2])); x+=min(.12,o[2])
                elif o[0]=='frames':
                    k=o[2]*(.68 if o[2]>=.085 else 1)  # typing keeps up with the faster voice
                    for f in o[1]: ev.append((x,'img',f,0)); x+=k
                    x+=.12
                elif o[0]=='move': ev.append((x,'move',o[1],o[2])); x+=.62*hu
                elif o[0]=='click': ev.append((x+.08,'click')); x+=.68*hu
                elif o[0]=='ring': ev.append((x,'ring',o[1])); x+=.15
                elif o[0]=='cam': ev.append((x,'cam',o[1])); x+=.25
                elif o[0]=='wait': x+=o[1]
        t=max(t0+.12+b['dur']+b['gap'],x+.45)
    return t,ev,voice,srt
def render(num):
    dr=f'{ROOT}cap/v{num:02d}/'; d=json.load(open(dr+'v.json')); T,ev,voice,srt=timeline(d); n=int((T+1.0)*FPS); steps=d['steps']
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page()
        html_png(g,'<style>body:before{display:none}</style>' if d.get('hero') else '',dr+'bg.png',W,H); bg=cv2.imread(dr+'bg.png').astype('float32')
        bands={}
        for e in ev:
            if e[1]=='kind' and e[2]=='app' and (e[3],e[4]) not in bands:
                k=e[3]; dots=''.join(f'<i style="width:{44 if i==k else 14}px;height:14px;border-radius:9px;background:{"#00B56C" if i<=k else "#27425a"}"></i>' for i in range(len(steps)))
                f=f'{dr}band{len(bands)}.png'; hint=f'<span style="font-size:27px;color:#A9B6C1;font-weight:500">{e[4]}</span>' if e[4] else ''
                if d.get('hero'): html_png(g,'<style>body,html{background:transparent!important;width:1920px;height:132px}body:before{display:none}</style><div style="position:absolute;left:144px;right:144px;top:26px;display:flex;gap:16px">'+''.join(f'<div style="flex:1;height:80px;display:grid;place-items:center;border-radius:99px;font-size:33px;font-weight:650;border:2px solid {"#00B56C" if i<=k else "#27425a"};background:{"#009A5C" if i==k else "#0d1822"};color:{"#fff" if i==k else "#7fd8b0" if i<k else "#8FA0AE"}"><span>{i+1}&ensp;{x}</span></div>' for i,x in enumerate(steps))+'</div>',f,1920,132)
                else: html_png(g,f'<style>body,html{{background:transparent!important;width:1920px;height:132px}}body:before{{display:none}}</style><div style="position:absolute;left:144px;right:144px;top:0;height:132px;display:flex;align-items:center;gap:30px"><b style="flex:none;width:58px;height:58px;border-radius:50%;background:#009A5C;color:#fff;font-size:30px;display:grid;place-items:center">{k+1}</b><div style="display:flex;flex-direction:column;gap:3px"><span style="font-size:36px;font-weight:700;color:#fff;letter-spacing:-.01em">{steps[k]}</span>{hint}</div><div style="margin-left:auto;display:flex;gap:9px;align-items:center">{dots}</div><span style="font-size:40px;margin-left:26px">{LOGO}</span></div>',f,1920,132)
                im=cv2.imread(f,-1).astype('float32'); a=im[...,3:]/255; bands[(e[3],e[4])]=(im[...,:3]*a+bg[948:1080]*(1-a)).astype('uint8')
        html_png(g,'<style>body,html{background:transparent!important;width:60px;height:60px}body:before{display:none}</style><svg width=60 height=60 viewBox="0 0 60 60" style="position:absolute;left:0;top:0;filter:drop-shadow(0 3px 4px #000a)"><path d="M8 5v37l9.500-8.500 6 14 7-3-6-13.500H38z" fill="#fff" stroke="#0A2239" stroke-width="2.600" stroke-linejoin="round"/></svg>',dr+'cur.png',60,60); cur=cv2.imread(dr+'cur.png',-1).astype('float32'); b.close()
    # rounded window with a soft shadow
    m=np.zeros((H,W),'uint8'); r=18
    cv2.rectangle(m,(AX+r,AY),(AX+AW-r-1,AY+AH-1),255,-1); cv2.rectangle(m,(AX,AY+r),(AX+AW-1,AY+AH-r-1),255,-1)
    for x,y in((AX+r,AY+r),(AX+AW-r-1,AY+r),(AX+r,AY+AH-r-1),(AX+AW-r-1,AY+AH-r-1)): cv2.circle(m,(x,y),r,255,-1,cv2.LINE_AA)
    sh=cv2.GaussianBlur(m,(0,0),26).astype('float32')[...,None]/255*.6; stage=(bg*(1-sh)).astype('uint8'); 
    edge=cv2.morphologyEx(m,cv2.MORPH_GRADIENT,np.ones((3,3),'uint8')); stage[edge>100]=(92,70,46); mk=m[AY:AY+AH,AX:AX+AW]; corners=[(slice(0,r+1),slice(0,r+1)),(slice(0,r+1),slice(AW-r-1,AW)),(slice(AH-r-1,AH),slice(0,r+1)),(slice(AH-r-1,AH),slice(AW-r-1,AW))]
    pics=Pics(); out=dr+'v.part.mp4'
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',out],stdin=subprocess.PIPE)
    FULL=[0,0,VW,VH]
    def fit(q):
        if q is None: return FULL
        return q
    st=dict(kind='card',img=None,old=None,ft=-9,fd=.1,cam=FULL,cam0=FULL,ct=-9,ring=None,ring0=None,rt=-9,mx=VW*.55,my=VH*.6,m0=(VW*.55,VH*.6),mt=-9,clicks=[],band=None,band0=None,bt=-9,kt=-9,last=None)
    i=0; key=None; base=None; prev=None
    def content(f,cam):
        im=pics[f]
        if im.shape[1]==W: return im
        k=im.shape[1]/VW; x0,y0,x1,y1=[int(round(v*k)) for v in cam]; return cv2.resize(im[y0:y1,x0:x1],(AW,AH),interpolation=cv2.INTER_AREA)
    for fr in range(n):
        t=fr/FPS
        while i<len(ev) and ev[i][0]<=t+1e-6:
            e=ev[i]; i+=1; et=e[0]
            if e[1]=='kind':
                if e[2]!=st['kind']: st.update(kind=e[2],kt=t,last=prev,ring=None,ring0=None,cam=FULL,cam0=FULL,ct=-9,old=None); 
                nb=bands.get((e[3],e[4])) if e[2]=='app' else None
                if nb is not None and nb is not st['band']: st.update(band0=st['band'],band=nb,bt=t)
            elif e[1]=='img': st.update(old=st['img'] if e[3]>0 else None,img=e[2],ft=et,fd=max(e[3],.001))
            elif e[1]=='move': st.update(m0=(st['mx'],st['my']),mx=e[2],my=e[3],mt=et)
            elif e[1]=='click': st['clicks'].append((et,st['mx'],st['my'])); st['ring0'],st['ring'],st['rt']=st['ring'],None,et
            elif e[1]=='ring': st.update(ring0=st['ring'],ring=e[2],rt=et)
            elif e[1]=='cam': st.update(cam0=st['camnow'],cam=fit(e[2]),ct=et)
        if st['img'] is None: ff.stdin.write(stage.tobytes()); prev=stage; continue
        c=ease((t-st['ct'])/.8); cam=[a+(z-a)*c for a,z in zip(st['cam0'],st['cam'])]; st['camnow']=cam
        f=ease((t-st['ft'])/st['fd']); old=st['old'] if f<1 else None; isapp=pics[st['img']].shape[1]!=W
        if old and (pics[old].shape!=pics[st['img']].shape): old=None
        k2=(st['img'],old,f if old else 1,tuple(cam) if isapp else 0)
        if k2!=key:
            base=content(st['img'],cam)
            if old: base=cv2.addWeighted(content(old,cam),1-f,base,f,0)
            key=k2
        if not isapp: fm=base.copy() if t-st['kt']<.45 else base
        else:
            fm=stage.copy(); a=base.copy(); z=AW/(cam[2]-cam[0]); P=lambda x,y:((x-cam[0])*z,(y-cam[1])*z)
            for rg,al in((st['ring0'],1-ease((t-st['rt'])/.25)),(st['ring'],ease((t-st['rt'])/.3))):
                if rg and al>.01:
                    (x0,y0),(x1,y1)=P(rg[0],rg[1]),P(rg[2],rg[3]); q=[int(max(4,x0)),int(max(4,y0)),int(min(AW-5,x1)),int(min(AH-5,y1))]
                    if q[2]-q[0]<8 or q[3]-q[1]<8: continue
                    dim=cv2.convertScaleAbs(a,alpha=1-.34*al); dim[q[1]:q[3],q[0]:q[2]]=a[q[1]:q[3],q[0]:q[2]]; a=dim
                    pu=.75+.25*math.sin(t*4.2); o=a.copy(); cv2.rectangle(o,(q[0],q[1]),(q[2],q[3]),G,9,cv2.LINE_AA); a=cv2.addWeighted(o,.28*al*pu,a,1-.28*al*pu,0); o=a.copy(); cv2.rectangle(o,(q[0],q[1]),(q[2],q[3]),(140,215,70),3,cv2.LINE_AA); a=cv2.addWeighted(o,al,a,1-al,0)
            for ct,x,y in st['clicks'][-3:]:
                for dl in(0,.26,.52):
                    q=(t-ct-dl)/.75
                    if 0<=q<=1:
                        cx,cy=P(x,y); R=14+62*(1-(1-q)**2); al=(1-q)*.95; X0,Y0,X1,Y1=[int(v) for v in(max(0,cx-90),max(0,cy-90),min(AW,cx+90),min(AH,cy+90))]
                        if X1<=X0 or Y1<=Y0: continue
                        roi=a[Y0:Y1,X0:X1]; o=roi.copy(); ce=(int(cx-X0),int(cy-Y0)); cv2.circle(o,ce,int(R),(130,230,70),-1,cv2.LINE_AA); roi=cv2.addWeighted(o,al*.38,roi,1-al*.38,0); o=roi.copy(); cv2.circle(o,ce,int(R),(235,255,225),4,cv2.LINE_AA); a[Y0:Y1,X0:X1]=cv2.addWeighted(o,al,roi,1-al,0)
            u=ease((t-st['mt'])/.42); mx,my=st['m0'][0]+(st['mx']-st['m0'][0])*u,st['m0'][1]+(st['my']-st['m0'][1])*u
            if u>=1: st['m0']=(st['mx'],st['my'])
            cx,cy=[int(v)-8+0*k for k,v in enumerate(P(mx,my))]; cy+=3
            if -50<cx<AW and -50<cy<AH:
                X0,Y0,X1,Y1=max(0,cx),max(0,cy),min(AW,cx+60),min(AH,cy+60); s=cur[Y0-cy:Y1-cy,X0-cx:X1-cx]; al=s[...,3:]/255; a[Y0:Y1,X0:X1]=(a[Y0:Y1,X0:X1]*(1-al)+s[...,:3]*al).astype('uint8')
            for sy,sx in corners: q=mk[sy,sx][...,None]/255.; bgc=fm[AY:AY+AH,AX:AX+AW][sy,sx]; a[sy,sx]=(a[sy,sx]*q+bgc*(1-q)).astype('uint8')
            fm[AY:AY+AH,AX:AX+AW]=a
            if st['band'] is not None:
                q=ease((t-st['bt'])/.3); fm[948:1080]=st['band'] if q>=1 or st['band0'] is None else cv2.addWeighted(st['band0'],1-q,st['band'],q,0)
        q=(t-st['kt'])/.4
        if q<1 and st['last'] is not None: fm=cv2.addWeighted(st['last'],1-ease(q),fm,ease(q),0)
        if fr<12: fm=cv2.convertScaleAbs(fm,alpha=fr/12)
        if fr>n-20: fm=cv2.convertScaleAbs(fm,alpha=max(0,(n-fr)/20))
        prev=fm; ff.stdin.write(np.ascontiguousarray(fm).tobytes())
    ff.stdin.close(); assert ff.wait()==0; os.replace(out,dr+'v.mp4')
    if d.get('hero'): print('hero',n/FPS); return
    sound(num,d,dr,n,voice,srt)
def sound(num,d,dr,n,voice,srt):
    # voice + quiet music
    SR=48000; v=np.zeros(int((n/FPS)*SR)+SR,'float32')
    for at,tx in voice:
        s,r=speak(tx); s=np.interp(np.arange(int(len(s)*SR/r))*r/SR,np.arange(len(s)),s).astype('float32'); o=int(at*SR); v[o:o+len(s)]+=s
    sf.write(dr+'voice.wav',v,SR); dur=n/FPS
    mus=sorted(f for f in os.listdir(ROOT+'music') if f.endswith('.wav')); mu=ROOT+'music/'+mus[(num-1)%len(mus)]
    name=f'{ROOT}out/Surtrail {num:02d} {d["title"].replace(",","")}'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',dr+'v.mp4','-i',dr+'voice.wav','-stream_loop','-1','-i',mu,'-filter_complex',f"[1:a]highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,acompressor=threshold=-20dB:ratio=2:attack=8:release=120,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[v];[2:a]volume=-17dB,aresample=48000,afade=t=in:d=2,afade=t=out:st={dur-3.5}:d=3.4[m];[v][m]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=.6:attack=2:release=60:level=0,aformat=channel_layouts=stereo[a]",'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','224k','-t',f'{dur}','-movflags','+faststart',name+'.part.mp4'],check=True); os.replace(name+'.part.mp4',name+'.mp4')
    ts=lambda x:f'{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x*1000%1000):03d}'; q=1
    with open(name+'.srt','w') as o:
        for a,z,tx in srt:
            w=tx.split(); L=max(1,math.ceil(len(w)/13)); ch=[w[j*len(w)//L:(j+1)*len(w)//L] for j in range(L)]; c=0
            for x in ch: m=len(' '.join(x)); tot=sum(len(' '.join(y)) for y in ch); o.write(f"{q}\n{ts(a+(z-a)*c/tot)} --> {ts(a+(z-a)*(c+m)/tot)}\n{' '.join(x)}\n\n"); c+=m; q+=1
    print('DONE',name,round(dur,1),'s',flush=True)
if __name__=='__main__':
    for x in sys.argv[2:] if sys.argv[1]=='sound' else sys.argv[1:]:
        if sys.argv[1]!='sound': render(int(x)); continue
        dr=f'{ROOT}cap/v{int(x):02d}/'; d=json.load(open(dr+'v.json')); T,ev,vo,sr=timeline(d); sound(int(x),d,dr,int((T+1.0)*FPS),vo,sr)
