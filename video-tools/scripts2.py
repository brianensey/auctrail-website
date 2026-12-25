from scripts1 import *
P=lambda n:ROOT+'three/'+n
btn=lambda v,n,**k:v.p.get_by_role('button',name=n,**k).first
lnk=lambda v,n,**k:v.p.get_by_role('link',name=n,**k).first
sec=lambda v,h:v.p.locator('main section,main .card,main fieldset,main form',has=v.p.locator('h2,h3,legend',has_text=h)).last
fld=lambda v,t,k='input,select,textarea':v.p.locator('main label',has_text=t).locator(k).first
item=lambda tag:sql(f"select id from items where tag='{tag}'")
def v3(b):
    v=V(3,'Add your team and your lists',['Add a user','Choose their departments','Turn their emails on or off','Your lists','The approval memo'],b,'admin')
    # The private copy has no Stripe key, so its Billing note is hidden. The real app shows the plan there.
    v.c.add_init_script("new MutationObserver(()=>{for(const e of document.querySelectorAll('main p'))if(e.textContent.includes('STRIPE_SECRET_KEY'))e.style.visibility='hidden'}).observe(document,{childList:true,subtree:true})")
    v.intro("Before anyone adds items, let's set up who can use Auctrail, the choices they'll pick from, and the memo your Approval Officer will sign.",'Users, lists and the memo your Approval Officer signs.')
    v.chapter(0)
    v.say("|Open Settings, |then Users. Each person has their own box, with their role and their departments.",lambda:(v.open('/'),v.click(nav(v,'Settings'),'nav')),lambda:v.click(v.p.locator('main nav a',has_text='Users').first,'nav'),hint='Settings, then Users')
    v.say("To add someone, go to Add a user. |Type their name, |and their work email.",lambda:v.type(sec(v,'Add a user').locator('[name=name]'),'Elena Park'),lambda:v.type(sec(v,'Add a user').locator('[name=email]'),'elena.park@riverton.example',per=3),hint='Name and work email')
    v.say("|Then pick their role. |A Department Manager submits items. A Surplus Manager runs everything, and sees every department.",lambda:v.ring(sec(v,'Add a user').locator('select[name=role]'),8),lambda:v.pick(sec(v,'Add a user').locator('select[name=role]'),'Department Manager'),hint='Department Manager or Surplus Manager')
    v.chapter(1)
    v.say("Now choose their departments. |Pick Fire. |If they look after more than one, pick again.",lambda:v.pick(sec(v,'Add a user').locator('select').last,'Fire'),lambda:v.pick(sec(v,'Add a user').locator('select').last,'Police'),hint='One or several')
    v.say("|Click Add user and send invite. |Elena gets an email with a link to choose her own password, so you never have to share one.",lambda:v.click(btn(v,'Add user and send invite'),wait=1500),lambda:v.ring(v.p.locator('main .card,main section',has_text='elena.park@riverton.example').last),hint='They choose their own password')
    v.chapter(2)
    mb=lambda:v.p.locator('main .card,main section',has=v.p.locator('input[name=email][value="marcus.bell@riverton.example"]')).last
    v.say("You also control each person's emails. |Click Edit on their box, |and find, Email this person about their items.",lambda:v.click(v.p.locator('main .card,main section',has_text='marcus.bell@riverton.example').last.locator('summary').first),lambda:v.ring(v.p.locator('main label',has=v.p.locator('input[name=alerts]')).filter(has_text='Email this person').locator('visible=true').first),hint='Alerts and the Monday reminder')
    v.say("When it's on, they hear about it when their items are reviewed, approved, received or sold. |Then save the changes.",lambda:v.click(v.p.locator('button:visible',has_text='Save changes').first,wait=1000),hint='Reviewed, approved, received, sold')
    v.chapter(3)
    v.say("|Next, open Options. |These are the lists people choose from: categories, locations, departments, auction sites and more.",lambda:v.click(v.p.locator('main nav a',has_text='Options').first,'nav'),lambda:v.ring('main nav'),hint='The choices people pick from')
    v.say("Under Categories, |pick one to see the types inside it. |You can add several types at once, with commas between them.",lambda:v.pick('main select','Vehicles'),lambda:v.type('main input[placeholder^="Add types"]','Fire engine, Golf cart',per=2),hint='Categories and types')
    v.say("|Click Add, and they're ready to use. For the other lists, type a name, and click Add.",lambda:v.click(v.p.locator('main input[placeholder^="Add types"] >> xpath=following::button[1]'),wait=900),hint='Add as many as you like')
    v.chapter(4)
    v.say("Last, the approval memo. |Open Approval. The rule you chose during setup is here, if it ever needs to change.",lambda:v.click(v.p.locator('main nav a',has_text='Approval').first,'nav'),hint='Settings, then Approval')
    v.say("|Under Logo or seal, |upload your city seal. It's printed at the top of every new memo.",lambda:v.click(lnk(v,'Logo or seal'),'nav'),lambda:(v.move(v.p.locator('main label',has_text='Upload logo').first),v.op('click'),v.files('main input[type=file]',ROOT+'seal.png',2200)),hint='Printed on every memo')
    v.say("|Memo template holds your letterhead, and your standard wording. Change it once, and every new memo uses it.",lambda:(v.click(lnk(v,'Memo template'),'nav'),v.ring(sec(v,'Memo template'))),hint='Your letterhead and wording')
    v.say("|And under Email, |enter your Approval Officer's address. Memos go to this one person. |Leave digital signing on, so they can sign from any device. |Then save.",lambda:v.click(v.p.locator('main nav').get_by_role('link',name='Email',exact=True),'nav'),lambda:v.type('main [name=recipient]','grace.holloway@riverton.example',per=3),lambda:v.ring(v.p.locator('main label',has_text='Allow digital signing').first),lambda:v.click(btn(v,'Save email settings'),wait=900),hint='One Approval Officer, one address')
    v.outro("Your team and your lists are ready. You can now |add users and choose their departments, |keep your lists up to date, |and set up your memo. |Next, we'll add a surplus item.",['Add users and choose their departments','Keep your lists up to date','Set your seal, wording and Approval Officer'],'Add a surplus item')
    v.save()
def v4(b):
    v=V(4,'Add a surplus item',['Start a new item','Let the VIN do the work','Where it is, and why','Add photos','Your ticket number'],b,'manager')
    v.intro("When a department has something it no longer needs, this is how it gets into Auctrail. We're signed in as Marcus, the Department Manager for Public Works, and he has an old pickup truck.",'From a truck in the yard to a ticket number.',[0])
    v.chapter(0)
    v.say("|Click Intake. |Everything about the item goes on this one page. Boxes marked with a star are required.",lambda:(v.open('/'),v.click(nav(v,'Intake'),'nav')),lambda:v.ring('main h1 >> xpath=following::p[1]',8),hint='Click Intake')
    v.say("Start with the |category. This is a vehicle. |Then the type, a pickup truck.",lambda:v.pick(fld(v,'Category *','select'),'Vehicles'),lambda:v.pick(fld(v,'Type (optional)','select'),'Pickup truck'),hint='Category and type')
    v.chapter(1)
    v.say("Because it's a vehicle, the VIN box opens up. |Type the VIN from the dash or the door,",lambda:v.type('main [name=serial]','1FT7W2B60EEA12345',per=2),hint='From the dash or the door')
    v.say("|and Auctrail fills in the year, the make, the model, and the name for you.",lambda:(v.p.locator('main [name=meter]').focus(),v.settle(1600),v.show(),v.ring(v.p.locator('main [name=modelYear]').locator('xpath=ancestor::div[.//input[@name="meter"]][1]'))),hint='Year, make and model, filled in')
    v.say("|Add the hours or miles. |Then the number on its asset tag.",lambda:v.type('main [name=meter]','142318',per=2),lambda:v.type(fld(v,'Asset tag number','input'),'PW-01482',per=1),hint='Miles, then the asset tag')
    v.say("|Choose the condition, |and add a short description. Mention known problems here, because buyers will ask.",lambda:v.pick(fld(v,'Condition *','select'),'Fair'),lambda:v.type(fld(v,'Description','textarea'),'6.2L V8, 4x4, 8 ft bed. Transmission slips when cold.',per=4),hint='Be honest about problems')
    v.chapter(2)
    v.say("Next, |the department, |and where the truck is parked right now.",lambda:v.pick(fld(v,'Department *','select'),'Public Works'),lambda:v.pick(fld(v,'Current location *','select'),'City yard, bay 3'),hint='Department and location')
    v.say("|Say why it's surplus. |If you know the original cost, add it. Your approval rule may depend on it.",lambda:v.pick(fld(v,'Why is it surplus?','select'),'Replaced'),lambda:v.type(fld(v,'Original cost','input'),'38900',per=2),hint='Reason and original cost')
    v.chapter(3)
    v.say("Every item needs at least one photo. |Click here to choose them. |Two or three is best: the front, the back, and any damage.",lambda:(v.move(v.p.locator('main label',has_text='Take or add photos').first),v.op('click'),v.files('main input[type=file]',[P('truck1.jpg'),P('truck2.jpg')],2600)),lambda:(v.into(btn(v,'Submit item')),v.ring(sec(v,'Photos and documents'))),hint='At least one photo')
    v.say("|Then click Submit item.",lambda:v.click(btn(v,'Submit item'),wait=3500),hint='Send it in')
    v.chapter(4)
    v.say("|And there's your ticket number. Every item keeps its number for life, even after it's sold.",lambda:(v.p.evaluate('scrollTo(0,0)'),v.p.wait_for_timeout(300),v.show(),v.ring('main >> text=/26-000\\d\\d/')),hint='A number it keeps for life')
    v.say("|Open the item. |The bar at the top shows it's Submitted. |The Surplus Manager gets an email, and takes it from here.",lambda:v.click(lnk(v,'See this item'),'nav',wait=900),lambda:v.ring(v.p.locator('main ol,main .stage-track').first),lambda:v.unring(),hint='Stage one: Submitted')
    v.say("Made a mistake? |You can edit the item until it's been reviewed, and |add more photos any time before it's sold.",lambda:v.ring(lnk(v,'Edit'),6),lambda:v.ring(v.p.locator('main label',has_text='Take or add photos').first),hint='Editable until it is reviewed')
    v.outro("That's all it takes. Remember, |the VIN fills in the details, |photos are required, |and the ticket number is permanent. |Next, the Surplus Manager reviews it.",['The VIN fills in year, make and model','Every item needs at least one photo','The ticket number never changes'],'Review items and send a memo')
    v.save()
def v5(b):
    v=V(5,'Review items and send a memo',['Review what came in','Create the memo','Check the memo','Send it to be signed'],b,'admin')
    v.intro("New items are waiting. In this video, the Surplus Manager looks them over, puts them on one memo, and sends it to the Approval Officer.",'One memo for many items, instead of a form for each.',[1])
    v.chapter(0)
    v.say("|Click Approvals. |The first list shows everything departments have submitted.",lambda:(v.open('/'),v.click(nav(v,'Approvals'),'nav')),lambda:v.ring(sec(v,'1. Review'),4),hint='Everything departments submitted')
    v.say("Look at the last column. |It tells you what happens after your review. Costly items need a memo. Items under your limit are approved right away.",lambda:v.ring(v.p.locator('main th',has_text='After your review').first,10),hint='Needs a memo, or approved right away')
    v.say("|Open an item to check its details and photos. |If it all looks right, click Mark reviewed.",lambda:v.click(v.p.locator('main a',has_text='2014 Ford F-250').first,'nav'),lambda:v.click(btn(v,'Mark reviewed'),wait=1500),hint='Check it, then mark it reviewed')
    v.say("|The truck is now Pending, and Marcus gets an email saying it's been reviewed.",lambda:v.ring(v.p.locator('main ol,main .stage-track').first),hint='Stage two: Pending')
    v.chapter(1)
    v.say("|Back on Approvals, |the second list holds the items ready for a memo. |Click New memo.",lambda:v.click(nav(v,'Approvals'),'nav'),lambda:v.ring(sec(v,'2. Send to the Approval Officer')),lambda:v.click(v.p.locator('main a[href^="/memos/new"]').first,'nav'),hint='Items ready for a memo')
    tick=lambda n:v.p.locator('main tr',has_text=n).locator('input[type=checkbox]').first
    v.say("Tick the items to include. |The truck, |the generator, |and the network switches.",lambda:v.click(tick('2014 Ford F-250'),wait=150),lambda:v.click(tick('Generac'),wait=150),lambda:v.click(tick('Cisco'),wait=150),hint='Tick the items to include')
    v.say("|Then click Create memo.",lambda:v.click(btn(v,'Create memo'),'nav',wait=2500),hint='Auctrail writes the letter')
    v.chapter(2)
    v.memo=v.p.url
    v.say("Auctrail writes the memo for you. |Here's the finished letter, with your seal, your wording, and the list of items with their costs.",lambda:pdf(v),hint='Your seal, your wording, your items')
    v.chapter(3)
    v.say("|You can print it, or save it as a PDF for a meeting packet. |Or click Email Sign, to send it straight to your Approval Officer.",lambda:(v.open(v.memo.replace(B,'')),v.ring(lnk(v,'Save PDF').locator('xpath=..'))),lambda:v.click(btn(v,'Email Sign'),wait=1200),hint='Print, save or email it')
    v.say("It goes to the one address you saved in Settings. |Add a note if you like, |then send the link and the PDF.",lambda:v.type(v.p.locator('main textarea:visible,main input[name=note]:visible').first,'The truck is in bay 3 if you want to see it.',per=4),lambda:v.click(btn(v,'Send link and PDF'),wait=2500),hint='The link and the PDF go together')
    v.outro("The memo is on its way. You've learned how to |review items, |put them on one memo, |and send it to be signed. |Next, we'll see what the Approval Officer sees.",['Review items as they come in','Put several items on one memo','Email it, print it or save it'],'Approve and sign the memo')
    v.save()
def pdf(v,scroll=True):
    d=sql("select id from documents order by created_at desc limit 1") if sql("select to_regclass('auctrail_v2.documents') is not null")=='t' else ''
    u=v.p.locator('main a',has_text='Save PDF').first.get_attribute('href'); r=v.c.request.get(B+u); open(v.dir+'m.pdf','wb').write(r.body())
    subprocess.run(['pdftoppm','-r','150','-png','-f','1','-l','1',v.dir+'m.pdf',v.dir+'m'],check=True); f=[x for x in sorted(os.listdir(v.dir)) if x.startswith('m-')][0]
    im=cv2.imread(v.dir+f); PW=1700 if im.shape[0]>im.shape[1] else 2080; s=np.full((VH*2,VW*2,3),(29,20,13),'uint8'); h=int(im.shape[0]*PW/im.shape[1]); im=cv2.resize(im,(PW,h),interpolation=cv2.INTER_AREA if h<im.shape[0] else cv2.INTER_CUBIC); x=(VW*2-PW)//2; top=90 if h>1548 else (VH*2-h)//2; fr=[]
    for i in range(26):
        t=i/25; e=t*t*(3-2*t); y0=int(top-(max(0,h-1560) if scroll else 0)*e); c=s.copy(); a=max(0,y0); z=min(VH*2,y0+h); c[a:z,x:x+PW]=im[a-y0:z-y0]; v.n+=1; g=f'{v.dir}{v.n:04d}.jpg'; cv2.imwrite(g,c,[1,94]); fr.append(g)
    v.op('ring',None); v.op('img',fr[0],.25); v.op('wait',2.6); v.op('frames',fr,2.6/FPS)

import time
def mails(sub,wait=25):
    for _ in range(wait*2):
        L=[json.loads(x) for x in open(ROOT+'mail.jsonl')]; L=[m for m in L if re.search(sub,m['subject']+' '.join(m['to']))]
        if L: return L[-1]
        time.sleep(.5)
    raise SystemExit('no mail '+sub)
def inbox(v,m,who):
    """Shows a real Auctrail email inside a plain mail window."""
    f=v.dir+'mail.html'; open(v.dir+'mbody.html','w').write(m['html'])
    open(f,'w').write(f'''<!doctype html><meta charset=utf-8><body style="margin:0;background:#dfe5ea;font-family:Inter;height:864px;overflow:hidden"><div style="position:absolute;inset:26px 150px 0;background:#fff;border-radius:14px 14px 0 0;box-shadow:0 10px 50px #0003;overflow:hidden"><div style="padding:20px 32px;border-bottom:1px solid #e3e7eb"><div style="font-size:23px;font-weight:700;color:#0a2239">{m["subject"]}</div><div style="display:flex;gap:14px;align-items:center;margin-top:12px"><span style="width:40px;height:40px;border-radius:50%;background:#0a2239;color:#fff;display:grid;place-items:center;font-weight:800">a</span><div style="font-size:14px;color:#374151"><b>Auctrail</b><br><span style="color:#6b7280">to {who}</span></div></div></div><iframe src="mbody.html" style="border:0;width:100%;height:660px"></iframe></div>''')
    v.p.goto('file://'+f); v.p.wait_for_timeout(500)
def v6(b):
    v=V(6,'Approve and sign the memo',['The email','Look over the items','Sign it','What happens next','Signing on paper'],b,None)
    v.intro("This video is for the Approval Officer. That's the one person who approves surplus for your organization, like a city manager or a finance director. You don't need an Auctrail account to sign.",'For the person who approves. No account needed.',[2])
    m=mails('Surplus declaration memo'); link=re.search(r'http://localhost:3200/sign/[^\s"]+',m['text'])[0]
    v.role(None,color_scheme='dark'); v.chapter(0)
    fr=lambda:v.p.frame_locator('iframe')
    v.say("|When a memo is ready, you get an email like this one. The PDF is attached, and |this button opens your private page.",lambda:(v.op('ring',None),v.cam(),inbox(v,m,'Grace Holloway'),v.show()),lambda:v.ring(fr().locator('a[href*="/sign/"]').first),hint='The link is private to you')
    v.say("|Click it, and the memo opens. No password is needed.",lambda:(v.move(fr().locator('a[href*="/sign/"]').first),v.op('click'),v.op('ring',None),v.cam(),v.p.goto(link),v.settle(900),v.show()),hint='Opens on a computer, phone or iPad')
    v.chapter(1)
    li=lambda t:v.p.locator('main li',has=v.p.locator('h3',has_text=t)).first
    v.say("|Each item is listed with its photos, its condition, its cost, and why it's surplus. |Select a photo to see it larger, or |read the memo itself.",lambda:v.ring(li('2014 Ford F-250'),0),lambda:v.ring(li('2014 Ford F-250').locator('img').first,6),lambda:v.ring(v.p.locator('main a',has_text='Read the memo').first),hint='Photos, condition, cost and reason')
    v.say("Everything starts as Approve. If there's something you don't want sold, |choose Not approved. Here, the city wants to keep its network switches.",lambda:v.click(li('Cisco').locator('label',has_text='Not approved')),hint='Decide item by item')
    v.chapter(2)
    v.say("When you're done, go down to Sign it. |Sign digitally is already chosen. |Type your full name,",lambda:v.ring(v.p.locator('main label',has_text='Sign digitally').first,4),lambda:v.type(v.p.locator('main label',has_text='Your full name').locator('input'),'Grace Holloway',per=1),hint='Your typed name is your signature')
    v.say("|tick the box to confirm it's your signature, |and ask for your code.",lambda:v.click(v.p.locator('main input[type=checkbox]').first,wait=200),lambda:v.click(v.p.locator('main button',has_text=re.compile('code',re.I)).first,wait=1500),hint='Then ask for your code')
    c=mails('code'); code=re.search(r'\b(\d{6})\b',c['text'])[1]; y=v.p.evaluate('scrollY')
    pg=v.p; v2p=v.c.new_page()
    def show_code():
        v.p=v2p; inbox(v,c,'Grace Holloway'); v.op('ring',None); v.cam(); v.show(.25); v.cam([430,130,1106,510],0,1.45); v.p=pg
    v.say("|A six digit code arrives at the same address. It proves that it's really you.",show_code,hint='Sent to the same address')
    v.say("|Type the code, |and sign the memo.",lambda:(v.cam(),v.show(.25),v.type(v.p.locator('main label',has_text=re.compile('code',re.I)).locator('input').last,code,per=1)),lambda:v.click(v.p.locator('main button',has_text=re.compile('^\\s*Sign',re.I)).last,wait=3500),hint='Type the code, then sign')
    v.chapter(3)
    v.say("|That's all there is to it. The memo is signed, and a signed copy is on its way to you, and to the Surplus Manager.",lambda:(v.show(),v.cam([VW/2-400,VH/2-225,VW/2+400,VH/2+225],0)),hint='Everyone gets a signed copy')
    v.role('admin')
    v.say("|Back in Auctrail, |the approved items have moved to Approved, each with the signed memo attached. |The switches went back to Submitted, so the department can change them.",lambda:v.open('/assets/'+item('PW-01482')),lambda:v.ring(v.p.locator('main ol,main .stage-track').first),lambda:v.open('/assets/'+item('IT-20345')),hint='Approved, with the memo attached')
    v.chapter(4)
    st=[('Print the memo','Choose Print and sign by hand on your private page.'),('Sign on the Approval Officer line','Cross out anything you don’t approve.'),('Send it back','The Surplus Manager records your decision and uploads the signed copy.')]
    v.card(H('Prefer paper?','You can always print and sign by hand.')+'<div style="position:absolute;left:150px;right:150px;top:350px;display:flex;flex-direction:column;gap:26px">'+''.join(f'<div class=r{i+1} style="{BOX}padding:38px 44px;display:flex;gap:36px;align-items:center"><b style="width:76px;height:76px;border-radius:50%;background:#009A5C;color:#fff;font-size:40px;display:grid;place-items:center;flex:none">{i+1}</b><div><div style="font-size:44px;font-weight:700;color:#fff">{a}</div><div style="font-size:30px;color:#A9B6C1;margin-top:6px">{c}</div></div></div>' for i,(a,c) in enumerate(st))+'</div>',"If you'd rather sign on paper, that works too. |Print the memo. |Sign on the Approval Officer line, and cross out anything you don't approve. |Then send it back, and the Surplus Manager records your decision.")
    v.outro("To sum up, |the link in the email is private to you, |you decide item by item, |and your name, plus the code, is your signature. |Next, the approved items come in.",['Your link is private, so please don’t forward it','Approve or turn down each item','Your name and the code are your signature'],'Check in what arrives')
    v.save()
def v7(b):
    v=V(7,'Check in what arrives',['Items on their way','Check them in','Items that stay put','Ready to sell'],b,'admin')
    v.intro("Approved items need to be brought to surplus before they're sold. This is where you check them in, so you always know what's really in your yard.",'Know what is really in your yard.',[3])
    v.chapter(0)
    v.say("|Click Received. |At the top are the approved items you're waiting for, grouped by department.",lambda:(v.open('/'),v.click(nav(v,'Received'),'nav')),lambda:v.ring(sec(v,'Waiting')),hint='Approved, but not here yet')
    v.say("|Working with one department? |Pick it here to see only their items.",lambda:v.ring(v.p.locator('main select').first,8),lambda:(v.pick(v.p.locator('main select').first,'Public Works'),v.settle(900),v.show()),hint='Show one department')
    v.chapter(1)
    v.say("The truck just pulled in. |Tick it, |then click Check in ticked items.",lambda:v.click(v.p.locator('main input[aria-label="Check in 2014 Ford F-250"]'),wait=200),lambda:v.click(btn(v,'Check in ticked items'),wait=1800),hint='Tick it, then check it in')
    v.say("|It moves down to the received list, and Marcus gets an email saying his truck has arrived.",lambda:v.ring(sec(v,'Received, being prepped')),hint='The department is emailed')
    v.chapter(2)
    v.say("Some things are too big to move, like this generator. |For those, click Not coming in,",lambda:v.click(v.p.locator('main tr',has_text='Generac').locator('a,button',has_text='Not coming in').first,'nav',wait=900),hint='For things too big to move')
    v.say("|give the reason, |and click Skip check-in. It stays where it is, and can still be sold from there.",lambda:v.type(v.p.locator('#check-in input[type=text]:visible,#check-in textarea:visible,#check-in input:not([type]):visible').first,'Too big to move. The buyer picks it up at the water plant.',per=3),lambda:v.click(v.p.locator('#check-in button:visible').last,wait=1500),hint='The reason goes in its history')
    v.chapter(3)
    v.say("|Now both items show as Received. |The history keeps who checked it in, or why it stayed.",lambda:v.ring(v.p.locator('main ol,main .stage-track').first),lambda:v.ring(sec(v,'History')),hint='Stage four: Received')
    v.outro("Checking in takes a few seconds, and it saves a lot of searching later. |Tick what arrived, |give a reason for what stays, |and only received items can be sold. |Next, we'll close one out.",['Tick what arrived and check it in','Give a reason for anything that stays put','Only received items can be sold'],'Close out an item')
    v.save()

def v8(b):
    v=V(8,'Close out an item',['Pick the item','How it left','The money','The finished record','Close several at once'],b,'admin')
    v.intro("The truck has been sold. Close it out as soon as it sells, even if the buyer hasn't picked it up yet. That records how it sold, who bought it, and what it brought in.",'Record how it sold, who bought it, and what it brought in.',[4])
    v.chapter(0)
    v.say("|Click Close out. |These are the received items, ready to leave. The totals at the top cover this year.",lambda:(v.open('/'),v.click(nav(v,'Close out'),'nav')),lambda:v.ring(sec(v,'Ready to close')),hint='Received, and ready to leave')
    v.say("|Find the truck, and click Close item.",lambda:v.click(v.p.locator(f'main a[href="/assets/{item("PW-01482")}/dispose"]').first,'nav'),hint='Click Close item')
    v.chapter(1)
    v.say("Choose how it left. |There are eight ways, from auction to donation to recycling. |This one went to auction.",lambda:v.ring(btn(v,'Auction',exact=True).locator('xpath=..')),lambda:v.click(btn(v,'Auction',exact=True),wait=200),hint='Eight ways to leave')
    v.say("|Pick the date it was sold, |the auction site, |the buyer, |and the lot number.",lambda:(v.move(v.p.locator('[name=disposedOn]')),v.op('click'),v.p.fill('[name=disposedOn]','2026-12-24'),v.show()),lambda:v.pick('[name=auctionSite]','GovDeals'),lambda:v.type('[name=recipient]','Harlan Farm Supply',per=3),lambda:v.type('[name=lot]','4471',per=2),hint='Date sold, site, buyer and lot')
    n=v.p.locator('main input[type=checkbox]').count()
    if n: v.say("Vehicles have a short checklist, so nothing gets missed. |Tick each one as it's done.",lambda:[v.click(v.p.locator('main input[type=checkbox]').nth(i),wait=100) for i in range(n)],hint='Your own closing checklist')
    v.chapter(2)
    v.say("Now the money. |Enter the sale price, |and any fees. |Auctrail works out the net for you.",lambda:v.type('[name=salePrice]','18450',per=2),lambda:v.type('[name=fees]','922.50',per=2),lambda:v.ring(v.p.locator('main >> text=Net to agency').first.locator('xpath=..')),hint='The net is worked out for you')
    v.say("|Choose the fund it's deposited to, |and click Close item.",lambda:v.ring('[name=fund]',8),lambda:v.click(btn(v,'Close item',exact=True),'nav',wait=1800),hint='Pick the fund, then close it')
    v.chapter(3)
    v.say("|The truck is now Sold, and closed. Marcus gets an email with the total. |The sale is on the record,",lambda:(v.p.evaluate('scrollTo(0,0)'),v.p.wait_for_timeout(250),v.show(),v.ring(v.p.locator('main ol,main .stage-track').first)),lambda:v.ring(v.p.locator('main .card,main section',has_text='18,450').last),hint='Stage five: Sold / Closed')
    v.say("|and so is its whole story: who submitted it, who approved it, and who closed it, each with a date.",lambda:v.ring(sec(v,'History')),hint='The full trail, for good')
    v.say("Because it was sold, |the truck also waits on the Pickup page, until the buyer has it. |Video eleven shows how to record the pickup.",lambda:v.click(nav(v,'Pickup'),'nav'),lambda:v.ring(v.p.locator('main tr',has_text='Ford F-250').first),hint='Video 11 shows how to record the pickup')
    v.chapter(4)
    v.say("Sold a whole group at one auction? |Go back to Close out, |and tick the ones that sold together,",lambda:v.click(nav(v,'Close out'),'nav'),lambda:[v.click(v.p.locator('main input[name=itemId]').nth(i),wait=120) for i in range(3)],hint='Tick a whole group')
    v.say("then |click Close ticked items. |You enter the date and buyer once, and a price for each.",lambda:v.click(btn(v,'Close ticked items'),'nav',wait=900),lambda:v.ring(v.p.locator('main table').first),hint='One form for all of them')
    v.card(H('When a department keeps it after all','Choose Removal, and give the reason.')+f'<div style="position:absolute;left:150px;right:150px;top:380px;display:flex;gap:30px">'+''.join(f'<div class=r{i+1} style="{BOX}flex:1;padding:46px;min-height:330px">{ic(k,64)}<div style="font-size:42px;font-weight:720;margin-top:26px;color:#fff">{a}</div><div style="font-size:30px;color:#A9B6C1;margin-top:12px;line-height:1.35">{c}</div></div>' for i,(a,c,k) in enumerate([('Sold or given away','Pick the method, and who got it.','cash'),('Kept by the department','Pick Removal. A reason is required.','box')]))+'</div>',"One more thing. |Most items leave through a sale, a transfer or a donation. |But if a department decides to keep an approved item, choose Removal, and give the reason.")
    v.outro("The trail is complete. You can now |record how an item left, |let Auctrail work out the net, |and close a whole group at once. |Next, spreadsheets and reports.",['Record how, when and who','The net is worked out for you','Close a whole group at once'],'Import a spreadsheet and run reports')
    v.save()
def xlsx(v):
    import openpyxl,datetime
    r=v.c.request.get(B+'/api/import/template'); f=v.dir+'t.xlsx'; open(f,'wb').write(r.body()); wb=openpyxl.load_workbook(f); ws=wb['Items']; hd=[c.value for c in ws[1]]
    lk=[str(x) for x in hd]; rows=[dict(tag='PD-08201',name='2017 Dodge Charger Pursuit',cat='Vehicles',typ='Police vehicle',vin='2C3CDXAT5HH500114',cond='Fair',loc='Police impound lot, row B',cost=27650,why='Replaced',desc='Patrol unit 14. Equipment removed.'),dict(tag='PD-08203',name='Steel desk, 60 x 30',cat='Furniture',typ='Desk',cond='Good',loc='Police headquarters, room 118',cost=485,why='Replaced',desc='Gray with laminate top. Keys included.'),dict(tag='PD-08204',name='L-shaped office desk',cat='Furniture',typ='Desk',cond='Fair',loc='Police headquarters, room 118',cost=720,why='No longer needed',desc='One drawer sticks.')]
    def col(*w): return next(i for i,h in enumerate(lk,1) if any(x in h.lower() for x in w))
    m=dict(tag=col('tag'),name=col('name'),cat=col('category'),typ=col('type'),vin=col('serial','vin'),cond=col('condition'),loc=col('location'),cost=col('cost'),why=col('surplus','why'),desc=col('description'),qty=col('quantity'))
    for i,r in enumerate(rows,2):
        for c in range(1,len(lk)+1): ws.cell(i,c).value=None
        ws.cell(i,m['qty']).value=1
        for k,x in r.items(): ws.cell(i,m[k]).value=x
    wb.save(v.dir+'Police surplus.xlsx'); return rows
def cols(v,a,z):
    """Rings columns a to z of the report table."""
    x=v.rect(v.p.locator('main table thead th').nth(a),0); y=v.rect(v.p.locator('main table thead th').nth(z),0); t=v.rect('main table',0); v.op('cam',None); v.view=None; v.op('ring',[x[0],t[1],y[2],min(t[3],VH-14)])
def v9(b):
    v=V(9,'Import a spreadsheet and run reports',['Get the template','Upload it','Run a report','Get help'],b,'admin')
    v.intro("Already tracking surplus in Excel? You don't have to type it all again. This video brings in a spreadsheet, and then turns your items into reports.",'Bring in what you have, then report on it.')
    rows=xlsx(v); v.chapter(0)
    v.say("|Click Intake, |then Import from Excel. |Start by downloading the template.",lambda:(v.open('/'),v.click(nav(v,'Intake'),'nav')),lambda:v.click(lnk(v,'Import from Excel'),'nav'),lambda:(v.move(v.p.locator('main a,main button',has_text='Download Excel template').first),v.op('click')),hint='Intake, then Import from Excel')
    th=''.join(f'<th style="text-align:left;padding:0 20px;height:62px;background:#0A2239;color:#fff;font-weight:650;border-right:1px solid #cfd6dd44">{x}</th>' for x in('Asset tag','Item name','Category','Type','Condition','Current location','Why surplus'))
    tr=''.join(f'<tr class=r{i+1}>'+''.join(f'<td style="padding:0 20px;height:66px;border:1px solid #d5dbe1;white-space:nowrap">{r[k]}{" <span style=color:#009A5C>&#9662;</span>" if k in("cat","typ","cond","loc","why") else ""}</td>' for k in('tag','name','cat','typ','cond','loc','why'))+'</tr>' for i,r in enumerate(rows))
    v.card(H('One row for each item','The drop-downs come from your own lists.')+f'<div class=r0 style="position:absolute;left:110px;right:110px;top:350px;background:#fff;border-radius:16px;overflow:hidden;color:#1f2a37;font-size:25px"><div style="background:#107c41;color:#fff;font-weight:650;padding:14px 22px;font-size:24px">Police surplus.xlsx</div><table style="border-collapse:collapse;width:100%">{th}{tr}<tr><td colspan=7 style="height:120px"></td></tr></table></div><div class=r4 style="position:absolute;left:150px;bottom:110px;font-size:36px;color:#dfe7ee;display:flex;gap:18px;align-items:center">{ic("check",44)}Photos aren’t needed for an import. You can add them later.</div>',"Fill in one row for each item. |Category, |condition, and location are drop-down menus, |made from your own lists. |You don't need photos for an import. You can add those later.")
    v.chapter(1)
    v.say("When it's ready, |choose the department, |pick your file, |and click Check file.",lambda:v.pick('main select','Police'),lambda:(v.move(v.p.locator('main input[type=file]').first,.2),v.op('click'),v.files('main input[type=file]',v.dir+'Police surplus.xlsx',600)),lambda:v.click(btn(v,'Check file'),wait=2500),hint='Department, file, check')
    v.say("|Auctrail checks every row first. If something is wrong, it tells you which row, and nothing is added until it's fixed.",lambda:(v.p.evaluate('scrollTo(0,0)'),v.show(),v.ring(v.p.locator('main table').first if v.p.locator('main table').count() else v.p.locator('main .card').last)),hint='Every row is checked first')
    v.say("|Everything looks good, so import them. |Each one starts as Submitted, with its own ticket number.",lambda:v.click(v.p.locator('main button',has_text=re.compile('^(Import|Add)',re.I)).last,wait=2500),lambda:v.unring(),hint='Each gets a ticket number')
    v.chapter(2)
    v.say("Now, reports. |Click Reports. |Choose the period, the department, or the person.",lambda:v.click(nav(v,'Reports'),'nav'),lambda:v.ring(v.p.locator('main form').first),hint='Period, department, person')
    R=lambda t,x:v.p.locator('main .card,main section',has_text=t).filter(has_text=x).last
    v.say("There are six. |Money by department, |items sold, |closed by method, items submitted, surplus reasons, |and the audit history: every change to every item.",lambda:v.ring(R('Money by department','net returned')),lambda:v.ring(R('Items sold','with its lot, VIN')),lambda:v.ring(R('Closed by method','with counts and totals')),lambda:v.ring(R('Audit history','who, what and when')),hint='Six reports')
    v.say("|Click View to see one here. This is Items sold. |Each line has the tag, the lot number, the department, and the item, with its VIN or serial number under it. |Then the date sold, the fees, the price, and the total after fees.",lambda:v.click(R('Items sold','with its lot, VIN').locator('a,button',has_text='View').first,'nav',wait=700),lambda:(v.scroll(v.p.evaluate('scrollY')+v.p.locator('main table').first.bounding_box()['y']-190),cols(v,0,3)),lambda:cols(v,4,7),hint='Items sold, on screen')
    v.say("|You can download it to Excel, |save it as a PDF, or |print it.",lambda:v.ring(v.p.locator('main a',has_text=re.compile('^Excel$')).last,6),lambda:v.ring(v.p.locator('main a',has_text='Save PDF').last,6),lambda:(v.move(v.p.locator('main a',has_text='Print').last),v.op('click')),hint='On screen, Excel or PDF')
    v.say("|The printed copy is ready for a meeting, with your seal, the period, who prepared it, and the total. Items sold prints sideways, so everything fits.",lambda:(v.op('cam',None),pdf(v,False)),hint='Your seal, the period, the totals')
    v.chapter(3)
    v.say("|And if you ever need a hand, |click your name, for the help center, or to reach our support team.",lambda:v.show(.3),lambda:v.click(v.p.locator('button:visible',has_text='Dana Ortiz').last,wait=500) or v.cam([20,560,300,850],10,1.6),hint='Click your name')
    v.outro("You've learned |to import a spreadsheet, |run any of the six reports, |and get help when you need it. |Next, we'll take Auctrail out to the yard, on an iPad.",['Import items from Excel','Run six kinds of reports','Find help from your name in the menu'],'Print tags and use the iPad app')
    v.save()
SX,SY,SW,SH=203,38,1130,784
def padpic(v,name):
    im=cv2.imread(f'{ROOT}ipad/L-{name}.png'); c=np.zeros((VH*2,VW*2,3),'uint8'); yy=np.linspace(0,1,VH*2)[:,None,None]; c[:]=(np.array([34,24,14])*(1-yy)+np.array([20,13,8])*yy).astype('uint8')
    def rr(img,x0,y0,x1,y1,r,col): cv2.rectangle(img,(x0+r,y0),(x1-r,y1),col,-1); cv2.rectangle(img,(x0,y0+r),(x1,y1-r),col,-1); [cv2.circle(img,p,r,col,-1,cv2.LINE_AA) for p in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r))]
    x0,y0,x1,y1=[int(k*2) for k in(SX,SY,SX+SW,SY+SH)]; rr(c,x0-46,y0-46,x1+46,y1+46,84,(112,104,98)); rr(c,x0-41,y0-41,x1+41,y1+41,80,(16,14,12))
    m=np.zeros(c.shape[:2],'uint8'); rr(m,x0,y0,x1-1,y1-1,42,255); s=c.copy(); s[y0:y1,x0:x1]=cv2.resize(im,(x1-x0,y1-y0),interpolation=cv2.INTER_CUBIC); c=np.where(m[...,None]>127,s,c)
    v.n+=1; f=f'{v.dir}{v.n:04d}.jpg'; cv2.imwrite(f,c,[1,94]); return f
def pad(v,name,fade=.25): v.op('ring',None); v.cam(); v.op('img',padpic(v,name),fade)
PX=lambda x,y:(SX+x*SW/1640,SY+y*SH/1138)
def tap(v,x,y): a,b=PX(x,y); v.cam(); v.op('move',a,b); v.op('click')
def pring(v,x0,y0,x1,y1,z=1.3):
    a,b=PX(x0,y0); c,d=PX(x1,y1); r=[a,b,c,d]; v.op('ring',r); v.cam(r,0,z) if (c-a)<VW*.5 else v.cam()
def v10(b):
    v=V(10,'Print tags and use the iPad app',['Print the tags','The iPad app','Scan a tag','Add an item in the yard','Check in and close out'],b,'admin')
    v.intro("Surplus doesn't sit at a desk. In this video, we'll print tags, then use the Auctrail iPad app to scan, add and check in items, right where they are.",'Tags, scanning, and the Auctrail app for iPad.',[0,3,4])
    v.chapter(0)
    v.say("|Open Assets, |and choose a stage, like Received. |Then click Print tags, and you get one for every item in the list.",lambda:(v.open('/'),v.click(nav(v,'Assets'),'nav')),lambda:v.click(v.p.locator('main a',has_text=re.compile('^Received$')).first,'nav'),lambda:(v.move(lnk(v,'Print tags')),v.op('click'),v.p.goto(B+lnk(v,'Print tags').get_attribute('href')),v.settle(700),v.show()),hint='Choose a stage, then Print tags')
    v.say("Pick your label. |Letter sheets hold thirty tags. |Or use a Brother label roll, for one tag at a time.",lambda:v.ring(v.p.locator('a:visible,button:visible',has_text='Letter sheets').first,6),lambda:v.ring(v.p.locator('a:visible,button:visible',has_text='Brother label roll').first,6),hint='Letter sheets or a Brother label roll')
    v.say("Each tag has a |QR code, the tag number, and the ticket number. Print it, and stick it on the item. For just one item, use Print tag on its own page.",lambda:v.ring(v.p.locator('.tag').first.locator('xpath=../..'),6),hint='One tag for each item')
    v.chapter(1)
    v.say("|This is the Auctrail app on an iPad. |You sign in with the same email and password. |Home shows what needs you today,",lambda:pad(v,'home'),lambda:None,lambda:pring(v,140,270,1610,610),hint='Same account, same items')
    v.say("and the |menu is down the side: Home, Assets, Scan, new item, Approvals, Received, and what's been sold or closed.",lambda:pring(v,4,150,98,680,1.15),hint='The menu is on the left')
    v.chapter(2)
    v.say("|Tap Scan, |and point the camera at a tag. |You don't press anything; it opens the item by itself.",lambda:(v.cam(),tap(v,50,336)),lambda:(pad(v,'scan'),pring(v,305,290,955,945)),lambda:v.wait(.4),hint='Line the tag up in the frame')
    v.say("|And there it is: photos, details, |its stage, and |the buttons for what you can do next.",lambda:pad(v,'item-truck'),lambda:pring(v,990,440,1612,630),lambda:pring(v,985,900,1615,1070),hint='The whole record, in your hand')
    v.say("Is a tag damaged? |Type the ticket or tag number instead.",lambda:(pad(v,'scan'),pring(v,1195,280,1615,640)),hint='No scan? Type the number')
    v.chapter(3)
    v.say("To add an item, |start with photos. Get every side, the serial plate, and any damage. |Then tap Next.",lambda:pad(v,'new'),lambda:tap(v,820,1052),hint='Photos come first')
    v.say("|Fill in what it is. The VIN fills in the year, make and model here, too.",lambda:(pad(v,'new2'),pring(v,45,415,1595,700)),hint='The VIN works here too')
    v.say("|The last step shows everything on one page. |Tap Change to fix something, |or tap Submit item.",lambda:pad(v,'new4'),lambda:pring(v,1470,285,1605,1000),lambda:tap(v,880,1052),hint='Check it, then submit')
    v.say("|It has its ticket number, and |you can print its tag from here.",lambda:(pad(v,'done'),pring(v,80,740,600,870)),lambda:pring(v,855,520,1560,605),hint='Submitted from the yard')
    v.chapter(4)
    v.say("Surplus Managers can do even more. |Under Received, |tick what arrived, |and check it in.",lambda:pad(v,'recv'),lambda:(tap(v,192,725),v.op('ring',None),v.op('img',padpic(v,'recv-ticked'),.15)),lambda:tap(v,870,1052),hint='Check in from the yard')
    v.say("|And when it's sold, |close it out on the spot. |The net is worked out for you.",lambda:pad(v,'item-recv'),lambda:(tap(v,1300,868),pad(v,'close-notes')),lambda:pring(v,845,675,1600,780),hint='Close it out on the spot')
    v.outro("That's Auctrail, from first photo to final sale. |Print a tag, |scan it to open the item, |and work right where the item sits. |Next, we'll record a pickup, back on the website.",['Print tags on sheets or a label roll','Scan a tag to open its item','Add, check in and close from the yard'],'Record a pickup')
    v.save()
