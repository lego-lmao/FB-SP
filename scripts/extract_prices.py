# Step 3: read every saved car page -> work/prices.json  {stock:[price, photoCount, mileage, vin]} (JSON-LD + photo cluster)
import json,os,sys
sys.path.insert(0,os.path.dirname(__file__))
import build_assets as B
CFG=B.CFG; out={}
for fn in sorted(os.listdir(CFG['vdp_dir'])):
    if not fn.endswith('.html'): continue
    stock=fn[:-5]; h=open(os.path.join(CFG['vdp_dir'],fn),errors='ignore').read()
    try:
        j=B.ld(h); ph=B.photos(h)
        out[stock]=[int(float(j['offers']['price'])),len(ph),j['mileageFromOdometer']['value'],j['vehicleIdentificationNumber']]
    except Exception as e: out[stock]=['ERR',str(e)[:40]]
json.dump(out,open(os.path.join(CFG['work_dir'],'prices.json'),'w'));print(len(out),'cars')
