# Step 2: download every car's page (VDP) into work/vdp/<stock>.html. Skips pages already saved (use --refresh to redo).
# Usage: python3 scripts/fetch_vdps.py [stock ...]    (no args = every car in work/site_inventory.json)
import json,os,sys,subprocess,time
CFG=json.load(open(os.environ.get('FBSP_CONFIG','config.json')))
inv=json.load(open(os.path.join(CFG['work_dir'],'site_inventory.json')))
os.makedirs(CFG['vdp_dir'],exist_ok=True)
args=[a for a in sys.argv[1:] if not a.startswith('--')]; refresh='--refresh' in sys.argv
base=CFG['site_url'].rstrip('/')
for stock in (args or inv):
    if stock not in inv: print('not on site:',stock); continue
    f=os.path.join(CFG['vdp_dir'],stock.replace('/','_')+'.html')
    if os.path.exists(f) and os.path.getsize(f)>20000 and not refresh: continue
    subprocess.run(['curl','-s','-m','60','-L',base+inv[stock]['link'],'-o',f]); time.sleep(1)
    print(stock,os.path.getsize(f))
