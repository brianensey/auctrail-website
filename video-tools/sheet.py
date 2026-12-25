import json,sys,cv2,numpy as np,textwrap
for n in map(int,sys.argv[1:]):
    d=json.load(open(f'/home/claude/media/cap/v{n:02d}/v.json')); img=None; T=[]; k=0
    for bi,b in enumerate(d['beats']):
        parts=[]; ring=None
        for at,ops in b['groups']:
            for o in ops:
                if o[0]=='img': img=o[1]
                elif o[0]=='frames': img=o[1][-1]
                elif o[0]=='ring': ring=o[1]
                elif o[0]=='click': pass
            parts.append((img,ring))
        if not parts: parts=[(img,None)]
        if b['kind']=='card': parts=parts[-1:]
        seen=[]
        for p in parts:
            if p not in seen: seen.append(p)
        for j,(f,r) in enumerate(seen):
            i=cv2.imread(f); k0=i.shape[1]/1536; 
            if r and b['kind']!='card': cv2.rectangle(i,(int(r[0]*k0),int(r[1]*k0)),(int(r[2]*k0),int(r[3]*k0)),(60,255,60),8)
            i=cv2.resize(i,(640,360),interpolation=3); c=np.zeros((400,640,3),'uint8'); c[40:]=i
            t=b['text'] if j==0 else '  ...'
            for q,l in enumerate(textwrap.wrap(f'{bi+1}.{j+1} '+t,92)[:2]): cv2.putText(c,l,(4,15+q*17),0,.42,(255,255,255),1,cv2.LINE_AA)
            T.append(c)
    while len(T)%3: T.append(T[0]*0)
    R=[np.hstack(T[a:a+3]) for a in range(0,len(T),3)]
    for a in range(0,len(R),5): cv2.imwrite(f'/tmp/l/s{n:02d}_{a//5}.jpg',np.vstack(R[a:a+5]),[1,85]); print(f'/tmp/l/s{n:02d}_{a//5}.jpg')
