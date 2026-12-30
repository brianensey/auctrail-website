import sys,subprocess,os
from playwright.sync_api import sync_playwright
def go(a,b,out):
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport={'width':1920,'height':1080},device_scale_factor=2); g.on('pageerror',lambda e:print('ERR',e)); g.goto('file:///home/claude/media/ad/scene4.html'); g.evaluate('pre()')
        if out=='look':
            for t in a: g.evaluate(f'draw({t})'); g.wait_for_timeout(150); g.screenshot(path=f'/tmp/c/q{t:05.2f}.jpg',type='jpeg',quality=90)
            return
        x=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-color_range','tv','-vf','scale=out_range=tv',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): g.evaluate(f'new Promise(r=>{{draw({f/30});requestAnimationFrame(()=>requestAnimationFrame(r))}})'); x.stdin.write(g.screenshot(type='jpeg',quality=95))
        x.stdin.close(); assert x.wait()==0; os.rename(out+'.tmp.mp4',out)
if sys.argv[1]=='look': go([float(x) for x in sys.argv[2:]],0,'look')
else: go(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
