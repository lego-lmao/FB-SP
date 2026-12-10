import sys,json,re,build_assets as build2,os
CFG=build2.CFG
COL=['Black','White','Silver','Gray','Grey','Red','Blue','Green','Brown','Tan','Beige','Gold','Orange','Yellow','Purple','Burgundy']
def col(s,default):
    s=s.lower()
    if 'ebony' in s or 'onyx' in s or 'jet black' in s: return 'Black'
    if 'ivory' in s or 'cream' in s: return 'Beige'
    if 'tan' in s or 'cheetah' in s or 'camel' in s or 'acorn' in s or 'carmelo' in s: return 'Tan'
    if 'cherry' in s: return 'Red'
    if 'arctic gray' in s or 'carpathian grey' in s or 'gray' in s or 'grey' in s: return 'Gray'
    for c in COL:
        if c.lower() in s: return c
    return default
for st in sys.argv[1:]:
    r=build2.build(st)
    body={'SUV':'SUV','Sedan':'Sedan','Coupe':'Coupe','Truck':'Truck','Convertible':'Convertible'}.get(r['body'] or '','SUV')
    if 'Truck' in (r['body'] or ''): body='Truck'
    fuel='Diesel' if 'Diesel' in (r['fuel'] or '') else 'Gasoline'
    d=r['desc']
    d=re.sub(r'\n- Radio data system','',d)
    open(f"{CFG['work_dir']}/desc/{st}.txt",'w').write(d)
    year=r['name'][:4]
    model=r['name'][5:].replace(r['make'],'',1).strip() if r['name'][5:].startswith(r['make']) else r['name'][5:]
    spec=dict(year=year,make=r['make'],body=body,ext=col(r['ext'],'Gray'),int=col(r['int'],'Black'),fuel=fuel,trans='Automatic',model=model,miles=str(r['mi']),price=str(r['price']),desc=d)
    print(st,json.dumps({k:v for k,v in spec.items() if k!='desc'}))
    open(f"{CFG['work_dir']}/spec_{st}.json",'w').write(json.dumps(spec,ensure_ascii=True))
