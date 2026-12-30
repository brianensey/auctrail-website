"""The website's front-page animation (2.92.1, Dec 30, 2026): one truck through all six stages. Silent, dark look, no words read out.
Run after seed.py: `python3 hero.py`, `python3 ren.py 99`, then `hero_web.sh`."""
import sys
from kit import *
DARK="try{localStorage.setItem('auctrail-theme','dark')}catch(e){}"
def dlg(v,s): return v.p.locator('dialog[open]').locator(s).first
def row(v,t): return v.p.locator('main tr',has_text=t).first
def hero(b):
    v=V(99,'hero',['Submitted','Pending','Approved','Disposal','Pickup','Sold/Closed'],b,None)
    def role(r): v.role(r); v.c.add_init_script(DARK); v.view=None
    bar=lambda:v.p.locator('main ol').first
    def quiet(): v.op('ring',None); v.cam(); v.show(.35)
    def stage(d=2.0):
        v.p.goto(B+'/assets/'+item('PW-01482')); v.settle(700); v.mute(d,(0,lambda:(quiet(),v.ring(bar()))))
    # 1 Submitted
    role('manager'); v.p.goto(B+'/intake'); v.settle(); fld(v,'Category *','select').select_option(label='Vehicles'); v.p.wait_for_timeout(200); fld(v,'Type (Optional)','select').select_option(label='Pickup truck'); v.p.wait_for_timeout(200)
    ser=v.p.locator('main label',has_text=re.compile('^VIN')).locator('input').first; met=fld(v,'Meter Reading','input'); v.chapter(0)
    v.mute(5.0,(0,lambda:(v.show(.3),v.cam([360,150,1100,620],0,1.45))),(.7,lambda:(v.type(ser,'1FT7W2B60EEA12345',per=2),met.focus(),v.settle(1500),v.show(.3))),(3.4,lambda:v.type(fld(v,'Asset Tag Number','input'),'PW-01482',per=1)))
    met.fill('142318'); fld(v,'Condition *','select').select_option(label='Fair'); fld(v,'Description','textarea').fill('6.2L V8, 4x4, 8 ft bed. Transmission slips when cold.'); fld(v,'Department *','select').select_option(label='Public Works'); fld(v,'Current Location *','select').select_option(label='City yard, bay 3'); fld(v,'Justification For Surplus','select').select_option(label='Superseded'); fld(v,'Acquisition Cost','input').fill('38900')
    v.p.locator('main input[type=file]').set_input_files([P('truck-front.jpg'),P('truck-bed.jpg'),P('truck-grille.jpg')]); v.settle(2600); v.p.evaluate('scrollTo(0,99999)'); v.settle(200)
    v.mute(2.4,(0,quiet),(.7,lambda:v.click(btn(v,'Submit Asset'),wait=3500)))
    stage()
    # 2 Pending: reviewed, then on a memo to the Approval Officer
    role('admin'); v.p.goto(B+'/memos'); v.settle(600)
    tick=lambda n:row(v,n).locator('input[type=checkbox]').first
    v.mute(3.2,(0,quiet),(.4,lambda:(v.click(tick('2014 Ford F-250'),wait=150),v.click(tick('Generac'),wait=150))),(2.0,lambda:v.click(btn(v,'Next',exact=True),wait=1600))); v.chapter(1)
    v.mute(2.0,(0,lambda:v.click(btn(v,'Create Approval Memo'),'nav',wait=2500)))
    open(ROOT+'mail.jsonl','w').close()
    v.mute(1.8,(0,lambda:v.click(btn(v,'Email For Signature'),wait=2600)))
    link=re.search(r'http://localhost:3200/sign/[^\s"]+',mails('Surplus declaration memo')['text'])[0]
    role(None); v.p.goto(link); v.settle(1200); v.mute(2.2,(0,quiet))
    v.p.locator('main label',has_text='Your Full Name').locator('input').fill('Grace Holloway'); v.p.locator('main input[type=checkbox]').first.click(); btn(v,'Email Me A Code').click(); v.settle(1500); code=re.search(r'\b(\d{6})\b',mails('code')['text'])[1]
    cb=v.p.locator('main label',has_text='6-digit code').locator('input').last; cb.evaluate("e=>e.scrollIntoView({block:'center'})"); v.settle(300)
    v.mute(3.2,(0,quiet),(.5,lambda:v.type(cb,code,per=1)),(1.9,lambda:v.click(btn(v,'Sign Memo'),wait=3500)))
    # 3 Approved
    role('admin'); v.chapter(2); stage(2.2)
    v.p.goto(B+'/received'); v.settle(500)
    v.mute(3.0,(0,quiet),(.4,lambda:v.click(row(v,'2014 Ford F-250').locator('input[type=checkbox]'),wait=150)),(1.5,lambda:v.click(btn(v,'Mark Selected Received'),wait=1800)))
    # 4 Disposal
    v.chapter(3); v.p.goto(B+'/'); v.settle(200); nav(v,'Disposal').click(); v.p.wait_for_timeout(600); v.settle(600); D=v.p.url
    v.mute(3.0,(0,quiet),(.5,lambda:v.click(row(v,'2014 Ford F-250').get_by_role('button',name='Select Method'),wait=600)),(1.8,lambda:v.click(v.p.locator('dialog').get_by_role('button',name='Auction',exact=True),wait=250)))
    dlg(v,'[name=where]').select_option(label='GovDeals'); dlg(v,'[name=lot]').fill('2240')
    v.mute(1.8,(0,lambda:v.show(.2)),(.3,lambda:v.click(dlg(v,'button[type=submit]'),wait=1300)))
    v.p.goto(D); v.settle(400); row(v,'2014 Ford F-250').locator('a',has_text='Record Sale').click(); v.p.wait_for_timeout(1200); v.settle(600)
    v.p.fill('[name=disposedOn]',sql("select (now() at time zone 'America/Chicago')::date")); v.p.fill('[name=recipient]','Tom Harlan')
    for i in range(v.p.locator('main input[type=checkbox]').count()): v.p.locator('main input[type=checkbox]').nth(i).check()
    v.p.locator('[name=salePrice]').evaluate("e=>e.scrollIntoView({block:'center'})"); v.settle(300)
    v.mute(3.6,(0,quiet),(.6,lambda:v.type('[name=salePrice]','18450',per=1)),(1.9,lambda:v.type('[name=fees]','922.50',per=1)))
    v.mute(1.6,(0,lambda:v.click(btn(v,'Save Disposition'),'nav',wait=1800)))
    # 5 Pickup
    v.chapter(4); v.p.goto(B+'/'); v.settle(200); nav(v,'Pickup').click(); v.p.wait_for_timeout(600); v.settle(600)
    v.mute(2.4,(0,quiet),(.8,lambda:v.click(row(v,'2014 Ford F-250').get_by_role('button',name='Released'),wait=600)))
    v.mute(2.0,(.4,lambda:v.click(dlg(v,'button[type=submit]'),wait=1400)))
    # 6 Sold/Closed
    v.chapter(5); stage(2.0); v.p.evaluate('scrollTo(0,0)')
    v.mute(3.4,(0,lambda:v.ring(v.p.locator('main .card,main section',has_text='18,450').last)))
    v.save(); d=json.load(open(v.dir+'v.json')); d['hero']=True; json.dump(d,open(v.dir+'v.json','w'))
if __name__=='__main__':
    sql('drop schema if exists auctrail_v2 cascade'); subprocess.run(['./snap.sh','load','s3'],check=True); sql("delete from sessions"); sessions()
    sql("insert into memo_email_settings(org_id,recipients) select id,'{grace.holloway@riverton.example}' from organizations on conflict (org_id) do update set recipients=excluded.recipients")
    with sync_playwright() as p: hero(p.chromium.launch())
