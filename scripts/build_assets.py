import re,json,sys,os,urllib.request
# Generic FBSP asset builder. Reads config.json (see config.example.json).
CFG=json.load(open(os.environ.get('FBSP_CONFIG','config.json')))
pat=re.compile(CFG['photo_url_regex'])
def ld(h):
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
        try:
            j=json.loads(m.group(1))
        except: continue
        if isinstance(j,dict) and 'vehicleIdentificationNumber' in j: return j
def num(v):
    # site data may be 21995, "21995.00" or "21,995" -> int; missing/blank -> None
    if isinstance(v,dict): v=v.get('value')
    if v is None: return None
    v=re.sub(r'[^0-9.]','',str(v))
    return int(float(v)) if v else None
JUNK=('License Plate','Radio data system')
class Hold(Exception): pass  # car can't be posted yet (no price, no mileage, too few photos)
def photos(h):
    ms=[(m.start(),m.group()) for m in pat.finditer(h)]
    if not ms: return []
    cl=[];cur=[ms[0]]
    for a,b in zip(ms,ms[1:]):
        if b[0]-a[0]<600: cur.append(b)
        else: cl.append(cur);cur=[b]
    cl.append(cur)
    big=max(cl,key=len)
    out=[];[out.append(u) for _,u in big if u not in out]
    return out
def feats(h):
    i=h.find("packages-options1'] = ")
    names=[]
    if i>0:
        try:
            j=json.JSONDecoder().raw_decode(h[i+len("packages-options1'] = "):])[0]
            names=[o['name'] for o in j['options'] if o['name'] and not any(x in o['name'] for x in JUNK)]
        except: pass
    return names
def build(stock):
    h=open(f"{CFG['vdp_dir']}/{stock}.html",errors='ignore').read()
    j=ld(h); name=j['name'].replace('Used ','')
    price=num((j.get('offers') or {}).get('price')); mi=num(j.get('mileageFromOdometer'))
    if not price: raise Hold("no price on the website")
    if mi is None: raise Hold("no mileage on the website")
    ext=j.get('color',''); itr=j.get('vehicleInteriorColor','')
    tr_raw=j.get('vehicleTransmission','') or ''
    tr=tr_raw.replace(' with Overdrive',''); eng=j.get('vehicleEngine','')
    dr=j.get('driveWheelConfiguration','').split('/')[-1].replace('Configuration','')
    dr={'FourWheelDrive':'4WD','AllWheelDrive':'AWD','FrontWheelDrive':'FWD','RearWheelDrive':'RWD'}.get(dr,dr)
    fe=j.get('fuelEfficiency',[]); mp=[f['value'] for f in fe if f.get('unitText')=='mpg']
    f=feats(h)[:5]
    ph=photos(h)
    d=f"{name} - {mi:,} miles - ${price:,}\n\n"
    d+=f"{eng}, {tr}, {dr}.\n\n" if eng else f"{tr}, {dr}.\n\n"
    d+=f"Stock #{stock} | VIN {j['vehicleIdentificationNumber']}\n\nWhy you'll like it:\n"
    d+=f"- {mi:,} miles, priced at ${price:,}\n- {eng or 'Strong powertrain'} with {dr}\n"
    if len(mp)>1: d+=f"- Up to {max(mp)} MPG highway\n"
    for x in f: d+=f"- {x}\n"
    d+="\n"+CFG['price_line']+"\n\n"+CFG['contact_line']+"\n"+CFG['dealer_line']
    return dict(stock=stock,name=name,price=price,mi=mi,ext=ext,int=itr,body=j.get('bodyType'),fuel=j.get('fuelType'),tr=tr,desc=d,photos=ph,tr_raw=tr_raw,make=j['brand']['name'],model=j['model'])
if __name__=='__main__':
    for s in sys.argv[1:]:
        try: r=build(s)
        except Hold as e: print(f"HOLD {s}: {e}"); continue
        if len(r['photos'])<CFG.get('min_photos',8):
            print(f"HOLD {s}: only {len(r['photos'])} photos (minimum {CFG.get('min_photos',8)})"); continue
        os.makedirs(f"{CFG['work_dir']}/ph/{s}",exist_ok=True);os.makedirs(f"{CFG['work_dir']}/desc",exist_ok=True)
        open(f"{CFG['work_dir']}/desc/{s}.txt",'w').write(r['desc'])
        for i,u in enumerate(r['photos'][:20],1):
            urllib.request.urlretrieve(u,f"{CFG['work_dir']}/ph/{s}/{i:02d}.jpg")
        tot=sum(os.path.getsize(f"{CFG['work_dir']}/ph/{s}/{f}") for f in os.listdir(f"{CFG['work_dir']}/ph/{s}"))
        print(s,r['name'],r['price'],r['mi'],r['ext'],'/',r['int'],r['body'],r['fuel'],'photos',len(r['photos']),tot//1024,'KB')
