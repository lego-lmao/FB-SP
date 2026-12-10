# Step E: compare the website (work/prices.json) with LISTING_TRACKER.csv (and optionally the Facebook scan).
# Prints the daily-check to-do list: NEW, HOLD (with reason), PRICE CHANGES, SOLD, 30+ day relists, coming up on 30 days.
# Usage: python3 scripts/compare.py [fb_scan.json]   fb_scan.json = list of {t,p,s,d,c} from fb_selling_scan.js (optional)
# Price changes need the posted price in the tracker Notes (e.g. "posted $21,995"); add_tracker_row.py --price does this.
import json,csv,os,sys,re,datetime
CFG=json.load(open(os.environ.get('FBSP_CONFIG','config.json')))
prices=json.load(open(os.path.join(CFG['work_dir'],'prices.json')))
rows=list(csv.DictReader(open(CFG['tracker_path'],newline='',encoding='utf-8-sig')))
last={}  # latest row per stock (tracker is append-only, newest last)
for r in rows:
    if r['Stock'] and r['Stock'] not in ('PICCOLO','PILOT'): last[r['Stock']]=r
live=lambda r:r['Status'].startswith(('Listed','Relisted'))and 'REJECTED' not in r['Status']and 'PAUSED' not in r['Status']
nev=tuple(CFG.get('never_post_prefixes',[]))
minph=CFG.get('min_photos',8)
ok=lambda s:prices[s][0]!='ERR'
def posted_price(r):
    m=re.findall(r'\$\s?([\d,]+)',r.get('Notes',''))
    return int(m[-1].replace(',','')) if m else None
new,hold,unread=[],[],[]
for s in prices:
    if s in last or s.startswith(nev): continue
    if not ok(s): unread.append(f"{s} ({prices[s][1]})"); continue
    if not prices[s][0]: hold.append(f"{s} (no price)")
    elif prices[s][1]<minph: hold.append(f"{s} ({prices[s][1]} photos)")
    else: new.append(s)
sold=[s for s,r in last.items() if live(r) and s not in prices]
changes=[]
for s,r in last.items():
    if live(r) and s in prices and ok(s) and prices[s][0]:
        p=posted_price(r)
        if p and p!=prices[s][0]: changes.append(f"{s} ${p:,} -> ${prices[s][0]:,}")
today=datetime.date.today()
def age(d):
    for f in('%m/%d/%Y','%Y-%m-%d','%m/%d/%y','%m/%d'):
        try:
            x=datetime.datetime.strptime(d.strip()[:10],f).date()
            return (today-(x if x.year>1900 else x.replace(year=today.year))).days
        except: pass
    return None
old=[(s,age(r['Date'])) for s,r in last.items() if live(r) and s in prices and (age(r['Date']) or 0)>=30]
soon=[(s,age(r['Date'])) for s,r in last.items() if live(r) and s in prices and 21<=(age(r['Date']) or 0)<30]
nodate=[s for s,r in last.items() if live(r) and age(r['Date']) is None]
print('NEW on site (build + post):',new)
print('HOLD (not ready to post):',hold)
print('PRICE CHANGES (relist at new price):',changes)
print('SOLD/removed from site (mark sold):',sold)
print('30+ days (relist):',old)
print('reach 30 days within 9 days:',soon)
if unread: print('COULD NOT READ (re-download with fetch_vdps.py --refresh):',unread)
if nodate: print('CHECK: tracker rows with an unreadable Date:',nodate)
nop=[s for s,r in last.items() if live(r) and s in prices and posted_price(r) is None]
if nop: print('CHECK: live cars with no posted price in Notes (compare with the Facebook price by eye):',nop)
if len(sys.argv)>1:
    fb=json.load(open(sys.argv[1])); print('FB scan:',len(fb),'listings. Any Facebook price not matching prices.json for that car = price change -> relist.')
