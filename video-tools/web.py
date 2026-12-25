"""Pictures for auctrail.com, from the private copy with the videos' sample city."""
from scripts2 import *
OUT='/home/claude/auctrail-website/new-site/img/'
def shot(g,name,**k): g.wait_for_timeout(500); g.screenshot(path=OUT+name+'.jpg',type='jpeg',quality=86,**k); print(name)
def load(s):
    subprocess.run(['./snap.sh','load',s],check=True); sql("delete from sessions")
    for r in('admin','manager'): sql(f"insert into sessions(token_hash,user_id,expires_at) select '{hashlib.sha256((r+'x'*30).encode()).hexdigest()}',id,now()+interval '9 day' from users where role='{r}' order by created_at limit 1")
with sync_playwright() as p:
    b=p.chromium.launch()
    def pg(r,**k): 
        c=ctx(b,r,1440,900,1,**k); c.route('**/api/vin*',lambda r:r.fulfill(json={'found':{'year':'2014','make':'Ford','model':'F-250','warning':None}})); return c.new_page()
    # after the truck went on a memo, before it was signed
    load('s6'); g=pg('admin')
    g.goto(B+'/'); shot(g,'dashboard'); g.goto(B+'/assets'); shot(g,'assets'); g.goto(B+'/memos'); shot(g,'approvals')
    open(ROOT+'mail.jsonl','w').close(); m=sql("select id from memos limit 1"); g.goto(B+'/memos/'+m); g.get_by_role('button',name='Email Sign').click(); g.wait_for_timeout(700)
    g.locator('main button:visible',has_text=re.compile('Send link',re.I)).first.click(); g.wait_for_timeout(2500)
    l=re.search(r'http://localhost:3200/sign/[^\s"]+',mails('Surplus declaration memo')['text'])[0]; s=ctx(b,None,1440,900,1,color_scheme='dark').new_page(); s.goto(l); s.wait_for_timeout(1500); shot(s,'sign')
    g=pg('manager'); g.goto(B+'/intake'); g.wait_for_timeout(400)
    class F: p=g
    fld(F,'Category *','select').select_option(label='Vehicles'); g.wait_for_timeout(200); fld(F,'Type (optional)','select').select_option(label='Pickup truck'); g.locator('[name=serial]').press_sequentially('1FT7W2B60EEA12345'); g.wait_for_timeout(1500)
    g.fill('[name=meter]','142318'); fld(F,'Asset tag number','input').fill('PW-01482'); fld(F,'Condition *','select').select_option(label='Fair'); fld(F,'Description','textarea').fill('6.2L V8, 4x4, 8 ft bed. Transmission slips when cold.'); g.evaluate('document.activeElement.blur(),scrollTo(0,0)'); shot(g,'intake')
    # after the memo was signed, before anything came in
    load('s7'); g=pg('admin'); g.goto(B+'/received'); shot(g,'received')
    # after the truck was sold
    load('s9'); g=pg('admin'); g.goto(B+'/dispositions'); shot(g,'dispositions'); g.goto(B+'/reports'); shot(g,'reports'); g.goto(B+'/assets/'+item('PW-01482')); shot(g,'item')
    # Auctrail in Safari on an iPad, for the /ipad/ steps
    c=ctx(b,'admin',1180,760,1.4); g=c.new_page(); g.goto(B+'/'); g.wait_for_timeout(500); g.screenshot(path=ROOT+'cap/st_home.jpg',type='jpeg',quality=80)
    b2=p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream','--use-file-for-fake-video-capture=/home/claude/media/cap/tag.mjpeg'])
    c=ctx(b2,'admin',1180,820,1.4,permissions=['camera']); g=c.new_page(); cd=c.new_cdp_session(g); cd.send('Emulation.setEmulatedMedia',{'features':[{'name':'display-mode','value':'standalone'}]}); c.route('**/a/**',lambda r:r.abort()); c.route('**/api/**find**',lambda r:r.abort())
    g.goto(B+'/scan'); g.wait_for_timeout(1500); print(g.url,g.locator('nav[aria-label=Main] a').all_inner_texts()); g.screenshot(path=ROOT+'cap/st_scan.jpg',type='jpeg',quality=80)
