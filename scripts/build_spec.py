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
    try: r=build2.build(st)
    except build2.Hold as e: print(f"HOLD {st}: {e}"); continue
    if len(r['photos'])<CFG.get('min_photos',8): print(f"HOLD {st}: only {len(r['photos'])} photos"); continue
    b=(r['body'] or '').lower()
    # Facebook body styles: Coupe, Truck, Sedan, Hatchback, SUV, Convertible, Wagon, Minivan, Small Car, Other
    body=next((v for k,v in [('pickup','Truck'),('truck','Truck'),('minivan','Minivan'),('van','Minivan'),('convertible','Convertible'),
               ('cabriolet','Convertible'),('coupe','Coupe'),('hatch','Hatchback'),('wagon','Wagon'),('sedan','Sedan'),('suv','SUV'),
               ('sport utility','SUV'),('crossover','SUV')] if k in b),'Other')
    fu=(r['fuel'] or '').lower()
    fuel='Plug-in hybrid' if 'plug' in fu else 'Hybrid' if 'hybrid' in fu else 'Electric' if 'electric' in fu else 'Diesel' if 'diesel' in fu else 'Flex' if 'flex' in fu or 'e85' in fu else 'Gasoline'
    trans='Manual' if 'manual' in r['tr_raw'].lower() else 'Automatic'
    if body=='Other': print(f"CHECK {st}: body type '{r['body']}' not recognized, set to Other - pick the right one on the form")
    d=r['desc']
    year=r['name'][:4]
    model=r['name'][5:].replace(r['make'],'',1).strip() if r['name'][5:].startswith(r['make']) else r['name'][5:]
    spec=dict(year=year,make=r['make'],body=body,ext=col(r['ext'],'Gray'),int=col(r['int'],'Black'),fuel=fuel,trans=trans,model=model,miles=str(r['mi']),price=str(r['price']),desc=d)
    print(st,json.dumps({k:v for k,v in spec.items() if k!='desc'}))
    open(f"{CFG['work_dir']}/spec_{st}.json",'w').write(json.dumps(spec,ensure_ascii=True))
