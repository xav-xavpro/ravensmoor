import json,sys,os,glob,shutil,math
import numpy as np
from scipy.optimize import linear_sum_assignment
from PIL import Image
k=sys.argv[1];M=[e for e in json.load(open('map.json'))[k] if not e['m'].startswith('TEXT')]
D='/tmp/claude-tool-results/d621e90f-cd47-546f-a80b-ab57507493b1/'
seen=set(json.load(open('seen.json')))
new=sorted([f for f in glob.glob(D+'*.png') if f not in seen],key=lambda f:os.stat(f).st_mtime_ns)
# dédoublonnage : un id répété (même média) n'apparaît qu'une fois
ids=[];[ids.append(e) for e in M if e['m'] not in [x['m'] for x in ids]]
print(len(new),len(ids))
asp=lambda e:(e['c'][2]/e['c'][3]) if e['c'] else e['w']/e['h']
C=np.zeros((len(new),len(ids)))
for i,f in enumerate(new):
    s=Image.open(f).size;a=s[0]/s[1]
    for j,e in enumerate(ids): C[i,j]=abs(math.log(a/asp(e)))+0.08*abs(i-j)
r,c=linear_sum_assignment(C)
os.makedirs('src',exist_ok=True)
for i,j in zip(r,c):
    if i!=j: print(' swap',i,j,ids[j]['m'])
    shutil.copy(new[i],f'src/{ids[j]["m"]}.png')
json.dump(sorted(seen|set(new)),open('seen.json','w'))
