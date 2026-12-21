import json,glob,re,math,sys
import numpy as np,cv2
from PIL import Image
from rembg import new_session,remove
SESS=new_session('isnet-general-use')
R='/home/claude/ravensmoor'
X3='/mnt/user-data/uploads/Nouvelles images fois 3/'
NAME={'salle':'Salle à manger','fumoir':'Fumoir','boudoir':'Boudoir','office':'Office','orangerie':'Orangerie','ecuries':'Ecuries','garage':'Garage','pont':'Pont','chapelle':'Chapelle','glaciere':'Glacière','pavillon':'Pavillon de chasse','domestiques':'Quartiers des domestiques','verger':'Verger','labyrinthe':'Labyrinthe','abbaye':"Ruines de L'Abbaye",'pigeonnier':'Pigeonnier'}
FILEKEY={'03':'salle','05':'fumoir','06':'boudoir','08':'office','11':'orangerie','13':'ecuries','14':'garage','15':'pont','16':'chapelle','18':'glaciere','19':'pavillon','23':'domestiques','24':'verger','25':'labyrinthe','27':'abbaye','28':'pigeonnier'}
BG={'salle':'salle_manger'}
comps={}
for f in glob.glob('/home/claude/comp/*.png'):
  m=re.search(r'#U2013 (\d\d) ',f); comps[FILEKEY[m.group(1)]]=f
only=sys.argv[1:] or sorted(NAME)
for key in only:
  comp=np.asarray(Image.open(comps[key]).convert('RGB'))
  big=np.asarray(Image.open(X3+NAME[key]+'.png').convert('RGB'))
  S=big.shape[1]/comp.shape[1]
  chk=cv2.resize(big,(comp.shape[1],comp.shape[0]),interpolation=cv2.INTER_AREA)
  dd=np.median(cv2.absdiff(chk,comp).max(2))
  bg=np.asarray(Image.open(f"{R}/design/rooms_new/{BG.get(key,key)}_bg.png").convert('RGB'))
  F=json.load(open(f"{R}/design/canva_work/{key}_final.json"))
  H,W=comp.shape[:2]
  d=cv2.GaussianBlur(cv2.absdiff(comp,bg).max(2),(3,3),0)
  polys=[]
  for n,L,T,w,h,rot,op in F:
    cx,cy=L+w/2,T+h/2;a=math.radians(rot);pts=[]
    for dx,dy in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)):
      pts.append((cx+dx*math.cos(a)-dy*math.sin(a),cy+dx*math.sin(a)+dy*math.cos(a)))
    polys.append(np.array(pts))
  def pmask(i,h,w,s):
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.round(polys[i]*s).astype(np.int32)],1);return m
  pm1=[pmask(i,H,W,1) for i in range(len(F))]
  nrect=0
  for i in range(len(F)):
    above=np.zeros((H,W),np.uint8)
    for p2 in pm1[i+1:]:above|=p2
    ys,xs=np.nonzero(pm1[i]);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    own=pm1[i][y0:y1,x0:x1]&(1-above[y0:y1,x0:x1])
    m=((d[y0:y1,x0:x1]>12)&(own>0)).astype(np.uint8)
    k=max(3,int(min(x1-x0,y1-y0)*0.06)|1)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((k,k),np.uint8))
    ff=np.pad(m,1);mk=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8);cv2.floodFill(ff,mk,(0,0),2);m=(ff[1:-1,1:-1]!=2).astype(np.uint8)&own
    n_,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n_>1:
      bg_=st[1:,4].max();m=np.isin(lab,[j for j in range(1,n_) if st[j,4]>=0.15*bg_]).astype(np.uint8)
    cov=m.sum()/max(1,own.sum())
    # zone ×3
    X0,Y0,X1,Y1=int(x0*S),int(y0*S),int(x1*S),int(y1*S)
    crop=big[Y0:Y1,X0:X1].copy()
    own3=cv2.resize(own,(X1-X0,Y1-Y0),interpolation=cv2.INTER_NEAREST)
    m3=cv2.resize(m,(X1-X0,Y1-Y0),interpolation=cv2.INTER_NEAREST)
    gm=np.full(crop.shape[:2],cv2.GC_BGD,np.uint8)
    if cov>=0.12:
      gm[own3>0]=cv2.GC_PR_BGD;gm[(m3>0)&(own3>0)]=cv2.GC_PR_FGD
      core=cv2.erode(m3,np.ones((9,9),np.uint8));gm[(core>0)&(own3>0)]=cv2.GC_FGD
      prev=cv2.GaussianBlur(cv2.resize((m*255).astype(np.uint8),(X1-X0,Y1-Y0)),(5,5),0);prev=np.where(prev>110,np.clip((prev.astype(int)-110)*2,0,255),0).astype(np.uint8)
    else:
      nrect+=1
      gm[own3>0]=cv2.GC_PR_FGD
      hh,ww=gm.shape;sub=gm[int(hh*.35):int(hh*.65),int(ww*.35):int(ww*.65)];sub[sub==cv2.GC_PR_FGD]=cv2.GC_FGD
      prev=(own3*255).astype(np.uint8)
    a=prev
    if cov<0.12:
     try:
      bgd=np.zeros((1,65),np.float64);fgd=np.zeros((1,65),np.float64)
      cv2.grabCut(cv2.cvtColor(crop,cv2.COLOR_RGB2BGR),gm,None,bgd,fgd,4,cv2.GC_INIT_WITH_MASK)
      g=((gm==cv2.GC_FGD)|(gm==cv2.GC_PR_FGD)).astype(np.uint8)
      if g.sum()>=0.12*own3.sum(): a=cv2.GaussianBlur(g*255,(3,3),0)
     except Exception: pass
    try:
      ra=np.asarray(remove(Image.fromarray(crop),session=SESS,only_mask=True)).astype(np.uint8)
      lim=cv2.dilate(own3,np.ones((7,7),np.uint8))
      ra=(ra.astype(np.float32)*lim).astype(np.uint8)
      n3,lab3,st3,_=cv2.connectedComponentsWithStats((ra>128).astype(np.uint8))
      if n3>1:
        mx=st3[1:,4].max();keep=np.isin(lab3,[j for j in range(1,n3) if st3[j,4]>=0.08*mx]);ra=np.where(cv2.dilate(keep.astype(np.uint8),np.ones((5,5),np.uint8))>0,ra,0).astype(np.uint8)
      if (ra>128).sum()>=0.10*own3.sum(): a=ra
      else: nrect+=1
    except Exception as ex: print('rembg fail',key,i,ex)
    ys2,xs2=np.nonzero(a>20);cy0,cy1,cx0,cx1=ys2.min(),ys2.max()+1,xs2.min(),xs2.max()+1
    im=Image.fromarray(np.dstack([crop,a])[cy0:cy1,cx0:cx1],'RGBA')
    sc=90/max(im.size);im=im.resize((max(1,round(im.size[0]*sc)),max(1,round(im.size[1]*sc))),Image.LANCZOS)
    t=Image.new('RGBA',(96,96),(0,0,0,0));t.paste(im,((96-im.size[0])//2,(96-im.size[1])//2),im)
    t.save(f"{R}/assets/thumbs/{key}_{i}.webp",quality=92)
  print(key,big.shape,'diff',dd,'grabcut',nrect)
