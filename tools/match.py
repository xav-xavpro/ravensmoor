import json,sys,math
O=json.loads(open('/home/claude/rv/objects.js').read().split('=',1)[1].rstrip(';\n'))
k=sys.argv[1];E=[l.split() for l in open(f'/home/claude/cv/{k}.txt') if l.strip()]
els=[(e[0],float(e[1])+float(e[3])/2,float(e[2])+float(e[4])/2,float(e[3])*float(e[4])) for e in E]
out=[];used=set()
for i,b in enumerate(O[k]):
    cx,cy=b['x']+b['w']/2,b['y']+b['h']/2
    best=min(((math.hypot(cx-ex,cy-ey),m) for m,ex,ey,a in els if m not in used),default=(1e9,None))
    out.append((i,b['n'],best[1],round(best[0],1)))
    if best[0]<25: used.add(best[1])
for o in out: print(*o)
print('unused:',[e[0] for e in els if e[0] not in used])
