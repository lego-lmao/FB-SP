# Step D: read every saved car page -> work/prices.json
#   {stock: [price, photoCount, mileage, vin]}   price is null when the site shows no price (car is held)
#   {stock: ["ERR", reason]}                     page could not be read (re-download it with fetch_vdps.py --refresh)
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build_assets as B
CFG=B.CFG; out={}
for fn in sorted(os.listdir(CFG['vdp_dir'])):
    if not fn.endswith('.html'): continue
    stock=fn[:-5]; h=open(os.path.join(CFG['vdp_dir'],fn),errors='ignore').read()
    try:
        j=B.ld(h)
        if not j: raise ValueError('no vehicle data on page')
        out[stock]=[B.num((j.get('offers') or {}).get('price')),len(B.photos(h)),B.num(j.get('mileageFromOdometer')),j.get('vehicleIdentificationNumber','')]
    except Exception as e: out[stock]=['ERR',str(e)[:60]]
json.dump(out,open(os.path.join(CFG['work_dir'],'prices.json'),'w'))
bad=[s for s,v in out.items() if v[0]=='ERR']
print(len(out),'cars'+(f' | could not read: {bad}' if bad else ''))
