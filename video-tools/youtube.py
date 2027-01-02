"""Writes the YouTube title, description (with chapter times) and tags for each video, from what was recorded."""
import json,os
from ren import timeline
from eng import ROOT
Y={1:('Welcome to Surtrail: Surplus Property Tracking for Public Agencies','Surtrail tracks surplus property for cities, counties, schools and other public agencies, from the first photo to the final disposition. This quick tour shows the six stages an asset moves through, what each person does, and what every page is for.',['surplus property software','surplus asset tracking','government surplus','city surplus property','public agency software']),
2:('Set Up Your Organization in Surtrail (9 Steps)','The first time a Surplus Manager signs in, Surtrail opens a short setup. See each of the nine steps: your look, time zone, approval rule, departments, storage locations, auction sites, funds and required fields.',['software setup','approval rule','surplus property policy','surplus departments','municipal software']),
3:('Add Your Team, Lists and Approval Memo in Surtrail','Invite Department Managers and Surplus Managers, choose their departments, and control their emails. Then set up your lists, disposition checklists, seal, memo template and Approval Officer.',['user management','department manager','surplus manager','approval memo template','disposition checklist']),
4:('Add a Surplus Asset in Surtrail','A Department Manager adds an old pickup truck, step by step: the VIN lookup, condition, location, justification for surplus, acquisition cost and photos. At the end, the asset has its permanent ticket number.',['add surplus asset','VIN lookup','surplus vehicle','declare surplus property','asset intake']),
5:('Review Surplus Assets and Send the Approval Memo in Surtrail','A Surplus Manager reviews what departments submitted, puts several assets on one memo, and emails it to the Approval Officer for signature. Also covers printing the memo and recording one that was signed on paper.',['surplus approval memo','declare surplus','surplus property approval','memo for approval','digital signature government']),
6:('Approve and Sign a Surplus Memo in Surtrail (For Approval Officers)','For the person who approves surplus, like a city manager or finance director. Open the emailed memo, look over each asset, approve it or turn it down, and sign with your name and a 6-digit code. No account is needed, and you can sign on paper instead.',['sign approval memo','approval officer','city manager approval','digital signing','surplus declaration memo']),
7:('Receive Surplus Assets in Surtrail','Mark approved assets received when they reach your surplus facility. For the ones that never come in, record whether they will be disposed of in place or retained by the department, with who authorized it and why.',['receive assets','surplus warehouse','surplus facility','dispose in place','asset receiving']),
8:('Dispose of a Surplus Asset in Surtrail: Auction, Transfer and More','Select a disposal method, record an auction sale with fees and net proceeds, transfer an asset to another department or agency, and record several dispositions at once.',['asset disposal','surplus auction','GovDeals','Public Surplus','net proceeds','asset transfer']),
9:('Release Sold Surplus to the Purchaser in Surtrail','Keep track of sold assets until they leave your yard. Record a release to the purchaser, an authorized agent or a carrier, release several at once, handle a purchaser default, and amend a release.',['surplus pickup','bill of sale','purchaser default','auction pickup','asset release']),
10:('Import a Spreadsheet, Closed Assets and Reports in Surtrail','Bring your surplus list in from Excel, look back at closed assets for any period, and run reports for meetings, budgets and auditors. Export to Excel, save a PDF, or print.',['import Excel','surplus reports','audit trail','government audit','funds by department']),
11:('Print Asset Tags, Download Auction Photos, and See the Surtrail iPad App','Print QR code tags on letter label sheets or a Brother label roll, and download photos and details for an auction listing. Then take a first look at the Surtrail app for iPad. It is free in the App Store and needs iPadOS 18.6 or later: https://apps.apple.com/app/surtrail/id6853465234',['asset tags','QR code labels','Brother label printer','auction listing photos','iPad inventory app'])}
mm=lambda t:f'{int(t//60)}:{int(t%60):02d}'
def chapters(n):
    d=json.load(open(f'{ROOT}cap/v{n:02d}/v.json')); T,ev,_,_=timeline(d); C=[[0,'Introduction']]; last=None; seen=False
    K=[e for e in ev if e[1]=='kind']
    for e in K[1:-1]:
        if e[2]=='app' or last is not None:
            if e[3]!=last: last=e[3]; C.append([e[0],d['steps'][last]])
    outro=[e for e in ev if e[1]=='kind'][-1]; C.append([outro[0],'What you learned'])
    if n==1: C[1:1]=[[e[0],t] for e,t in zip([e for e in ev if e[1]=='kind'][1:3],('The six stages','Two kinds of accounts'))]
    # YouTube needs at least 10 seconds for each chapter: a short one joins the one before it.
    out=[]
    for i,c in enumerate(C):
        end=C[i+1][0] if i+1<len(C) else T
        if i==len(C)-1 and (T-c[0]<10.5 or c[0]-out[-1][0]<10.5): continue
        if out and c[0]-out[-1][0]<10.5: out[-1][1]+=' and '+c[1][0].lower()+c[1][1:]; continue
        out.append(c)
    return out,T
def main():
    A=[]
    for n,(t,desc,tags) in Y.items():
        C,T=chapters(n); assert len(t)<=100
        nxt=f'Next: video {n+1}, {Y[n+1][0].split(" (")[0]}' if n<11 else 'New here? Start with video 1, Welcome to Surtrail.'
        body=f'{desc}\n\nChapters\n'+'\n'.join(f'{mm(a)} {x}' for a,x in C)+f'\n\n{nxt}\n\nWebsite: https://surtrail.com\nHelp center: https://chat.surtrail.com/hc/surtrail\nQuestions? support@surtrail.com\n\nThe City of Riverton, its people and its assets are made up for training. Recorded with Surtrail 2.92.1.\n\n#SurplusProperty #GovernmentSurplus #Surtrail'
        tg=', '.join(['Surtrail','surplus property','training']+tags); assert len(tg)<480
        A.append(f'VIDEO {n}  ({mm(T+1)})\n\nTITLE\n{t}\n\nDESCRIPTION\n{body}\n\nTAGS\n{tg}\n')
        open(f'{ROOT}out/Surtrail {n:02d} YouTube text.txt','w').write(A[-1])
    open(f'{ROOT}out/Surtrail YouTube text - all videos.txt','w').write(('\n'+'='*60+'\n\n').join(A))
    print(('\n'+'='*30+'\n').join(A))
if __name__=='__main__': main()
