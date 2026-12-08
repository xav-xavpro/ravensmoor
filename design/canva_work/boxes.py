import sys,json
from PIL import Image
import numpy as np
from scipy import ndimage
path,n=sys.argv[1],int(sys.argv[2])
im=Image.open(path).convert('RGBA'); W,H=im.size
a=np.array(im)[:,:,3]>40
lab,k=ndimage.label(a)
cells={}
for i,s in enumerate(ndimage.find_objects(lab)):
  area=(lab[s]==i+1).sum()
  if area<8: continue
  cy=(s[0].start+s[0].stop)/2; cx=(s[1].start+s[1].stop)/2
  c=(min(n-1,int(cy/H*n)),min(n-1,int(cx/W*n)))
  b=cells.get(c,[1e9,1e9,0,0])
  cells[c]=[min(b[0],s[1].start),min(b[1],s[0].start),max(b[2],s[1].stop),max(b[3],s[0].stop)]
out=[]
for r in range(n):
  for c in range(n):
    b=cells.get((r,c))
    out.append(None if b is None else [round(b[0]/W,3),round(b[1]/H,3),round((b[2]-b[0])/W,3),round((b[3]-b[1])/H,3)])
print(json.dumps(out))
