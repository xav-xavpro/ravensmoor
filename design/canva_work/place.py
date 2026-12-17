import json,sys
# usage: place.py spec.json stage(1|2) [ids.json]
spec=json.load(open(sys.argv[1])); stage=sys.argv[2]; page=spec['page']
P=0.01
items=[]
for sh in spec['sheets']:
  for b,p in zip(sh['boxes'],sh['place']):
    if p is None: continue
    fx,fy,fw,fh=b; fx-=P;fy-=P;fw+=2*P;fh+=2*P
    L,T,W=p[1],p[2],p[3]; rot=p[4] if len(p)>4 else 0
    S=W/fw; H=fh*S
    items.append(dict(name=p[0],media=sh['media'],L=L,T=T,S=S,W=W,H=H,fx=fx,fy=fy,rot=rot))
if stage=='1':
  ops=[dict(type='insert_fill',page_id=page,asset_type='image',asset_id=i['media'],alt_text=i['name'],left=round(i['L'],1),top=round(i['T'],1),width=round(i['S'],1),height=round(i['S'],1)) for i in items]
else:
  ids=json.load(open(sys.argv[3])) # list of locator ids in same order
  ops=[]
  for i,lid in zip(items,ids):
    ops.append(dict(type='resize_element',locator_id=lid,width=round(i['W'],1),height=round(i['H'],1),preserve_aspect_ratio=False))
    ops.append(dict(type='crop_media',locator_id=lid,left=round(-i['fx']*i['S'],1),top=round(-i['fy']*i['S'],1),width=round(i['S'],1),height=round(i['S'],1)))
    if i['rot']: ops.append(dict(type='rotate_element',locator_id=lid,rotation=i['rot']))
print(json.dumps(ops,ensure_ascii=False))
