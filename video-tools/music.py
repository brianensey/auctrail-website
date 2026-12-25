"""Original background music, made here from scratch (no samples, no copyright)."""
import numpy as np,soundfile as sf
SR=48000; rng=np.random.default_rng(5)
hz=lambda m:440*2**((m-69)/12)
def ir():
    n=int(SR*3.2); t=np.arange(n)/SR; x=rng.normal(0,1,(n,2))*np.exp(-t*2.1)[:,None]; X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(n,1/SR); X*=(1/(1+(f/3200)**2))[:,None]*(f/(f+180))[:,None]; x=np.fft.irfft(X,n,axis=0); return x/np.sqrt((x**2).sum(0))
IR=ir()
def note(m,d,v,kind):
    n=int(SR*d); t=np.arange(n)/SR; f=hz(m)
    if kind=='piano':
        y=sum(a*np.sin(2*np.pi*f*k*np.sqrt(1+.0003*k*k)*t+p)*np.exp(-t*(1.1+.75*k)) for k,a,p in((1,1,0),(2,.42,.4),(3,.17,1.1),(4,.08,.2),(5,.04,2),(6,.02,.7))); y*=1-np.exp(-t*160)
        y+=.02*rng.normal(0,1,n)*np.exp(-t*90)
    elif kind=='pad':
        y=0
        for dt in(-.0035,-.0012,.0015,.004): y=y+sum(np.sin(2*np.pi*f*(1+dt)*k*t+rng.random()*6.3)/k**1.9 for k in(1,2,3,4))
        a=np.minimum(1,t/1.6)*np.minimum(1,(d-t)/1.8); y=y*a*.25*(1+.12*np.sin(2*np.pi*.19*t))
    else: y=np.sin(2*np.pi*f*t)*np.minimum(1,t/.05)*np.exp(-t*.55)+.25*np.sin(4*np.pi*f*t)*np.exp(-t*1.2)*np.minimum(1,t/.05)
    e=int(.03*SR); y[-e:]*=np.linspace(1,0,e); return y*v
def track(name,bpm,root,prog,pat,mel):
    beat=60/bpm; bars=32; L=int(SR*beat*4*bars); out=np.zeros((L+SR*6,2))
    def put(y,at,pan):
        i=max(0,int(at*SR)); y=y[:len(out)-i]; out[i:i+len(y),0]+=y*np.cos((pan+1)*np.pi/4); out[i:i+len(y),1]+=y*np.sin((pan+1)*np.pi/4)
    for b in range(bars):
        deg,third,ext=prog[b%len(prog)]; r=root+deg; T=b*4*beat; ch=[r,r+third,r+7,r+ext]; sec=b//8
        for j,m in enumerate([r-12,r,r+7,r+third,r+ext]): put(note(m,4*beat+1.9,.17 if j else .2,'pad'),T,(-.5,.5,-.25,.3,0)[j])
        put(note(r-24 if r>52 else r-12,3.8*beat,.34,'bass'),T,0)
        for j,s in enumerate(pat): 
            if sec==0 and j%2: continue
            if s is None: continue
            m=ch[s%4]+12*(s//4)+12; put(note(m,2.6,(.17+.05*(j==0))*(.85+.3*rng.random()),'piano'),T+j*beat/2+rng.normal(0,.006),-.35+.1*(j%8))
        if sec in(1,2,3) and b%2==0:
            for at,x in mel[(b//2)%len(mel)]: put(note(root+24+x,3.2,.2 if sec!=2 else .26,'piano'),T+at*beat+rng.normal(0,.008),.25)
    N=len(out)+len(IR); wet=np.stack([np.fft.irfft(np.fft.rfft(out[:,c],N)*np.fft.rfft(IR[:,c],N),N) for c in(0,1)],1)[:len(out)]
    y=out*.75+wet*.9; y[:len(y)-L]+=y[L:]; y=y[:L]; y=y/np.abs(y).max()*.7; sf.write(f'/home/claude/media/music/{name}.wav',y.astype('float32'),SR); print(name,L/SR)
I=(0,4,14);IV=(5,4,11);V=(-5+12,4,10+2);vi=(-3,3,10);ii=(2,3,10)
track('a_open road',74,50,[I,I,(7,4,12),(7,4,12),(-3,3,12),(-3,3,12),(5,4,14),(5,4,14)],[0,2,3,2,4,3,2,1],[[(0,7),(1.5,9),(3,12)],[(0,11),(2,7)],[(0,9),(1.5,7),(3,4)],[(0,2),(2,4),(3.5,7)]])
track('b_morning',70,53,[I,(5,4,14),(-3,3,10),(7,4,12)],[0,1,2,3,4,3,2,1],[[(0,4),(2,7),(3,9)],[(0,7),(2,2)],[(0,12),(1.5,11),(3,7)],[(0,9),(2,7),(3,4)]])
track('c_first light',78,48,[(5,4,14),I,(7,4,12),(-3,3,12)],[0,None,2,3,4,None,3,2],[[(0,9),(1,12),(3,16)],[(0,14),(2,12)],[(0,7),(1.5,9),(2.5,12)],[(0,11),(2,7)]])
