"""Video 11, Pickup (v2 2.49.0). Its sample city is made by seed11.py."""
from scripts2 import *
def v11(b):
    v=V(11,'Record a pickup',["See what's waiting",'The buyer picks it up','Someone else, or a shipper','Several items at once','Check it or correct it'],b,'admin')
    row=lambda t:v.p.locator('main tr',has_text=t).first
    dlg=lambda s:v.p.locator('dialog '+s).first
    name=lambda t:v.p.locator('main tr button',has_text=t).first
    save=lambda:v.click(dlg('button[type=submit]'),wait=1300)
    v.intro("The truck is sold, but it's still sitting in your yard. Pickup keeps track of every sold item, until the buyer has it.",'Keep track of sold items until the buyer has them.',[4])
    v.chapter(0)
    v.say("|Click Pickup. |Every sold item waits here until it leaves, with the longest wait at the top.",lambda:(v.open('/'),v.click(nav(v,'Pickup'),'nav')),lambda:v.ring(sec(v,'Waiting for pickup')),hint='Click Pickup')
    v.say("You can see who bought it, where it is, |and how many days it's been waiting. After more than ten days, the wait is highlighted.",lambda:v.ring(row('traffic signal').locator('td').nth(4).locator('span'),10),hint='Buyer, place and days waiting')
    v.say("|Items join this list by themselves when you close them as sold. Transfers, donations and recycled items skip it.",lambda:(v.unring(),v.cam()),hint='Sold items only')
    v.chapter(1)
    v.say("Harlan Farm Supply is here for the truck. |Click its name, |and a small form opens.",lambda:v.click(name('Ford F-250')),lambda:v.ring(v.p.locator('dialog'),0),hint='Click the item')
    v.say("|Buyer picked it up is already chosen, |and the date is today. Change it if it left earlier.",lambda:v.ring(dlg('[name=way]'),8),lambda:v.ring(dlg('[name=on]'),8),hint='How it left, and when')
    v.say("|Add the person's name, if you like, |and any notes. This is a good place for what you checked, and what you handed over.",lambda:v.type(dlg('[name=by]'),'Tom Harlan',per=2),lambda:v.type(dlg('[name=notes]'),'ID checked, bill of sale signed, keys and title handed over',per=4),hint='A name, and your notes')
    v.say("|Then click Save pickup. |The truck moves to Recently picked up.",save,lambda:v.ring(sec(v,'Recently picked up')),hint='Saved, and off the list')
    v.chapter(2)
    v.say("Sometimes the buyer sends someone else. |Open the item, |choose that from the list, |and Auctrail asks who it was. |So there's always a name on record.",lambda:v.click(name('Lenovo ThinkPad')),lambda:v.pick(dlg('[name=way]'),'Someone else'),lambda:v.type(dlg('[name=by]'),'Ben Doyle, the buyer\'s brother',per=3),save,hint='The name is required')
    v.say("Is it being shipped? |Open the item, |and choose Shipping or freight company.",lambda:v.click(name('traffic signal')),lambda:v.pick(dlg('[name=way]'),'Shipping'),hint='Shipping or freight')
    v.say("|Enter the company, |and the tracking number, |then save. If your own crew takes it to the buyer, choose, We delivered it.",lambda:v.type(dlg('[name=by]'),'Estes Freight',per=2),lambda:v.type(dlg('[name=tracking]'),'041-7785210',per=2),save,hint='Company and tracking number')
    v.chapter(3)
    v.say("Did one buyer take several items? |Tick each one, |then click Record pickup for ticked items.",lambda:[v.click(row(t).locator('input[type=checkbox]'),wait=120) for t in('file cabinets','office chairs')],lambda:v.click(btn(v,'Record pickup for ticked items'),wait=600),hint='Tick what left together')
    v.say("|Both are listed on one form. |Fill it in once, |and save.",lambda:v.ring(dlg('ul'),6),lambda:v.type(dlg('[name=notes]'),'Loaded at City Hall, side door',per=3),save,hint='One form for all of them')
    v.chapter(4)
    v.say("|Recently picked up shows how each item left, who took it, and your notes.",lambda:v.ring(sec(v,'Recently picked up')),hint='How it left, and who took it')
    v.say("Something wrong? |Click Correct. |You can fix the details here. |Or, if it's still in your yard, It hasn't left yet puts it back on the waiting list.",lambda:v.click(row('Ford F-250').get_by_role('button',name='Correct'),wait=600),lambda:v.ring(v.p.locator('dialog'),0),lambda:v.ring(v.p.locator('dialog button',has_text="It hasn't left yet"),8),hint='Fix it, or put it back')
    v.say("|Close the form, |and open the item. |The pickup is on its record,",lambda:v.click(v.p.locator('dialog button',has_text='Cancel')),lambda:v.open('/assets/'+item('PW-01482')),lambda:v.ring(v.p.locator('main h3',has_text='Pickup').locator('xpath=../..'),8),hint='Kept on the item')
    v.say("|and in its history, with the date, and who recorded it.",lambda:v.ring(v.p.locator('main ol li',has_text='Picked up').first,8),hint='And in its history')
    v.say("Department Managers can see if their item is still waiting, |but only a Surplus Manager can record a pickup.",lambda:(v.unring(),v.cam()),hint='Surplus Managers record pickups')
    v.outro("Now you always know what's sold, and what's still in the yard. You can |see what's waiting, and for how long, |record who took it and how, |and correct it if something changes.",["See what's waiting, and for how long",'Record who took it, and how','Correct it, or put it back'],None)
    v.save()
