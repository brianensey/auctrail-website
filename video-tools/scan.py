from scripts2 import *
with sync_playwright() as p:
    b2=p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/home/claude/media/cap/tag.mjpeg'])
    c=ctx(b2,'admin',1180,820,1.4,permissions=['camera']); g=c.new_page(); cd=c.new_cdp_session(g); cd.send('Emulation.setEmulatedMedia',{'features':[{'name':'display-mode','value':'standalone'}]})
    c.add_init_script("Object.defineProperty(navigator,'standalone',{value:true}); CanvasRenderingContext2D.prototype.getImageData=function(x,y,w,h){return new ImageData(Math.max(1,w),Math.max(1,h))}; delete window.BarcodeDetector")
    g.goto(B+'/scan'); g.wait_for_timeout(2500); print(g.url,g.locator('nav[aria-label=Main] a',has_text='Scan').bounding_box()); g.screenshot(path=ROOT+'cap/st_scan.jpg',type='jpeg',quality=80)
