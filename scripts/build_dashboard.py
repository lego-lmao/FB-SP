#!/usr/bin/env python3
"""Build a personal stats dashboard (single HTML file) from your LISTING_TRACKER.csv.
Usage: python build_dashboard.py LISTING_TRACKER.csv [--site-total N] [--live N] [--out dashboard.html]
Optional: --clicks clicks.csv (columns: group,clicks_per_day_low,clicks_per_day_high)
Everything stays on your computer; nothing is uploaded."""
import csv, re, json, argparse, collections, html
p = argparse.ArgumentParser()
p.add_argument('tracker'); p.add_argument('--site-total', type=int); p.add_argument('--live', type=int)
p.add_argument('--clicks'); p.add_argument('--out', default='dashboard.html'); p.add_argument('--name', default='My')
a = p.parse_args()
rows = list(csv.DictReader(open(a.tracker, encoding='utf-8-sig')))
def cat(s):
    s = s.lower()
    if any(w in s for w in ('rejected', 'paused', 'duplicate')): return 'issues'
    if s.startswith(('listed', 'reposted', 'relisted')): return 'posted'
    if 'sold' in s: return 'sold'
    if 'price fixed' in s and 'files only' not in s: return 'price'
    if 'hold' in s: return 'held'
import datetime
def day(d):  # tracker dates may be 2026-12-10, 12/10/2026 or 12/10/26 -> 2026-12-10 so days sort correctly
    for f in ('%Y-%m-%d', '%m/%d/%Y', '%m/%d/%y'):
        try: return datetime.datetime.strptime(d.strip()[:10], f).strftime('%Y-%m-%d')
        except ValueError: pass
    return d.strip()[:10]
daily = collections.defaultdict(collections.Counter)
for r in rows:
    c = cat(r['Status'])
    if c: daily[day(r['Date'])][c] += 1
days = sorted(daily)
tot = collections.Counter()
for d in days: tot.update(daily[d])
clicks = []
if a.clicks:
    clicks = [dict(group=r['group'], lo=float(r['clicks_per_day_low']), hi=float(r['clicks_per_day_high'])) for r in csv.DictReader(open(a.clicks))]
data = dict(days=days, posted=[daily[d]['posted'] for d in days], issues=[daily[d]['issues'] for d in days],
            tot=tot, site=a.site_total, live=a.live, clicks=clicks, name=a.name)
page = '''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>FBSP stats</title>
<style>body{font:14px system-ui;margin:0;padding:16px;max-width:900px;margin:auto;background:#fafafa;color:#222}
.k{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px}.c{background:#fff;border:1px solid #ddd;border-radius:8px;padding:12px;margin:10px 0}
.k b{display:block;font-size:30px}.bar{height:14px;background:#ddd;border-radius:7px;overflow:hidden}.bar i{display:block;height:100%;background:#4a7bd0}
svg{width:100%}</style><h1 id=t></h1><div class=k id=k></div><div class=c id=cov hidden></div>
<div class=c><b>Activity by day</b> (blue = posted, red = issues)<svg id=ch viewBox="0 0 800 220"></svg></div><div class=c id=cl hidden></div>
<script>const D=__DATA__;document.getElementById('t').textContent=D.name+' FBSP stats';
const K=[['posted','Posted or reposted'],['sold','Marked sold'],['price','Price fixes'],['held','On hold'],['issues','Rejections / pauses']];
document.getElementById('k').innerHTML=K.map(([k,l])=>'<div class=c><b>'+(D.tot[k]||0)+'</b>'+l+'</div>').join('');
if(D.site&&D.live!=null){const e=document.getElementById('cov');e.hidden=false;e.innerHTML='<b>Inventory coverage</b><br>Website: '+D.site+' | Live on Facebook: '+D.live+' | Still to post: '+(D.site-D.live)+'<div class=bar><i style="width:'+(100*D.live/D.site)+'%"></i></div>'}
const s=document.getElementById('ch'),n=D.days.length,m=Math.max(1,...D.posted,...D.issues),w=800/Math.max(n,1);
D.days.forEach((d,i)=>{[['posted','#4a7bd0'],['issues','#c0392b']].forEach(([k,c],j)=>{const h=D[k][i]/m*170;
const r=document.createElementNS('http://www.w3.org/2000/svg','rect');r.setAttribute('x',i*w+j*w*0.4+2);r.setAttribute('width',w*0.4);r.setAttribute('y',190-h);r.setAttribute('height',h);r.setAttribute('fill',c);
const t=document.createElementNS('http://www.w3.org/2000/svg','title');t.textContent=d+': '+D[k][i]+' '+k;r.appendChild(t);s.appendChild(r)});
if(i%Math.ceil(n/12)==0){const x=document.createElementNS('http://www.w3.org/2000/svg','text');x.setAttribute('x',i*w);x.setAttribute('y',210);x.setAttribute('font-size',10);x.textContent=d.slice(5);s.appendChild(x)}});
if(D.clicks.length){const e=document.getElementById('cl');e.hidden=false;e.innerHTML='<b>Clicks per day</b>'+D.clicks.map(c=>'<div>'+c.group.replace(/</g,'&lt;')+': '+(c.lo==c.hi?c.lo:c.lo+' to '+c.hi)+'</div>').join('')}
</script>'''
open(a.out, 'w', encoding='utf-8').write(page.replace('__DATA__', json.dumps(data)))
print('Wrote', a.out, '-', sum(tot.values()), 'tracker entries over', len(days), 'days')
