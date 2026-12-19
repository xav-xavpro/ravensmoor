import json,glob,re,math,sys
import numpy as np,cv2
from PIL import Image
R='/home/claude/ravensmoor'
FILEKEY={'03':'salle','05':'fumoir','06':'boudoir','08':'office','11':'orangerie','13':'ecuries','14':'garage','15':'pont','16':'chapelle','18':'glaciere','19':'pavillon','23':'domestiques','24':'verger','25':'labyrinthe','27':'abbaye','28':'pigeonnier'}
BG={'salle':'salle_manger'}
comps={}
for f in glob.glob('/home/claude/comp/*.png'):
  m=re.search(r'#U2013 (\d\d) ',f); comps[FILEKEY[m.group(1)]]=f
only=sys.argv[1:] or sorted(comps)
for key in only:
  comp=np.asarray(Image.open(comps[key]).convert('RGB'))
  bg=np.asarray(Image.open(f"{R}/design/rooms_new/{BG.get(key,key)}_bg.png").convert('RGB'))
  F=json.load(open(f"{R}/design/canva_work/{key}_final.json"))
  H,W=comp.shape[:2]
  d=cv2.absdiff(comp,bg).max(2)
  d=cv2.GaussianBlur(d,(3,3),0)
  polys=[]
  for n,L,T,w,h,rot,op in F:
    cx,cy=L+w/2,T+h/2;a=math.radians(rot);pts=[]
    for dx,dy in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
      pts.append((cx+dx*math.cos(a)-dy*math.sin(a),cy+dx*math.sin(a)+dy*math.cos(a)))
    pm=np.zeros((H,W),np.uint8);cv2.fillPoly(pm,[np.round(np.array(pts)).astype(np.int32)],1);polys.append(pm)
  for i,pm in enumerate(polys):
    above=np.zeros((H,W),np.uint8)
    for p2 in polys[i+1:]:above|=p2
    ys,xs=np.nonzero(pm);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    sub=d[y0:y1,x0:x1];own=pm[y0:y1,x0:x1]&(1-above[y0:y1,x0:x1])
    m=((sub>12)&(own>0)).astype(np.uint8)
    k=max(3,int(min(x1-x0,y1-y0)*0.06)|1)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((k,k),np.uint8))
    # remplir les trous
    ff=m.copy();h_,w_=ff.shape;mk=np.zeros((h_+2,w_+2),np.uint8)
    ff=np.pad(ff,1);mk=np.zeros((h_+4,w_+4),np.uint8);cv2.floodFill(ff,mk,(0,0),2);m=((ff[1:-1,1:-1]!=2)).astype(np.uint8)&own
    # garder les grosses composantes
    n_,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n_>1:
      big=st[1:,4].max();keep=[j for j in range(1,n_) if st[j,4]>=0.15*big];m=np.isin(lab,keep).astype(np.uint8)
    cov=m.sum()/max(1,own.sum())
    crop=comp[y0:y1,x0:x1]
    if cov<0.12:  # objet déjà dans le décor : vignette rectangulaire
      alpha=(own*255).astype(np.uint8)
    else:
      alpha=cv2.GaussianBlur((m*255).astype(np.uint8),(3,3),0)
    ys2,xs2=np.nonzero(alpha>20);cy0,cy1,cx0,cx1=ys2.min(),ys2.max()+1,xs2.min(),xs2.max()+1
    im=Image.fromarray(np.dstack([crop,alpha])[cy0:cy1,cx0:cx1],'RGBA')
    s=90/max(im.size);im=im.resize((max(1,round(im.size[0]*s)),max(1,round(im.size[1]*s))),Image.LANCZOS)
    t=Image.new('RGBA',(96,96),(0,0,0,0));t.paste(im,((96-im.size[0])//2,(96-im.size[1])//2),im)
    t.save(f"{R}/assets/thumbs/{key}_{i}.webp",quality=92)
  print(key)
