import json,sys,math
O=json.loads(open('/home/claude/rv/objects.js').read().split('=',1)[1].rstrip(';\n'))
res={}
for k in O:
    E=[l.split() for l in open(f'{k}.txt') if l.strip()]
    els=[]
    for e in E:
        d=dict(m=e[0],l=float(e[1]),t=float(e[2]),w=float(e[3]),h=float(e[4]),r=float(e[5]),fx='fx' in e[6:],c=None)
        for x in e[6:]:
            if x.startswith('c:'): d['c']=[float(v) for v in x[2:].split(',')]
        els.append(d)
    out=[];used=set()
    for i,b in enumerate(O[k]):
        cx,cy=b['x']+b['w']/2,b['y']+b['h']/2
        dist,j=min((math.hypot(cx-(e['l']+e['w']/2),cy-(e['t']+e['h']/2)),j) for j,e in enumerate(els) if j not in used)
        used.add(j);out.append(els[j])
    res[k]=out
json.dump(res,open('map.json','w'))
for k,v in res.items(): print(k,len(v),' '.join(e['m'] for e in v if not e['m'].startswith('TEXT')))
