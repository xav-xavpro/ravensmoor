import json,sys,re
# usage: scale.py room  -> ops json (resize+crop+position) pour agrandir à l'échelle de la salle à manger
room=sys.argv[1]; P=0.01; K=2.15; MN=40; MX=110; PW,PH=816,1456
prog=open('PROGRESS.md').read()
def ids_for(tag):
    m=re.search(r'^'+re.escape(tag)+r' ids: (.*)$',prog,re.M)
    return m.group(1).split() if m else None
items=[]
for f,tag in ((room+'.json',room),('bf_'+room+'.json','bf '+room)):
    try: spec=json.load(open(f))
    except FileNotFoundError: continue
    ids=ids_for(tag)
    if room=='boudoir' and tag=='boudoir':
        ids=re.search(r'Ids objets boudoir[^:]*: (.*)$',prog,re.M).group(1).split()
    if len(sys.argv)>2 and tag==room: ids=sys.argv[2].split()
    k=0
    for sh in spec['sheets']:
        for b,p in zip(sh['boxes'],sh['place']):
            if not p: continue
            fx,fy,fw,fh=b; fx-=P;fy-=P;fw+=2*P;fh+=2*P
            W=p[3]; S=W/fw; H=fh*S
            items.append(dict(id=ids[k] if ids and k<len(ids) else None,name=p[0],L=p[1],T=p[2],W=W,H=H,S=S,fx=fx,fy=fy))
            k+=1
    assert ids is None or k==len(ids),(tag,k,len(ids))
for i in items:
    m=max(i['W'],i['H']); m2=min(MX,max(MN,m*K)); f=m2/m
    cx=i['L']+i['W']/2; cy=i['T']+i['H']/2
    i['W']*=f;i['H']*=f;i['S']*=f;i['cx']=cx;i['cy']=cy;i['cx0']=cx;i['cy0']=cy
# légère répulsion pour limiter les superpositions créées par l'agrandissement
for it in range(60):
    moved=False
    for a in items:
        for b in items:
            if a is b: continue
            ox=(a['W']+b['W'])/2-abs(a['cx']-b['cx']); oy=(a['H']+b['H'])/2-abs(a['cy']-b['cy'])
            if ox>0 and oy>0 and ox*oy>0.15*min(a['W']*a['H'],b['W']*b['H']):
                if ox<oy: d=ox/2*(1 if a['cx']>=b['cx'] else -1); a['cx']+=d*0.5
                else: d=oy/2*(1 if a['cy']>=b['cy'] else -1); a['cy']+=d*0.5
                moved=True
    for a in items:
        for c,o,s,lim in (('cx','cx0','W',PW),('cy','cy0','H',PH)):
            a[c]=max(a[o]-60,min(a[o]+60,a[c])); a[c]=max(a[s]/2+4,min(lim-a[s]/2-4,a[c]))
    if not moved: break
ops=[];rep=[]
for i in items:
    L=round(i['cx']-i['W']/2,1);T=round(i['cy']-i['H']/2,1)
    rep.append((i['name'],round(i['W']),round(i['H']),L,T))
    if not i['id']: continue
    ops+= [dict(type='resize_element',locator_id='PBPm9FXpqZzn8wRW-'+i['id'],width=round(i['W'],1),height=round(i['H'],1),preserve_aspect_ratio=False),
           dict(type='crop_media',locator_id='PBPm9FXpqZzn8wRW-'+i['id'],left=round(-i['fx']*i['S'],1),top=round(-i['fy']*i['S'],1),width=round(i['S'],1),height=round(i['S'],1)),
           dict(type='position_element',locator_id='PBPm9FXpqZzn8wRW-'+i['id'],left=L,top=T)]
json.dump(ops,open(f'/tmp/ops_{room}.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(rep,open(f'scaled_{room}.json','w'),ensure_ascii=False)
print(room,len(items),'ids manquants:',sum(1 for i in items if not i['id']),'ops',len(ops))
