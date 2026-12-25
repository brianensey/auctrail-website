import sys; from scripts2 import *
def hero(b):
    v=V(99,'hero',['Submitted','Pending','Approved','Received','Sold'],b,'manager'); p=lambda t:v.p.locator('main ol,main .stage-track').first
    # 1 Submitted: the form is nearly filled before the first picture
    v.p.goto(B+'/intake'); v.settle(); fld(v,'Category *','select').select_option(label='Vehicles'); v.p.wait_for_timeout(200); fld(v,'Type (optional)','select').select_option(label='Pickup truck'); v.p.wait_for_timeout(200)
    v.chapter(0)
    v.mute(5.2,(0,lambda:(v.show(.3),v.cam([360,190,1100,640],0,1.45))),(.7,lambda:(v.type('main [name=serial]','1FT7W2B60EEA12345',per=2),v.p.locator('main [name=meter]').focus(),v.settle(1500),v.show(.3))),(3.6,lambda:v.type(fld(v,'Asset tag number','input'),'PW-01482',per=1)))
    v.p.fill('[name=meter]','142318'); fld(v,'Condition *','select').select_option(label='Fair'); fld(v,'Description','textarea').fill('6.2L V8, 4x4, 8 ft bed. Transmission slips when cold.'); fld(v,'Department *','select').select_option(label='Public Works'); fld(v,'Current location *','select').select_option(label='City yard, bay 3'); fld(v,'Why is it surplus?','select').select_option(label='Replaced'); fld(v,'Original cost','input').fill('38900')
    v.p.locator('main input[type=file]').set_input_files([P('truck1.jpg'),P('truck2.jpg')]); v.settle(2600)
    v.mute(2.4,(0,lambda:(v.cam(),v.p.evaluate('scrollTo(0,99999)'),v.settle(200),v.show(.35))),(.7,lambda:v.click(btn(v,'Submit item'),wait=3500)))
    v.p.goto(B+'/assets/'+item('PW-01482')); v.settle(700)
    v.mute(2.0,(0,lambda:(v.show(.35),v.ring(p(0)))))
    v.role('admin'); v.p.goto(B+'/assets/'+item('PW-01482')); v.settle(700); 
    v.mute(1.2,(0,lambda:(v.op('ring',None),v.show(.01),)),(.3,lambda:v.click(btn(v,'Mark reviewed'),wait=1500))); v.chapter(1)
    v.mute(1.8,(0,lambda:v.ring(p(0))))
    # memo, off camera, then the officer's page
    v.p.goto(B+'/memos/new'); v.settle()
    for n in('2014 Ford F-250','Generac'): v.p.locator('main tr',has_text=n).locator('input[type=checkbox]').first.click()
    v.p.get_by_role('button',name='Create memo').click(); v.p.wait_for_url(re.compile('/memos/[0-9a-f]')); v.settle(2000); btn(v,'Email Sign').click(); v.p.wait_for_timeout(600); open(ROOT+'mail.jsonl','w').close(); btn(v,'Send link and PDF').click(); v.settle(2500)
    m=mails('Surplus declaration memo'); link=re.search(r'http://localhost:3200/sign/[^\s"]+',m['text'])[0]
    v.role(None,color_scheme='dark'); v.p.goto(link); v.settle(1200)
    v.mute(2.2,(0,lambda:(v.op('ring',None),v.cam(),v.show(.35),v.cam([330,110,1206,600],0,1.35))))
    nm=v.p.locator('main label',has_text='Your full name').locator('input'); nm.fill('Grace Holloway'); v.p.locator('main input[type=checkbox]').first.click(); v.p.locator('main button',has_text=re.compile('code',re.I)).first.click(); v.settle(1500); c=mails('code'); code=re.search(r'\b(\d{6})\b',c['text'])[1]
    v.p.evaluate('scrollTo(0,99999)'); v.settle(300)
    v.mute(3.0,(0,lambda:(v.show(.35),v.cam([330,330,1206,820],0,1.35))),(.5,lambda:v.type(v.p.locator('main label',has_text=re.compile('code',re.I)).locator('input').last,code,per=1)),(1.9,lambda:v.click(v.p.locator('main button',has_text=re.compile('^\\s*Sign',re.I)).last,wait=3500)))
    v.role('admin'); v.p.goto(B+'/assets/'+item('PW-01482')); v.settle(700); v.chapter(2)
    v.mute(2.2,(0,lambda:(v.op('ring',None),v.cam(),v.show(.35),v.ring(p(0)))))
    v.p.goto(B+'/received'); v.settle(500)
    v.mute(3.2,(0,lambda:(v.op('ring',None),v.show(.35))),(.4,lambda:v.click(v.p.locator('main input[aria-label="Check in 2014 Ford F-250"]'),wait=200)),(1.5,lambda:v.click(btn(v,'Check in ticked items'),wait=1800))); v.chapter(3)
    v.p.goto(B+'/assets/'+item('PW-01482')); v.settle(700)
    v.mute(1.8,(0,lambda:(v.show(.35),v.ring(p(0)))))
    v.p.goto(B+'/assets/'+item('PW-01482')+'/dispose'); v.settle(500); v.p.fill('[name=disposedOn]','2026-12-24'); v.p.select_option('[name=auctionSite]',label='GovDeals'); v.p.fill('[name=recipient]','Harlan Farm Supply'); v.p.fill('[name=lot]','4471')
    for i in range(v.p.locator('main input[type=checkbox]').count()): v.p.locator('main input[type=checkbox]').nth(i).click()
    v.p.evaluate('scrollTo(0,0)'); v.settle(300)
    v.mute(3.6,(0,lambda:(v.op('ring',None),v.cam(),v.show(.35),v.cam([350,170,1150,700],0,1.35))),(.7,lambda:v.type('[name=salePrice]','18450',per=1)),(2.0,lambda:v.type('[name=fees]','922.50',per=1)))
    v.p.evaluate('scrollTo(0,99999)'); v.settle(200)
    v.mute(1.4,(0,lambda:(v.cam(),v.show(.3))),(.4,lambda:v.click(btn(v,'Close item',exact=True),'nav',wait=1800))); v.chapter(4)
    v.p.evaluate('scrollTo(0,0)'); v.settle(300)
    v.mute(4.2,(0,lambda:(v.show(.2),v.ring(p(0)))),(1.8,lambda:v.ring(v.p.locator('main .card,main section',has_text='18,450').last)))
    v.save(); d=json.load(open(v.dir+'v.json')); d['hero']=True; json.dump(d,open(v.dir+'v.json','w'))
if __name__=='__main__':
    subprocess.run(['./snap.sh','load','s4'],check=True); sql("delete from sessions")
    for r in('admin','manager'): sql(f"insert into sessions(token_hash,user_id,expires_at) select '{hashlib.sha256((r+'x'*30).encode()).hexdigest()}',id,now()+interval '9 day' from users where role='{r}' order by created_at limit 1")
    with sync_playwright() as p: hero(p.chromium.launch())
