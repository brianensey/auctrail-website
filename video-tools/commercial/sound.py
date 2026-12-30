"""Voice and an original upbeat track (120 beats a minute, 20 seconds), made from scratch."""
import sys; sys.path.insert(0,'/home/claude/auctrail-website/video-tools')
from tts import one
import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt
SR=48000; L=20*SR; rng=np.random.default_rng(3); hz=lambda m:440*2**((m-69)/12)
LINES=[(.45,"Old equipment. Retired computers."),(2.95,"Every city has a room like this."),(5.05,"Surtrail gives every asset a photo, a tag, and a record."),(9.0,"Approvals are signed online."),(11.2,"And when it sells, the report is ready."),(13.45,"For budget season, and for the auditor."),(16.05,"Surtrail."),(17.0,"From surplus to sold, all on the record.")]
vo=np.zeros(L); ends=[]
for t,x in LINES:
    s,r=one(x); s=resample_poly(s,2,1); i=int(t*SR); vo[i:i+len(s)]+=s[:L-i]; ends.append((t,round(t+len(s)/SR,2),x))
json.dump(ends,open('lines.json','w')); print(ends)
# quiet gaps inside line 3 tell when "photo", "tag" and "record" land
s,r=one(LINES[2][1]); e=np.array([np.abs(s[i:i+480]).max() for i in range(0,len(s)-480,480)]); q=e<.03; k=0
for i,z in enumerate(q):
    if z and not k: k=1; a=i
    if not z and k: k=0; (i-a)>3 and print('gap',round(5.05+a*.02,2),round(5.05+i*.02,2))
bp=lambda x,lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def kick(): t=np.arange(int(.3*SR))/SR; return np.sin(2*np.pi*(48*t+ (150-48)/38*(1-np.exp(-38*t))))*np.exp(-t*13)
def clap():
    n=int(.25*SR); t=np.arange(n)/SR; e=sum(np.where(t>=d,np.exp(-(t-d)*k),0) for d,k in((0,160),(.011,160),(.022,22))); return bp(rng.normal(0,1,n)*e,900,5200)*.9
def hat(d=.05): n=int(d*4*SR); t=np.arange(n)/SR; return bp(rng.normal(0,1,n),7000,15000)*np.exp(-t/d)
def ks(m,d,b=.5): # plucked string
    n=int(d*SR); N=int(SR/hz(m)); R=(N+1-b)*hz(m)/SR; n0=n; n=int(n*R)+4; buf=rng.uniform(-1,1,N); buf=np.convolve(np.r_[buf,buf],np.ones(3)/3,'same')[:N]; o=np.empty(n)
    for i in range(0,n,N): k=min(N,n-i); o[i:i+k]=buf[:k]; buf=.996*(b*buf+(1-b)*np.roll(buf,1))
    o=np.interp(np.arange(n0)*R,np.arange(n),o); return o*np.minimum(1,np.arange(n0)[::-1]/(.02*SR))
def bell(m,d=.6): t=np.arange(int(d*SR))/SR; f=hz(m); return (np.sin(2*np.pi*f*t+1.1*np.exp(-t*14)*np.sin(2*np.pi*f*4*t))*np.exp(-t*7)+.25*np.sin(4*np.pi*f*t)*np.exp(-t*11))*np.minimum(1,t*900)*np.minimum(1,(d-t)*60)
def bass(m,d): t=np.arange(int(d*SR))/SR; f=hz(m); y=sum(np.sin(2*np.pi*f*k*t)/k**1.5*np.exp(-t*k*1.4) for k in(1,2,3,4)); return np.tanh(1.3*y)*np.minimum(1,t*300)*np.minimum(1,(d-t)*60)
dr=np.zeros((L+SR,2)); mu=np.zeros((L+SR,2))
def put(b,y,at,v,p=0): i=int(at*SR); y=y[:len(b)-i]; b[i:i+len(y),0]+=y*v*np.sqrt((1-p)/2); b[i:i+len(y),1]+=y*v*np.sqrt((1+p)/2)
K,C=kick(),clap(); B=.5
ch=[(48,(60,64,67,72)),(55,(59,62,67,71)),(57,(60,64,69,72)),(53,(60,65,69,72))] # C G Am F
mel=[[(0,79),(.75,76),(1.5,79),(2.5,84),(3.5,83)],[(0,83),(.75,79),(1.5,74),(2.5,79)],[(0,81),(.75,76),(1.5,81),(2.5,84),(3.5,86)],[(0,84),(.75,81),(1.5,77),(2.5,81),(3,83)]]
STOP=19.0
for bar in range(10):
    T=bar*2; r,c=ch[bar%4]; full=bar>=2; brk=bar==7
    if bar==9: r,c=ch[0]
    for q in range(8):
        at=T+q*B/2
        if at>=STOP: break
        if q in(0,3,4) and not(brk and q>4): put(dr,K,at,.95 if q!=3 else .6)
        if q in(2,6): put(dr,C,at,.62)
        if full or q%2: put(dr,hat(.05 if q%2 else .025),at,.2 if q%2 else .11,.3)
        if full: put(dr,hat(.02),at+B/4,.07,-.35)
        if brk and q>=4:
            for z in(0,.125): put(dr,C,at+z,.22+.09*(q-4))
        # strum: down on the beat, up on the off beat
        if q in(0,2,3,5,6,7):
            up=q%2
            for j,m in enumerate(c[::-1] if up else c): put(mu,ks(m,.55 if q!=0 else .9),at+j*.009,(.2 if up else .27),-.45)
        if full and q in(0,3,4,6): put(mu,bass(r-12 if r>=53 else r,.24 if q else .34),at,.42)
        elif not full and q in(0,4): put(mu,bass(r-12 if r>=53 else r,.4),at,.38)
    if bar in(0,1,2,3,4,5,6,8,9):
        for b,m in mel[bar%4 if bar<8 else bar-8]:
            at=T+b*B
            if at<STOP: put(mu,bell(m),at,.15 if bar<2 else .21,.4); full and put(mu,bell(m+12,.4),at,.05,.55)
    if full:
        for q in range(16):
            at=T+q*.125
            if at<STOP and q%4: put(mu,bell(c[q%4]+12,.25),at,.05,-.6+.08*q)
for m in(36,48): put(mu,bass(m,.95),STOP,.4)
for j,m in enumerate((60,64,67,72,76)): put(mu,ks(m,1),STOP+j*.012,.34,-.3+.15*j)
put(dr,K,STOP,1); put(dr,C,STOP,.6); put(mu,bell(84,1),STOP,.25,.2); put(mu,bell(96,1),STOP,.1,-.2)
# a rising sweep into the garage and into the last scene
for at in(3.2,15.0): n=int(.95*SR); put(dr,bp(rng.normal(0,1,n),2500,11000)*(np.arange(n)/n)**2.5,at,.16)
m=(dr*.8+mu); ir=rng.normal(0,1,(int(.7*SR),2))*np.exp(-np.arange(int(.7*SR))/SR*8)[:,None]; ir/=np.sqrt((ir**2).sum(0))
N=len(m)+len(ir); wet=np.stack([np.fft.irfft(np.fft.rfft((mu+.25*dr)[:,c],N)*np.fft.rfft(ir[:,c],N),N) for c in(0,1)],1)[:len(m)]
m=(m+.16*wet)[:L]; m=np.tanh(m*1.1); m/=np.abs(m).max(); m[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
sf.write('music.wav',m*.8,SR)
env=np.convolve((np.abs(vo)>.02).astype(float),np.ones(int(.25*SR))/int(.25*SR),'same'); env=np.clip(env*2.2,0,1); w=np.hanning(int(.12*SR)); env=np.convolve(env,w/w.sum(),'same')
rms=lambda x:np.sqrt((x[np.abs(x)>.01]**2).mean())
v=vo/rms(vo)*.13; mm=m/rms(m)*.085*10**(-5.5*env/20)[:,None]
y=mm+v[:,None]; print('voice over music dB',20*np.log10(rms(v)/rms(mm*env[:,None])),'peak',np.abs(y).max()); sf.write('mix.wav',y/np.abs(y).max()*.9,SR)
