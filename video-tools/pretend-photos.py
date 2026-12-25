import subprocess,time,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image,ImageFilter
import numpy as np
s=subprocess.Popen(['python3','-m','http.server','8199'],stdout=-3,stderr=-3); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1600,'height':1200}); g.on('console',lambda m:print(m.text[:200])); g.on('pageerror',lambda e:print('ERR',e))
    g.goto('http://localhost:8199/index.html'); g.wait_for_function('window.ready')
    for n,a in dict(truck1="'truck',[6.6,2.1,6.4],[.1,.95,0]",truck2="'truck',[-7.0,2.6,5.4],[-.2,.95,0]",gen1="'generator',[4.6,2.3,5.6],[.4,1.05,0]",gen2="'generator',[-4.2,1.9,5.0],[0,1.15,0]",sw1="'switches',[3.2,3.4,7.2],[0,1.1,0]").items():
        g.evaluate(f'go({a})'); d=g.evaluate("document.querySelector('canvas').toDataURL('image/png')"); im=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB')
        x=np.asarray(im.filter(ImageFilter.GaussianBlur(.8))).astype(float); x+=np.random.default_rng(3).normal(0,4,x.shape[:2])[...,None]; yy,xx=np.mgrid[-1:1:1200j,-1:1:1600j]; x*=(1-.22*(xx**2+yy**2)/1.4)[...,None]
        Image.fromarray(x.clip(0,255).astype('uint8')).save(f'{n}.jpg',quality=90)
s.kill()
