import json,sys
from PIL import Image
k=sys.argv[1];M=[e for e in json.load(open('map.json'))[k] if not e['m'].startswith('TEXT')]
bad=0
for e in M:
    im=Image.open(f'src/{e["m"]}.png');a=im.size[0]/im.size[1];b=(e['c'][2]/e['c'][3]) if e['c'] else e['w']/e['h']
    if abs(a-b)/b>0.15: bad+=1;print(' ?',e['m'],round(a,2),round(b,2))
print(k,'ok' if bad<4 else 'CHECK',bad)
