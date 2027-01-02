import sys,re,json,subprocess,numpy as np,cv2,soundfile as sf
sys.path.insert(0,'/home/claude/vt/video-tools')
import tts
from tts import one,sents,PAUSE
D='/home/claude/v11/'; SR=48000
def srt(f):
    R=[]
    for b in open(f).read().strip().split('\n\n'):
        l=b.split('\n'); p=lambda s:(lambda h,m,x:int(h)*3600+int(m)*60+float(x.replace(',','.')))(*s.split(':'))
        a,z=[p(x) for x in l[1].split(' --> ')]; R.append([a,z,' '.join(l[2:])])
    return R
beats=[]
for a,z,t in srt(D+'old.srt'):
    if beats and abs(beats[-1][1]-a)<.01: beats[-1][1]=z; beats[-1][2]+=' '+t
    else: beats.append([a,z,t])
SW={"It's still being tested, so this is a first look.":"It's free to download, from the App Store."}
OUT_OLD="Print a tag for every asset, download photos for your auction listings, and watch for the iPad app."
OUT_NEW="Print a tag for every asset, download photos for your auction listings, and get the iPad app from the App Store."
def voice(new):
    v=np.zeros(int(133.6*SR)+SR,'float32'); S=[]
    for a,z,t in beats:
        at=a; shift=0
        for s in sents(t):
            w,r=one(s); L=len(w)/r; say=s
            if new and s in SW: say=SW[s]
            if new and s==OUT_OLD: say=OUT_NEW
            x,r=one(say); l=len(x)/r
            if say!=s: print('swap',round(at,2),'old',round(L,2),'new',round(l,2))
            o=int((at+shift)*SR); y=np.interp(np.arange(int(l*SR))*r/SR,np.arange(len(x)),x).astype('float32'); v[o:o+len(y)]+=y; S.append([at+shift,at+shift+l,say])
            if say!=s and l>L: shift+=l-L
            at+=L+PAUSE
        if abs(at-PAUSE-z)>.02: print('CHECK',a,z,at-PAUSE)
    return v,S
def mix(v,out):
    sf.write(D+'voice.wav',v,SR); dur=133.6
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'voice.wav','-stream_loop','-1','-i','/home/claude/media/music/b_morning.wav','-filter_complex',f"[0:a]highpass=f=70,equalizer=f=220:t=q:w=1:g=-1.5,acompressor=threshold=-20dB:ratio=2:attack=8:release=120,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[v];[1:a]volume=-17dB,aresample=48000,afade=t=in:d=2,afade=t=out:st={dur-3.5}:d=3.4[m];[v][m]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=.6:attack=2:release=60:level=0,aformat=channel_layouts=stereo[a]",'-map','[a]','-t',str(dur),out],check=True)
if __name__=='__main__':
    v,_=voice(False); mix(v,D+'redo_old.wav'); v,S=voice(True); mix(v,D+'new.wav'); json.dump(S,open(D+'sents.json','w'))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',D+'old.mp4','-vn',D+'orig.wav'])
    a,_=sf.read(D+'orig.wav'); b,_=sf.read(D+'redo_old.wav'); c,_=sf.read(D+'new.wav'); n=min(len(a),len(b),len(c)); a,b,c=a[:n],b[:n],c[:n]
    db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
    print('orig',db(a),'remade',db(b),'difference',db(a-b),'corr',np.corrcoef(a[:,0],b[:,0])[0,1])
    for s in range(0,133,10): k=slice(s*SR,(s+10)*SR); print(s,round(db(a[k]),1),'diff redo',round(db(a[k]-b[k]),1),'diff new',round(db(a[k]-c[k]),1))
