"""The website's app pictures (new-site/img/*.jpg), dark look. Run after seed.py: python3 web_shots.py OUTDIR
Walks one truck from Intake to Closed on the private copy and takes a picture of each page on the way."""
import sys,re,json,time,os,io,subprocess
from lib import *
from PIL import Image
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True); T='/home/claude/media/three/'; M='/home/claude/media/mail.jsonl'
DARK="try{localStorage.setItem('auctrail-theme','dark')}catch(e){}"
def mails(sub):
    for _ in range(50):
        L=[m for m in map(json.loads,open(M)) if re.search(sub,m['subject'])] if os.path.exists(M) else []
        if L: return L[-1]
        time.sleep(.5)
    raise SystemExit('no mail '+sub)
subprocess.run(['./snap.sh','load','s3'],check=True) if not sql('drop schema if exists auctrail_v2 cascade') else 0
sql('delete from sessions'); sessions()
sql("insert into memo_email_settings(org_id,recipients) select id,'{grace.holloway@riverton.example}' from organizations on conflict (org_id) do update set recipients=excluded.recipients")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    def who(r):
        c=ctx(b,r,1440,900,2); c.add_init_script(DARK); g=c.new_page(); g.set_default_timeout(9000)
        g.route('**/api/vin*',lambda r:r.fulfill(json={'found':{'year':'2014','make':'Ford','model':'F-250','warning':None}})); return g
    def ready(g,ms=500): g.wait_for_load_state('networkidle'); g.wait_for_timeout(ms)
    def go(g,u): g.goto(B+u if u[0]=='/' else u); ready(g)
    def snap(g,n,top=0):
        g.evaluate(f'scrollTo(0,{top}); document.activeElement&&document.activeElement.blur()'); g.wait_for_timeout(250)
        Image.open(io.BytesIO(g.screenshot(animations='disabled'))).convert('RGB').resize((2160,1350),Image.LANCZOS).save(f'{OUT}/{n}.jpg',quality=80,optimize=True,progressive=True); print(n,flush=True)
    fld=lambda g,t,k='input,select,textarea':g.locator('main label',has_text=t).locator(k).first
    row=lambda g,t:g.locator('main tr',has_text=t).first
    btn=lambda g,n,**k:g.get_by_role('button',name=n,**k).first
    item=lambda t:sql(f"select id from items where tag='{t}'")
    m=who('manager'); go(m,'/intake'); fld(m,'Category *','select').select_option(label='Vehicles'); m.wait_for_timeout(200); fld(m,'Type (Optional)','select').select_option(label='Pickup truck'); m.wait_for_timeout(200)
    m.locator('main label',has_text=re.compile('^VIN')).locator('input').first.fill('1FT7W2B60EEA12345'); fld(m,'Meter Reading','input').focus(); ready(m,1500)
    fld(m,'Asset Tag Number','input').fill('PW-01482'); fld(m,'Meter Reading','input').fill('142318'); fld(m,'Condition *','select').select_option(label='Fair'); fld(m,'Description','textarea').fill('6.2L V8, 4x4, 8 ft bed. Transmission slips when cold.')
    snap(m,'intake')
    fld(m,'Department *','select').select_option(label='Public Works'); fld(m,'Current Location *','select').select_option(label='City yard, bay 3'); fld(m,'Justification For Surplus','select').select_option(label='Superseded'); fld(m,'Acquisition Cost','input').fill('38900')
    m.locator('main input[type=file]').set_input_files([T+'truck-front.jpg',T+'truck-bed.jpg',T+'truck-grille.jpg']); ready(m,2600); btn(m,'Submit Asset').click(); ready(m,3500)
    g=who('admin'); go(g,'/memos')
    for n in ('2014 Ford F-250','Generac'): row(g,n).locator('input[type=checkbox]').first.click()
    btn(g,'Next',exact=True).click(); ready(g,1500); snap(g,'approvals')
    btn(g,'Create Approval Memo').click(); g.wait_for_url('**/memos/*-*'); ready(g,1500); open(M,'w').close(); btn(g,'Email For Signature').click(); ready(g,2600)
    link=re.search(r'http://localhost:3200/sign/[^\s"]+',mails('Surplus declaration memo')['text'])[0]
    go(g,'/'); snap(g,'dashboard')
    s=who(None); go(s,link); ready(s,900); snap(s,'sign')
    s.locator('main label',has_text='Your Full Name').locator('input').fill('Grace Holloway'); s.locator('main input[type=checkbox]').first.click(); btn(s,'Email Me A Code').click(); ready(s,1500); code=re.search(r'\b(\d{6})\b',mails('code')['text'])[1]
    s.locator('main label',has_text='6-digit code').locator('input').last.fill(code); btn(s,'Sign Memo').click(); ready(s,3500)
    go(g,'/assets'); snap(g,'assets')
    go(g,'/received'); row(g,'2014 Ford F-250').locator('input[type=checkbox]').click(); snap(g,'received'); btn(g,'Mark Selected Received').click(); ready(g,1800)
    go(g,'/disposal'); row(g,'2014 Ford F-250').get_by_role('button',name='Select Method').click(); g.wait_for_timeout(600); d=g.locator('dialog[open]'); d.get_by_role('button',name='Auction',exact=True).click(); d.locator('[name=where]').select_option(label='GovDeals'); d.locator('[name=lot]').fill('2240'); d.locator('button[type=submit]').click(); ready(g,1500)
    go(g,'/disposal'); snap(g,'disposal'); row(g,'2014 Ford F-250').locator('a',has_text='Record Sale').click(); ready(g,1500)
    g.fill('[name=disposedOn]',sql("select (now() at time zone 'America/Chicago')::date")); g.fill('[name=recipient]','Tom Harlan')
    for i in range(g.locator('main input[type=checkbox]').count()): g.locator('main input[type=checkbox]').nth(i).check()
    g.fill('[name=salePrice]','18450'); g.fill('[name=fees]','922.50'); btn(g,'Save Disposition').click(); ready(g,3000)
    go(g,'/pickup'); snap(g,'pickup'); row(g,'2014 Ford F-250').get_by_role('button',name='Released').click(); g.wait_for_timeout(700); g.locator('dialog[open] button[type=submit]').first.click(); ready(g,1800)
    go(g,'/assets/'+item('PW-01482')); snap(g,'item'); go(g,'/dispositions'); snap(g,'dispositions')
    go(g,'/reports'); print([o for o in g.locator('main select').all_inner_texts()][:3]); snap(g,'reports'); print(g.url)
    b.close()
