import subprocess,time,re,json,os,sys
# Step 1 of the pipeline: list every car on the dealership site -> work/site_inventory.json {stock:{link,vin,make,model}}
# Works for dealer.com-style sites whose inventory page embeds JSON with "link","make","model","stockNumber","vin".
# Reads inventory_url (the used-inventory list URL ending in ?start=) from config.json. For other site types,
# have Claude adapt the regex below (inspect the page source) or use the dealer's CSV/vAuto feed instead.
CFG=json.load(open(os.environ.get('FBSP_CONFIG','config.json')))
BASE=CFG['inventory_url']
pat=re.compile(r'"link":"(/[^"]+?\.htm)","make":"((?:[^"\\]|\\.)*)","model":"((?:[^"\\]|\\.)*)",(?:"modelCode":"[^"]*",)?"stockNumber":"([^"]*)",(?:"trim":"((?:[^"\\]|\\.)*)",)?"uuid":"[^"]*","vin":"([^"]*)"')
out={};n=0
while True:
    h=''
    for _ in range(5):
        h=subprocess.run(['curl','-s','-m','45','-L',BASE+str(n)],capture_output=True).stdout.decode('utf-8','replace')
        if len(h)>50000: break
        time.sleep(10)
    ms=list(pat.finditer(h))
    if not ms: break
    for m in ms: out[m.group(4)]=dict(link=m.group(1),vin=m.group(6),make=m.group(2),model=m.group(3))
    print(n,len(ms),len(out),flush=True); n+=24; time.sleep(2)
json.dump(out,open(os.path.join(CFG['work_dir'],'site_inventory.json'),'w')); print('DONE',len(out))
