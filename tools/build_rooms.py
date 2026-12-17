import json,sys,glob,re,math,unicodedata
import numpy as np, cv2
from PIL import Image
R='/home/claude/ravensmoor'
sys.path.insert(0,R+'/tools')
from new_places_objects import PLACES
from extra_names import FIX_FR, EN as EXTRA_EN
def norm(s):
  s=unicodedata.normalize('NFKD',s.lower()); return ''.join(c for c in s if not unicodedata.combining(c))
FILEKEY={'03':'salle','05':'fumoir','06':'boudoir','08':'office','11':'orangerie','13':'ecuries','14':'garage','15':'pont','16':'chapelle','18':'glaciere','19':'pavillon','23':'domestiques','24':'verger','25':'labyrinthe','27':'abbaye','28':'pigeonnier'}
BG={'salle':'salle_manger'}
PL={('salle' if p['id']=='salle_manger' else p['id']):p for p in PLACES}
comps={}
for f in glob.glob('/home/claude/comp/*.png'):
  m=re.search(r'#U2013 (\d\d) ',f); comps[FILEKEY[m.group(1)]]=f
OBJ={};PAT={};NAMES={}
for key,cf in sorted(comps.items()):
  comp=np.asarray(Image.open(cf).convert('RGB'))
  bg=np.asarray(Image.open(f"{R}/design/rooms_new/{BG.get(key,key)}_bg.png").convert('RGB'))
  F=json.load(open(f"{R}/design/canva_work/{key}_final.json"))
  diff=(np.abs(comp.astype(int)-bg.astype(int)).max(2)>22).astype(np.uint8)
  H,W=diff.shape
  polys=[]
  for n,L,T,w,h,rot,op in F:
    cx,cy=L+w/2,T+h/2;a=math.radians(rot)
    pts=[]
    for dx,dy in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
      pts.append((cx+dx*math.cos(a)-dy*math.sin(a),cy+dx*math.sin(a)+dy*math.cos(a)))
    pm=np.zeros((H,W),np.uint8);cv2.fillPoly(pm,[np.round(np.array(pts)).astype(np.int32)],1)
    polys.append((pts,pm))
  Image.fromarray(comp).save(f"{R}/assets/rooms/{key}.jpg",quality=86)
  objs=[];pats=[];names=[]
  for i,(o,(pts,pm)) in enumerate(zip(F,polys)):
    n=FIX_FR.get(o[0],o[0])
    p=PL[key];hit=[q for q in p['objs'] if norm(q[0])==norm(n)] or [q for q in p['objs'] if norm(n) in norm(q[0])]
    if hit and n not in EXTRA_EN: fr,en=hit[0][0],hit[0][1]
    else: fr,en=n,EXTRA_EN[n]
    names.append((fr,en))
    xs=[q[0] for q in pts];ys=[q[1] for q in pts]
    x0,y0,x1,y1=max(0,min(xs)),max(0,min(ys)),min(W,max(xs)),min(H,max(ys))
    objs.append(dict(x=round(x0,1),y=round(y0,1),w=round(x1-x0,1),h=round(y1-y0,1)))
    above=np.zeros((H,W),np.uint8)
    for _,pm2 in polys[i+1:]: above|=pm2
    own=cv2.dilate(pm,np.ones((5,5),np.uint8))
    m=(own&cv2.dilate(diff,np.ones((3,3),np.uint8))&(1-above))
    m=cv2.dilate(m,np.ones((3,3),np.uint8))&own&(1-above)
    px0,py0=int(max(0,math.floor(x0)-3)),int(max(0,math.floor(y0)-3));px1,py1=int(min(W,math.ceil(x1)+3)),int(min(H,math.ceil(y1)+3))
    pr=np.dstack([bg[py0:py1,px0:px1],(m[py0:py1,px0:px1]*255).astype(np.uint8)])
    Image.fromarray(pr,'RGBA').save(f"{R}/assets/patches/{key}_{i}.webp",quality=88)
    pats.append([px0,py0,px1-px0,py1-py0])
    # thumb: object pixels (own poly & diff), not covered
    tm=(pm&diff&(1-above)); 
    if tm.sum()<20: tm=pm&(1-above)
    if tm.sum()<20: tm=pm
    ys_,xs_=np.nonzero(tm);ty0,ty1,tx0,tx1=ys_.min(),ys_.max()+1,xs_.min(),xs_.max()+1
    cut=np.dstack([comp[ty0:ty1,tx0:tx1],(tm[ty0:ty1,tx0:tx1]*255).astype(np.uint8)])
    im=Image.fromarray(cut,'RGBA');s=88/max(im.size);im=im.resize((max(1,round(im.size[0]*s)),max(1,round(im.size[1]*s))),Image.LANCZOS)
    t=Image.new('RGBA',(96,96),(0,0,0,0));t.paste(im,((96-im.size[0])//2,(96-im.size[1])//2),im)
    t.save(f"{R}/assets/thumbs/{key}_{i}.webp",quality=90)
  OBJ[key]=objs;PAT[key]=pats;NAMES[key]=names
  print(key,len(objs))
json.dump(dict(OBJ=OBJ,PAT=PAT,NAMES=NAMES),open('/home/claude/tools2/new_rooms.json','w'),ensure_ascii=False)
