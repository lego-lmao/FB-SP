# Step 4: compare site vs tracker (and optionally the Facebook scan). Prints the Piccolo to-do list.
# Usage: python3 scripts/compare.py [fb_scan.json]   fb_scan.json = list of {t,p,s,d,c} from fb_selling_scan.js (optional)
import json,csv,os,sys,datetime
CFG=json.load(open(os.environ.get('FBSP_CONFIG','config.json')))
prices=json.load(open(os.path.join(CFG['work_dir'],'prices.json')))
rows=list(csv.DictReader(open(CFG['tracker_path'],newline='',encoding='utf-8')))
last={}  # latest row per stock (tracker is append-only, newest last)
for r in rows:
    if r['Stock'] and r['Stock'] not in ('PICCOLO','PILOT'): last[r['Stock']]=r
live=lambda r:r['Status'].startswith(('Listed','Relisted'))and 'REJECTED' not in r['Status']and 'PAUSED' not in r['Status']
nev=tuple(CFG.get('never_post_prefixes',[]))
new=[s for s in prices if s not in last and not s.startswith(nev) and prices[s][0]!='ERR']
sold=[s for s,r in last.items() if live(r) and s not in prices]
hold=[s for s in new if prices[s][1]<CFG.get('min_photos',8)]
today=datetime.date.today()
def age(d):
    for f in('%m/%d/%Y','%Y-%m-%d','%m/%d/%y','%m/%d'):
        try:
            x=datetime.datetime.strptime(d,f).date()
            return (today-(x if x.year>1900 else x.replace(year=today.year))).days
        except: pass
    return None
old=[(s,age(r['Date'])) for s,r in last.items() if live(r) and s in prices and (age(r['Date']) or 0)>=30]
soon=[(s,age(r['Date'])) for s,r in last.items() if live(r) and s in prices and 21<=(age(r['Date']) or 0)<30]
print('NEW on site (build + post):',[s for s in new if s not in hold]);print('HOLD (few photos):',hold)
print('SOLD/removed (mark sold):',sold);print('30+ days (relist):',old);print('reach 30 days within 9 days:',soon)
if len(sys.argv)>1:
    fb=json.load(open(sys.argv[1]));print('FB scan:',len(fb),'listings. Match each FB price to prices.json by title+stock; any mismatch = price change -> relist.')
print('Note: compare tracker price notes / FB prices against prices.json to find PRICE CHANGES (tracker Notes should carry the posted price).')
