# Step K: add one row to LISTING_TRACKER.csv (append only, CRLF, all fields quoted). Backs the tracker up first.
# Usage: python3 scripts/add_tracker_row.py STOCK "VEHICLE" STATUS DATE GROUPS "NOTES" [--price 21995]
#   DATE as YYYY-MM-DD (e.g. 2026-12-10). --price adds "posted $21,995" to Notes so the daily check can spot price changes.
# Tracker path comes from config.json (tracker_path). FBSP_TRACKER=<file> overrides it.
import csv,sys,io,os,json,shutil,datetime
args=sys.argv[1:]; price=None
if '--price' in args:
    i=args.index('--price'); price=args[i+1]; del args[i:i+2]
if len(args)!=6: sys.exit('Need 6 values: STOCK VEHICLE STATUS DATE GROUPS NOTES (use "" for an empty one)')
if price:
    p=int(float(price.replace(',','').replace('$','')))
    args[5]=(args[5]+'; ' if args[5] else '')+f'posted ${p:,}'
f=os.environ.get('FBSP_TRACKER') or json.load(open(os.environ.get('FBSP_CONFIG','config.json')))['tracker_path']
raw=open(f,'rb').read().decode('utf-8')
bdir=os.path.join(os.path.dirname(os.path.abspath(f)),'backups'); os.makedirs(bdir,exist_ok=True)
bak=os.path.join(bdir,f"LISTING_TRACKER_{datetime.date.today():%Y-%m-%d}.csv")
if not os.path.exists(bak): shutil.copy2(f,bak)   # one backup per day, taken before the first change
if not raw.endswith('\r\n'): raw+='\r\n'
buf=io.StringIO(); csv.writer(buf,quoting=csv.QUOTE_ALL,lineterminator='\r\n').writerow(args)
open(f,'wb').write((raw+buf.getvalue()).encode('utf-8'))
print('added',args[0],'| rows now',len(raw.splitlines()))
