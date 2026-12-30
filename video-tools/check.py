import glob,subprocess,re,cv2,numpy as np
for f in sorted(glob.glob('/home/claude/media/out/*.mp4')):
    c=cv2.VideoCapture(f); n=int(c.get(7)); d=n/30; T=[]; dark=0
    for k in range(18):
        c.set(1,int(n*(k+.5)/18)); ok,i=c.read(); assert ok; dark+=i.mean()<4; T.append(cv2.resize(i,(640,360),interpolation=3))
    o='/tmp/l/m'+re.search(r'Surtrail (\d\d)',f)[1]+'.jpg'; cv2.imwrite(o,np.vstack([np.hstack(T[k:k+3]) for k in range(0,18,3)]),[1,80])
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; I=re.findall(r'I:\s+(-[\d.]+) LUFS',e)[-1]; P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1]
    s=open(f[:-4]+'.srt').read(); q=re.findall(r'(\d\d):(\d\d):(\d\d),(\d+) --> (\d\d):(\d\d):(\d\d),(\d+)',s); t=[(int(a)*3600+int(b)*60+int(x)+int(y)/1000,int(g)*3600+int(h)*60+int(i_)+int(j)/1000) for a,b,x,y,g,h,i_,j in q]
    bad=sum(t[k][0]<t[k-1][1]-.01 for k in range(1,len(t)))
    old=re.findall(r'\b(auctrail|council|items?|check(?:ed)? in|close out|buyer|tick)\b',s,re.I)
    print(f.split('/')[-1][:30],round(d),'s',I,'LUFS peak',P,'| captions',len(t),'end',t[-1][1],'overlaps',bad,'| old words',old,'| dark',dark,'|',round(__import__('os').path.getsize(f)/1e6),'MB')
