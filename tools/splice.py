import json,re,sys
sys.path.insert(0,'/home/claude/tools2')
from story import *
R='/home/claude/ravensmoor/'
s=open(R+'texts.js',encoding='utf-8').read()
D=json.load(open('/home/claude/tools2/new_rooms.json'))
J=lambda o:json.dumps(o,ensure_ascii=False)
def block(lang):
    li=2 if lang=='fr' else 3; di=4 if lang=='fr' else 5
    rooms='  rooms:{\n'+',\n'.join(f'    {o[0]}:{J(o[li])}' for o in ORDER)+'},\n  chars:'
    intro=INTRO_FR if lang=='fr' else INTRO_EN
    scenes='  scenes:{\n    intro:'+J(intro)+',\n'+',\n'.join(f'    {o[0]}:{J(o[di])}' for o in ORDER)+'},\n  why:'
    why=WHY_FR if lang=='fr' else WHY_EN
    whyb='  why:{'+',\n    '.join(f'{k}:{J(v)}' for k,v in why.items())+'},\n  epiQuote:'
    return rooms,scenes,whyb
parts=s.split('\nen:{')
assert len(parts)==2
out=[]
for lang,p in zip(['fr','en'],parts):
    rooms,scenes,whyb=block(lang)
    p,n1=re.subn(r'  rooms:\{.*?\n  chars:',lambda m:rooms,p,flags=re.S)
    p,n2=re.subn(r'  scenes:\{.*?\n  why:',lambda m:scenes,p,flags=re.S)
    p,n3=re.subn(r'  why:\{.*?\n  epiQuote:',lambda m:whyb,p,flags=re.S)
    epi=EPI_FR if lang=='fr' else EPI_EN
    p,n4=re.subn(r'  epiText:".*?"\n',lambda m:'  epiText:'+J(epi)+'\n',p,flags=re.S)
    assert (n1,n2,n3,n4)==(1,1,1,1),(lang,n1,n2,n3,n4)
    if lang=='fr':
        p=p.replace('Débloquez les 11 autres lieux','Débloquez les 27 autres lieux')
        p=p.replace('missing:"Il vous manque {n} indice(s) avant d\'accuser."','missing:"Il vous reste {n} lieu(x) à explorer avant d\'accuser.",noClueK:"Lieu exploré",noClue:"Pas d\'indice ici, mais écoutez bien ce qui va vous être dit.",places:"lieux"')
        p=p.replace('allClues:"Tous les indices sont réunis : à vous d\'accuser."','allClues:"Tout le domaine est exploré : à vous d\'accuser."')
    else:
        p=p.replace('Unlock the other 11 places','Unlock the other 27 places')
        p=p.replace('missing:"You still need {n} clue(s) before you can accuse."','missing:"You still have {n} place(s) to explore before you can accuse.",noClueK:"Place explored",noClue:"No clue here, but listen carefully to what you are about to hear.",places:"places"')
        p=p.replace('allClues:"All the clues are gathered: time to name the killer."','allClues:"The whole estate has been explored: time to name the killer."')
    out.append(p)
s='\nen:{'.join(out)
assert 'noClueK' in s and s.count('noClueK')==2 and '27 autres' in s and 'other 27' in s
sc={'intro':'collins'};sc.update({o[0]:o[1] for o in ORDER})
s=re.sub(r'window\.SCENE_CHAR=\{.*?\};',lambda m:'window.SCENE_CHAR='+J(sc)+';',s,flags=re.S)
s=re.sub(r'window\.ROOM_IDS=\[.*?\];',lambda m:'window.ROOM_IDS='+J([o[0] for o in ORDER])+';',s)
s=re.sub(r'window\.EXT=\{.*?\};',lambda m:'window.EXT='+J({k:1 for k in EXT})+';',s)
for lang,ix in (('fr',0),('en',1)):
    m=re.search(r'window\.LANGS\.'+lang+r'\.names=(\{.*?\});\n',s,flags=re.S)
    names=json.loads(m.group(1))
    for k,v in D['NAMES'].items(): names[k]=[x[ix] for x in v]
    s=s[:m.start(1)]+J(names)+s[m.end(1):]
open(R+'texts.js','w',encoding='utf-8').write(s)
# objects / patches
o=open(R+'objects.js',encoding='utf-8').read();O=json.loads(o[o.index('{'):o.rindex('}')+1])
for k,v in D['OBJ'].items(): O[k]=[dict(n=D['NAMES'][k][i][0],**b) for i,b in enumerate(v)]
open(R+'objects.js','w',encoding='utf-8').write('window.OBJECTS='+J(O)+';\n')
p=open(R+'patches.js',encoding='utf-8').read();P=json.loads(p[p.index('{'):p.rindex('}')+1])
P.update(D['PAT']);open(R+'patches.js','w',encoding='utf-8').write('window.PATCHES='+J(P)+';\n')
print(len(O),len(P))
