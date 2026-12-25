from lib import *
import subprocess,secrets
T='/home/claude/media/three/'; C='/home/claude/auctrail-ipad/check/pics/'
sh=lambda *a:subprocess.run(['./snap.sh',*a],check=True)
sh('load','demo')
sql("delete from memos; delete from items where tag='PW-01482'; update users set email_alerts=true; update items set status='approved' where status='approved'")
sql("update users set email='dana.ortiz@riverton.example' where role='admin'; update users set email='marcus.bell@riverton.example' where role='manager'")
sql("delete from item_events where action like 'Added to approval memo%'")
ids=sessions()
with sync_playwright() as p:
    b=p.chromium.launch(); g=ctx(b,'admin').new_page()
    for tag,f in {'PW-01311':['gen1.jpg','gen2.jpg'],'IT-20345':['sw1.jpg']}.items():
        g.goto(B+'/assets/'+sql(f"select id from items where tag='{tag}'")); g.locator('input[type=file]').set_input_files([T+x for x in f]); g.wait_for_timeout(2500)
    was=sql("select status from items where tag='PW-01351'"); sql("update items set status='received' where tag='PW-01351'")
    g.goto(B+'/assets/'+sql("select id from items where tag='PW-01351'")); g.locator('input[type=file]').set_input_files([C+'cab1.jpg',C+'cab2.jpg']); g.wait_for_timeout(2500); sql(f"update items set status='{was}' where tag='PW-01351'")
    print(sql("select i.tag,count(*) from photos p join items i on i.id=p.item_id group by 1")); 
    g.screenshot(path='sv/item.png')
    sh('save','story')
    sql("truncate organizations cascade"); 
    c=ctx(b); g=c.new_page(); g.goto(B+'/setup'); g.fill('[name=orgName]','City of Riverton'); g.fill('[name=name]','Dana Ortiz'); g.fill('[name=email]','dana.ortiz@riverton.example'); g.fill('[name=password]',secrets.token_urlsafe(14))
    g.locator('form button[type=submit]').click(); g.wait_for_url('**/welcome*'); print(g.url,sql("select count(*) from departments"),sql("select string_agg(name,', ') from departments"))
    import hashlib; sql(f"insert into sessions(token_hash,user_id,expires_at) select '{hashlib.sha256(('admin'+'x'*30).encode()).hexdigest()}',id,now()+interval '9 day' from users")
    for n in(1,2,3,4,5): g.goto(B+f'/welcome?step={n}'); g.screenshot(path=f'sv/f{n}.png',full_page=True)
    sh('save','setup')
