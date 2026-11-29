# grab2.py room tag1,tag2,...  (ordre exact vu dans la sortie ; le reste par aspect)
import json,sys,os,glob,shutil,math
import numpy as np
from scipy.optimize import linear_sum_assignment
from PIL import Image
k=sys.argv[1];tags=sys.argv[2].split(',') if len(sys.argv)>2 else []
M=[e for e in json.load(open('map.json'))[k] if not e['m'].startswith('TEXT')]
ids=[];[ids.append(e) for e in M if e['m'] not in [x['m'] for x in ids]]
D='/tmp/claude-tool-results/d621e90f-cd47-546f-a80b-ab57507493b1/'
seen=set(json.load(open('seen.json')))
new=sorted([f for f in glob.glob(D+'*.png') if f not in seen],key=lambda f:os.stat(f).st_mtime_ns)
print(len(new),len(ids))
fix=[]
for i,t in enumerate(tags):
    f=[x for x in new if '-'+t+'-' in x][0];shutil.copy(f,f'src/{ids[i]["m"]}.png');fix.append(f)
rest=[f for f in new if f not in fix];rid=ids[len(tags):]
asp=lambda e:(e['c'][2]/e['c'][3]) if e['c'] else e['w']/e['h']
if rest:
    C=np.zeros((len(rest),len(rid)))
    for i,f in enumerate(rest):
        s=Image.open(f).size;a=s[0]/s[1]
        for j,e in enumerate(rid): C[i,j]=abs(math.log(a/asp(e)))+0.08*abs(i-j)
    r,c=linear_sum_assignment(C)
    for i,j in zip(r,c):
        if i!=j: print(' swap',rid[j]['m'])
        shutil.copy(rest[i],f'src/{rid[j]["m"]}.png')
json.dump(sorted(seen|set(new)),open('seen.json','w'))
