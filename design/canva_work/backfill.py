import json,random,sys
P=json.load(open('backfill_plan.json'))
MEDIA={'S1':'MAHdLEsCCnc','S2':'MAHdLEbvTtw','S3':'MAHdLOq2yb0','S4':'MAHdLKKk-es','S5':'MAHdLKXjSBs','S6':'MAHdLNjxwOA','S7':'MAHdLK2ZCyc','S8':'MAHdLD0F0xo','S9':'MAHdLE59C8E','S10':'MAHdLHR1a04'}
B={k:json.load(open(f'{k}_boxes.json')) for k in MEDIA}
pav=json.load(open('pav_boxes.json')); ver=json.load(open('verger_boxes.json')); dom=json.load(open('dom_boxes.json'))
e1=json.load(open('extras1_boxes.json')); e2=json.load(open('extras2_boxes.json'))
gl=json.load(open('glaciere.json'))['sheets'][0]['boxes']; fu=json.load(open('fumoir.json'))['sheets'][0]['boxes']
R={'pav':('MAHdKQ0CXS0',pav),'ver':('MAHdKfE9_98',ver),'dom':('MAHdKTvGgHs',dom),'e1':('MAHdLKRJ0mY',e1),'e2':('MAHdLNuFYG0',e2),'gl':('MAHdKcZrSwQ',gl),'fu':('MAHdKPtVcVw',fu)}
def sheet(k,rng): return [(MEDIA[k],B[k][i],P[k][i][1]) for i in rng]
def reuse(k,i,name): return (R[k][0],R[k][1][i],name)
ROOMS={
'salle':('DAHdJk5bWJA',['salleA.json'],sheet('S1',range(0,8))+[reuse('pav',10,'Un chat endormi'),reuse('gl',15,'Une cloche à fromage'),reuse('fu',1,'Une boîte à cigares')]),
'boudoir':('DAHdKI7KzxQ',['boudoir.json'],sheet('S1',range(8,16))+[reuse('pav',12,'Un pékinois en porcelaine'),reuse('pav',13,'Un coffret à bijoux'),reuse('pav',14,'Une broche en camée'),reuse('pav',15,'Un miroir à main'),reuse('ver',14,'Un carnet de bal'),reuse('e1',4,'Une lettre cachetée')]),
'fumoir':('DAHdKHPSxSo',['fumoir.json'],sheet('S2',range(0,13))+[reuse('pav',11,'Un chapeau melon')]),
'office':('DAHdKGJDnu0',['office.json'],sheet('S3',range(0,13))+[reuse('dom',15,'Une souris')]),
'orangerie':('DAHdKJckiEA',['orangerie.json'],sheet('S4',range(0,12))+[reuse('ver',13,'Un escargot'),reuse('ver',15,'Une bobine de raphia')]),
'ecuries':('DAHdKKxshcc',['ecuries.json'],sheet('S5',range(0,14))),
'garage':('DAHdKNsV2a8',['garage.json'],sheet('S6',range(0,13))),
'pont':('DAHdKTmt_SE',['pont.json'],sheet('S6',range(13,16))+sheet('S7',range(0,11))),
'chapelle':('DAHdKRdsErg',['chapelle.json'],sheet('S7',range(11,16))+sheet('S8',range(0,7))),
'glaciere':('DAHdKawbxBw',['glaciere.json'],sheet('S8',range(7,16))+sheet('S9',range(0,3))),
'pavillon':('DAHdKSxADyc',['pavillon.json'],sheet('S2',range(13,16))+sheet('S5',range(14,16))+sheet('S9',range(3,16))+[reuse('e2',15,"Une chope d'étain"),reuse('e1',10,'Une clé ancienne')]),
'domestiques':('DAHdKWMsT7M',['domestiques.json'],sheet('S3',range(13,16))+sheet('S10',range(0,11))),
'verger':('DAHdKQCOkgI',['verger.json'],sheet('S4',range(12,16))+sheet('S10',range(11,16))+[reuse('e1',1,'Un papillon bleu'),reuse('e1',6,'Une coccinelle'),reuse('e2',5,'Une libellule'),reuse('e2',6,'Un gland'),reuse('e2',3,'Une grenouille')]),
}
room=sys.argv[1]; did,specs,items=ROOMS[room]
occ=[]
for f in specs:
  for sh in json.load(open(f))['sheets']:
    for p in sh['place']:
      if p: occ.append((p[1],p[2]))
rng=random.Random(room)
cands=[(x,y) for x in range(50,760,55) for y in range(330,1400,55)]
rng.shuffle(cands)
pos=[]
for c in cands:
  if all(abs(c[0]-o[0])>45 or abs(c[1]-o[1])>45 for o in occ+pos): pos.append(c)
  if len(pos)==len(items): break
sheets={}
for (m,b,n),(x,y) in zip(items,pos):
  fw,fh=b[2],b[3]; W=round(26*min(1,fw/fh)/1 if fh>fw else 26) if True else 26
  W=26 if fw>=fh else max(12,round(26*fw/fh))
  sheets.setdefault(m,{'media':m,'boxes':[],'place':[]})
  sheets[m]['boxes'].append(b); sheets[m]['place'].append([n,x,y,W])
spec={'page':'PBPm9FXpqZzn8wRW','sheets':list(sheets.values())}
json.dump(spec,open(f'bf_{room}.json','w'),ensure_ascii=False)
print(did,len(items))
