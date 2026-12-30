"""The sample city for the videos (v2 2.92.1). Run after `app.sh seed`, `snap.sh save demo` and `app.sh run`.
Saves s3 (the city, with the truck not added yet) and setup (a brand-new organization)."""
from lib import *
import subprocess,secrets
sh=lambda *a:subprocess.run(['./snap.sh',*a],check=True)
q=lambda s:s.replace("'","''")
def ago(d,h=10,m=0): return f"((date_trunc('day',now() at time zone 'America/Chicago')-interval '{d} days'+interval '{h} hours {m} minutes') at time zone 'America/Chicago')"
MEMO=['FD-00412','PD-07088','PD-07104','PD-07120','PW-01377','PK-00915','IT-20331','PW-01290']
# tag: (days ago submitted, reviewed, approved on the memo or None, received or None)
WHEN={'FD-00412':(44,40,34,30),'PD-07088':(43,40,34,29),'PD-07104':(43,40,34,29),'PD-07120':(42,40,34,None),'PW-01377':(41,40,34,28),'PK-00915':(41,40,34,27),'IT-20331':(41,40,34,21),'PW-01290':(41,40,34,26),
 'PK-00902':(38,36,None,31),'IT-20288':(37,36,None,30),'PK-00940':(33,30,None,29),'IT-20360':(20,17,None,9),'PW-01299':(12,8,None,None),'FD-00433':(11,8,None,None),'FD-00440':(10,8,None,None),
 'IT-20302':(52,50,None,46),'PW-01351':(39,36,None,28),'PW-01318':(39,36,None,28),'PD-07131':(36,34,None,27),'IT-20210':(51,50,None,46)}
# tag: method, recipient, site, lot, price, fees, notes, days ago sold, pickup
SOLD={'FD-00412':('auction','Cedar County Fire District','GovDeals','2207',38500,1925,'',19,('buyer','Chief Ray Colton','','ID checked, bill of sale signed, title and keys handed over',15)),
 'PD-07088':('auction','Metro Auto Parts','GovDeals','2209',2150,161.25,'',13,('buyer','Luis Ortega','','Bill of sale signed, title handed over',9)),
 'PW-01377':('auction','Dale Pruitt','GovDeals','2211',6200,310,'',16,None),
 'PW-01290':('auction','Halvorsen Excavating','GovDeals','2215',21750,1087.5,'',8,None),
 'IT-20302':('auction','Marcy Doyle','GovDeals','1187',1240,155,'Sold as one lot of 8.',33,('shipping','FedEx Ground','771204558190','Two boxes. The purchaser paid for shipping.',29)),
 'PW-01351':('auction','Lakeside Office Supply','Public Surplus','1192',315,25,'',5,None),
 'PD-07131':('auction','Lakeside Office Supply','Public Surplus','1194',140,10,'',5,None),
 'PW-01318':('sealed_bid','Tri-County Salvage','','',480,0,'Highest of 3 bids.',12,None),
 'IT-20210':('destroy','SecureShred Inc.','','',0,0,'Certificate of destruction on file.',40,None)}
PLAN={'PK-00902':('auction','GovDeals','2214',24),'PD-07104':('auction','GovDeals','2231',10),'PK-00915':('auction','GovDeals','2232',10),'IT-20288':('transfer','Riverton Public Library','',22)}
# Earlier in the year, so Closed and Reports have a full year in them: tag, name, category, department, quantity, cost, method, recipient, site, lot, price, fees, days ago
OLD=[('PW-01204','2008 Chevrolet Silverado 2500HD','Vehicles','Public Works',1,26800,'auction','Benton Hauling','GovDeals','1034',5400,270,312),
 ('PK-00811','Kubota ZD331 zero-turn mower','Grounds equipment','Parks',1,14200,'auction','Green Acre Lawn Care','GovDeals','1041',3150,157.5,288),
 ('PD-06980','2013 Ford Police Interceptor sedan','Vehicles','Police',1,26100,'auction','Metro Auto Parts','GovDeals','1066',2475,185.63,251),
 ('IT-19940','Dell PowerEdge R720 servers','Computers & IT','Information Technology',4,31600,'recycle','Plains E-Recycling','','',220,0,230),
 ('FD-00391','Station 1 dining tables and chairs','Furniture','Fire',1,2300,'donation','Riverton Community Kitchen','','',0,0,198),
 ('PW-01233','Ingersoll Rand 185 air compressor','Heavy equipment','Public Works',1,17900,'auction','Halvorsen Excavating','GovDeals','1102',4900,245,164),
 ('PK-00842','Park picnic tables, steel','Furniture','Parks',12,7800,'sealed_bid','Lakeview RV Resort','','',960,0,143),
 ('PW-01247','2007 Ford E-350 cargo van','Vehicles','Public Works',1,23400,'auction','Marcy Doyle','GovDeals','1129',3820,191,109),
 ('PD-07012','Mobile data terminals','Computers & IT','Police',9,38200,'transfer','Riverton County Sheriff','','',0,0,86),
 ('FD-00405','Honda EB5000 generators','Heavy equipment','Fire',2,6400,'auction','Tom Weller','Public Surplus','1171',1385,83.1,61)]
def main():
    sql('drop schema if exists auctrail_v2 cascade'); sh('load','demo')
    sql("delete from memos; delete from items where tag='PW-01482'; delete from dispositions; delete from item_events")
    sql("update users set email='dana.ortiz@riverton.example',email_alerts=true where role='admin'; update users set email='marcus.bell@riverton.example',email_alerts=true where role='manager'")
    sql("update memo_templates set letterhead='City of Riverton\nFinance Department\n100 Main Street, Riverton',from_title='Surplus Coordinator'")
    sql("update items set status='submitted',direct_approval=null,received_at=null,checkin_skip='',plan_method='',plan_where='',plan_lot='',plan_at=null; update items set purchase_cost=8900 where tag='PW-01350'")
    sql("update items set ticket='26-000'||(40+right(ticket,2)::int); update ticket_counters set last=70")
    org=sql('select id from organizations'); ids=sessions(); me=ids['admin']
    sql(f"update items set status='approved' where tag in({','.join(repr(t) for t in MEMO)})")
    # The city's first memo of the year goes through the real pages, so its PDF and record are real.
    with sync_playwright() as p:
        b=p.chromium.launch(); g=ctx(b,'admin').new_page(); g.goto(B+'/memos'); g.get_by_role('button',name='Create Approval Memo').click(); g.wait_for_url('**/memos/*-*'); g.wait_for_timeout(800)
        for x in g.locator('input[name=approve]').all(): x.check()
        g.fill('[name=approvedBy]','Grace Holloway, City Manager'); g.get_by_role('button',name='Record Determination').click(); g.wait_for_timeout(2500); b.close()
    print(sql("select number,status,meeting_note from memos"))
    sql(f"update memos set created_at={ago(39,9,20)},decided_at={ago(34,14,5)},meeting_note='Grace Holloway, City Manager, '||to_char({ago(34,14,5)} at time zone 'America/Chicago','Mon FMDD, YYYY, FMHH12:MI AM'); delete from item_events")
    ev=lambda i,who,a,d,at:sql(f"insert into item_events(org_id,item_id,user_id,action,detail,created_at) values('{org}','{i}',{who},'{q(a)}','{q(d)}',{at})")
    who=lambda i:f"(select created_by from items where id='{i}')"
    for n,(tag,i) in enumerate(x.split('|') for x in sql("select tag,id from items order by ticket").splitlines()):
        s,r,a,rc=WHEN.get(tag,(9-n%7,None,None,None)); m=(n*7)%50; h=8+n%7
        sql(f"update items set created_at={ago(s,h,m)},updated_at={ago(s,h,m)},stage_since={ago(s,h,m)} where id='{i}'"); ev(i,who(i),'Submitted','',ago(s,h,m))
        if r is None: continue
        stamp=sql(f"select 'Dana Ortiz (Surplus Manager), '||to_char({ago(r,15,m)} at time zone 'America/Chicago','Mon FMDD, YYYY, FMHH12:MI AM')")
        if a: ev(i,f"'{me}'",'Reviewed',"Submitted → Pending. It needs the Approval Officer's approval on a memo.",ago(r,15,m)); ev(i,f"'{me}'",'Added to approval memo 2026-01','',ago(39,9,20)); ev(i,f"'{me}'",'Approved for surplus','Memo 2026-01 · Grace Holloway, City Manager',ago(a,14,5))
        else: sql(f"update items set direct_approval='{stamp}' where id='{i}'"); ev(i,f"'{me}'",'Reviewed and approved for surplus (no memo needed)',stamp,ago(r,15,m))
        last=ago(a or r,14,5); st='listed'
        if tag=='PK-00940': why='Too large to move. To be released to the purchaser at the Parks yard.'; st='received'; last=ago(rc,11,m); sql(f"update items set checkin_skip='{why}' where id='{i}'"); ev(i,f"'{me}'",'Not Receiving','Dispose in place: '+why,last)
        elif rc: st='received'; last=ago(rc,11,m); sql(f"update items set received_at={last} where id='{i}'"); ev(i,f"'{me}'",'Received','Received at the surplus facility',last)
        if tag in PLAN: me_,w,l,d=PLAN[tag]; last=ago(d,13,m); sql(f"update items set plan_method='{me_}',plan_where='{w}',plan_lot='{l}',plan_at={last} where id='{i}'"); ev(i,f"'{me}'",'Disposal method selected',' · '.join(x for x in({'auction':'Auction','transfer':'Transfer'}[me_],w,f'lot {l}' if l else '') if x),last)
        if tag in SOLD: st='closed'; last=sell(org,me,i,SOLD[tag],m,ev)
        sql(f"update items set status='{st}' where id='{i}'"); sql(f"update items set updated_at={last},stage_since={last} where id='{i}'")
    for n,(tag,name,cat,dep,qty,cost,meth,rec,site,lot,pr,fee,d) in enumerate(OLD):
        i=sql(f"insert into items(org_id,tag,ticket,name,category,quantity,condition,department,location,purchase_cost,reason,status,created_by,created_at) values('{org}','{tag}','26-000{n*4+3:02d}','{q(name)}','{q(cat)}',{qty},'fair','{dep}','City yard, bay 1',{cost},'Superseded','submitted','{me}',{ago(d+30)}) returning id").split('\n')[0]
        ev(i,f"'{me}'",'Submitted','',ago(d+30)); ev(i,f"'{me}'",'Approved for surplus','Approved before the current memos',ago(d+20)); ev(i,f"'{me}'",'Received','Received at the surplus facility',ago(d+14))
        last=sell(org,me,i,(meth,rec,site,lot,pr,fee,'',d,('buyer','','','',max(0,d-4)) if meth in('auction','sealed_bid') or pr else None),0,ev); sql(f"update items set status='closed',received_at={ago(d+14)},updated_at={last},stage_since={last} where id='{i}'")
    print(sql("select status,count(*) from items group by 1"))
    sql("update organizations set required_fields='{purchaseCost}'"); sql('delete from alert_queue; delete from sessions'); sh('save','s3')
    sql("truncate organizations cascade")
    with sync_playwright() as p:
        b=p.chromium.launch(); g=ctx(b).new_page(); g.goto(B+'/setup'); g.fill('[name=orgName]','City of Riverton'); g.fill('[name=name]','Dana Ortiz'); g.fill('[name=email]','dana.ortiz@riverton.example'); g.fill('[name=password]',secrets.token_urlsafe(14))
        g.locator('form button[type=submit]').click(); g.wait_for_url('**/welcome*'); sh('save','setup'); print('setup saved')
def sell(org,me,i,s,m,ev):
    meth,rec,site,lot,pr,fee,notes,d,pk=s; at=ago(d,14,m); sale=meth in('auction','sealed_bid') or pr>0
    P=lambda k:f"'{q(pk[k])}'" if pk else "''"
    sql(f"""insert into dispositions(org_id,item_id,method,disposed_on,recipient,auction_site,lot,sale_price,fees,fund,notes,recorded_by,created_at,needs_pickup,picked_up_on,pickup_way,pickup_by,pickup_tracking,pickup_notes,pickup_recorded_by)
     values('{org}','{i}','{meth}',(now() at time zone 'America/Chicago')::date-{d},'{q(rec)}','{site}','{lot}',{pr},{fee},{"'General Fund'" if pr else "''"},'{q(notes)}','{me}',{at},{str(sale).lower()},{f"(now() at time zone 'America/Chicago')::date-{pk[4]}" if pk else 'null'},{P(0)},{P(1)},{P(2)},{P(3)},{f"'{me}'" if pk else 'null'})""")
    lab={'auction':'auction','sealed_bid':'sealed bid','destroy':'destruction','recycle':'recycling','donation':'donation','transfer':'transfer'}[meth]
    ev(i,f"'{me}'",f'Disposition recorded: {lab}',f'{rec} · net ${pr-fee:,.2f}',at)
    if pk: at=ago(pk[4],10,m); w={'buyer':'Released To Purchaser','shipping':'Released To Carrier'}[pk[0]]; ev(i,f"'{me}'",'Shipped' if pk[0]=='shipping' else 'Released',' · '.join(x for x in(w,pk[1],f'tracking {pk[2]}' if pk[2] else '',pk[3]) if x),at)
    return at
main()
