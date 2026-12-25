import hashlib,os,re,numpy as np,soundfile as sf
os.makedirs('/home/claude/media/tts/c',exist_ok=True); _k=None
SAY=[(r'\bVIN\b','vin'),(r'(\d\d)-0*(\d+)\b',lambda m:f'{int(m[1])} dash {m[2]}'),(r'→',', then '),(r', (and|or|then|with|so|for) ',r' \1 ')]
def one(text,voice='af_heart',speed=1.0):
    global _k
    t=text
    for a,b in SAY: t=re.sub(a,b,t)
    f='/home/claude/media/tts/c/'+hashlib.md5(f'{voice}|{speed}|{t}'.encode()).hexdigest()+'.wav'
    if not os.path.exists(f):
        if not _k:
            from kokoro_onnx import Kokoro
            _k=Kokoro('/home/claude/media/tts/kokoro-v1.0.onnx','/home/claude/media/tts/voices-v1.0.bin')
        s,r=_k.create(t,voice=voice,speed=speed,lang='en-us')
        i=np.where(np.abs(s)>.008)[0]; s=s[max(0,i[0]-600):i[-1]+1800]; k=np.minimum(1,np.arange(len(s))/200); s=s*k*k[::-1]; sf.write(f,s,r)
    s,r=sf.read(f,dtype='float32'); return s,r

PAUSE=.5
def sents(text): return re.split(r'(?<=[.?!])\s+',text.strip())
def say(text):
    """Sentence by sentence, at a calm pace, with a breath between them."""
    out=[]; r=24000
    for i,t in enumerate(sents(text)):
        a,r=one(t); 
        if i: out.append(np.zeros(int(PAUSE*r),'float32'))
        out.append(a.astype('float32'))
    return np.concatenate(out),r
def when(text,frac):
    """The second at which this share of the text is reached."""
    S=sents(text); tot=sum(len(x) for x in S)+len(S)-1; c=frac*tot; t=0
    for x in S:
        a,r=one(x); d=len(a)/r
        if c<=len(x)+.5 : return t+d*max(0,c)/max(1,len(x))
        c-=len(x)+1; t+=d+PAUSE
    return t
