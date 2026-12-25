"""The sample city for video 11: run after `app.sh seed`, then `app.sh run`. Saves the starting point as s11p."""
from lib import *
import subprocess
sql('drop schema if exists auctrail_v2 cascade'); subprocess.run(['./snap.sh','load','demo'],check=True)
sql("update users set email='dana.ortiz@riverton.example' where role='admin'; update users set email='marcus.bell@riverton.example' where role='manager'")
org=sql("select id from organizations"); me=sql("select id from users where role='admin'")
sql("delete from memos; delete from item_events where action like 'Added to approval memo%'; delete from dispositions where item_id in(select id from items where tag in('IT-20302','PW-01351','PW-01318')); delete from item_events where action in('Closed','Shipped','Picked up') and item_id in(select id from items where tag in('IT-20302','PW-01351','PW-01318'))")
for tag,buyer,method,site,lot,price,fees,days in[('PW-01377','Dale Pruitt','auction','GovDeals','4402',6200,310,16),('PW-01318','Tri-County Salvage','sealed_bid','','',480,0,12),('IT-20302','Marcy Doyle','auction','GovDeals','1187',1240,155,6),('PW-01351','Lakeside Office Supply','auction','Public Surplus','1192',315,25,4),('PW-01350','Lakeside Office Supply','auction','Public Surplus','1193',440,35,4),('PW-01482','Harlan Farm Supply','auction','GovDeals','4471',18450,922.5,1)]:
    i=sql(f"select id from items where tag='{tag}'")
    sql(f"update items set status='closed',received_at=coalesce(received_at,now()-interval '{days+3} days') where id='{i}'")
    sql(f"insert into dispositions(org_id,item_id,method,disposed_on,recipient,auction_site,lot,sale_price,fees,fund,recorded_by,needs_pickup) values('{org}','{i}','{method}',(now() at time zone 'America/Chicago')::date-{days},'{buyer}','{site}','{lot}',{price},{fees},'General Fund','{me}',true)")
    # Their history, in order, so the item page reads like a real one.
    sql(f"delete from item_events where item_id='{i}'")
    who=sql(f"select coalesce(created_by,'{me}') from items where id='{i}'")
    for a,d,n,u in[('Submitted','',30,who),('Reviewed','Submitted → Pending',29,me),('Received','Checked in at surplus',days+3,me),(f"Closed: disposed by {'auction' if method=='auction' else 'sealed bid'}",f'{buyer} · net ${price-fees:,.2f}',days,me)]:
        sql(f"insert into item_events(org_id,item_id,user_id,action,detail,created_at) values('{org}','{i}','{u}','{a}','{d}',now()-interval '{n} days')")
    sql(f"update items set created_at=now()-interval '30 days' where id='{i}'")
subprocess.run(['./snap.sh','save','s11p'],check=True)
print(sql("select i.tag,i.status,d.recipient,d.disposed_on from dispositions d join items i on i.id=d.item_id where needs_pickup order by 4"))
