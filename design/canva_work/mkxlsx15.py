import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
P=0.01
ROOMS=[('05','Fumoir','fumoir','https://www.canva.com/d/qlaWbXnjLxWMVH7'),
('06','Boudoir de Lady Margaret','boudoir','https://www.canva.com/d/TRVNKlbm-F5YDv3'),
('08','Office du majordome','office','https://www.canva.com/d/AwCLVBycWGKGDfx'),
('11','Orangerie','orangerie','https://www.canva.com/d/8Ha8m0ySzY3ZU51'),
('13','Écuries','ecuries','https://www.canva.com/d/e7xusYWX0AuQVgC'),
('14','Garage','garage','https://www.canva.com/d/6UJOX8awiAgdTKr'),
('15','Vieux pont','pont','https://www.canva.com/d/ODyGe1ptSx0rjOh'),
('16','Chapelle et caveau','chapelle','https://www.canva.com/d/Ru-_31fXrRE3-5R'),
('18','Glacière','glaciere','https://www.canva.com/d/JC9XEBXdR1xbYSL'),
('19','Pavillon de chasse','pavillon','https://www.canva.com/d/eI0ki23lX6Wi9Yc'),
('23','Quartiers des domestiques','domestiques','https://www.canva.com/d/z_ir584NJB-3h3P'),
('24','Verger','verger','https://www.canva.com/d/GV9n_CczrRz3KoM'),
('25','Labyrinthe','labyrinthe','https://www.canva.com/d/UcvivoTNo35c3vb'),
('27','Ruines de l\'abbaye','abbaye','https://www.canva.com/d/QkkC7Xa27LQr7Q_'),
('28','Pigeonnier','pigeonnier','https://www.canva.com/d/Ffsg9H6SF-XpFpS')]
PW,PH=816,1456
import statistics
_sf=json.load(open('salle_final.json'))
REF_MIN=min(max(x[3],x[4]) for x in _sf); REF_MAX=max(max(x[3],x[4]) for x in _sf); REF_MED=statistics.median(max(x[3],x[4]) for x in _sf)
def from_spec(path,phase):
    out=[]
    try: d=json.load(open(path))
    except FileNotFoundError: return out
    for sh in d['sheets']:
        for b,p in zip(sh['boxes'],sh['place']):
            if not p: continue
            fx,fy,fw,fh=b; fw+=2*P; fh+=2*P
            W=p[3]; H=fh*W/fw
            out.append(dict(name=p[0],L=p[1],T=p[2],W=W,H=H,rot=p[4] if len(p)>4 else 0,op=1,phase=phase))
    return out
def zone(cx,cy):
    v='haut' if cy<PH/3 else ('milieu' if cy<2*PH/3 else 'bas')
    h='gauche' if cx<PW/3 else ('centre' if cx<2*PW/3 else 'droite')
    return f'{v} {h}'
rows=[]
VALID={}
for num,title,key,url in ROOMS:
    if key=='salle':
        objs=[dict(name=n,L=L,T=T,W=W,H=H,rot=r,op=o,phase='Complément (30 objets)' if n in bf_salle else '1re passe') for n,L,T,W,H,r,o,m in json.load(open('salle_live.json'))]
    else:
        objs=from_spec(f'{key}.json','1re passe')+from_spec(f'bf_{key}.json','Complément (30 objets)')
    sc=json.load(open(f'scaled_{key}.json'))
    assert len(sc)==len(objs),(key,len(sc),len(objs))
    for o,(n,W,H,L,T) in zip(objs,sc):
        assert n==o['name'],(key,n,o['name'])
        o.update(W=W,H=H,L=L,T=T)
    import os
    fin=f'{key}_final.json'
    validated=os.path.exists(fin)
    if validated:
        F={x[0]:x for x in json.load(open(fin))}
        assert set(F)==set(o['name'] for o in objs),key
        for o in objs:
            n,L,T,W,H,r,op=F[o['name']]; o.update(L=L,T=T,W=W,H=H,rot=r,op=op)
    VALID[key]=validated
    for o in objs:
        o['R']=o['L']+o['W']; o['B']=o['T']+o['H']
    for i,o in enumerate(objs):
        al=[]
        if validated:
            rows.append([f'{num} {title}',i+1,o['name'],o['phase'],round(o['L']),round(o['T']),round(o['W']),round(o['H']),round(o['rot']),o['op'],round(max(o['W'],o['H'])),zone(o['L']+o['W']/2,o['T']+o['H']/2),'',url]); continue
        mx=max(o['W'],o['H'])
        if mx<REF_MIN: al.append(f"plus petit que tout objet de la salle à manger ({mx:.0f} px vs {REF_MIN:.0f} px mini)")
        elif mx>REF_MAX: al.append(f"plus grand que tout objet de la salle à manger ({mx:.0f} px vs {REF_MAX:.0f} px maxi)")
        if o['L']<0 or o['T']<0 or o['R']>PW or o['B']>PH: al.append('déborde de la page')
        if o['op']<1: al.append(f"opacité {int(o['op']*100)} %")
        for j,q in enumerate(objs):
            if i==j: continue
            ix=min(o['R'],q['R'])-max(o['L'],q['L']); iy=min(o['B'],q['B'])-max(o['T'],q['T'])
            if ix>0 and iy>0 and ix*iy>0.25*o['W']*o['H']:
                al.append(f"recouvert/collé à « {q['name']} »" if j>i else f"chevauche « {q['name']} »")
        rows.append([f'{num} {title}',i+1,o['name'],o['phase'],round(o['L']),round(o['T']),round(o['W']),round(o['H']),round(o['rot']),o['op'],round(max(o['W'],o['H'])),zone(o['L']+o['W']/2,o['T']+o['H']/2),'; '.join(al),url])
wb=Workbook()
hdr_fill=PatternFill('solid',start_color='3B2A1A'); hdr_font=Font(name='Arial',bold=True,color='FFFFFF')
base=Font(name='Arial'); warn=PatternFill('solid',start_color='FCE4D6'); thin=Side(style='thin',color='D9D9D9')
H=['Décor','N°','Objet','Phase','X (gauche, px)','Y (haut, px)','Largeur (px)','Hauteur (px)','Rotation (°)','Opacité','Plus grand côté (px)','Zone de l\'image','Points d\'attention','Lien Canva']
def sheet(ws,data,widths):
    ws.append(H)
    for c in ws[1]: c.fill=hdr_fill; c.font=hdr_font; c.alignment=Alignment(wrap_text=True,vertical='center')
    for r in data: ws.append(r)
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font=base; c.border=Border(bottom=thin)
        row[9].number_format='0%'
        if row[12].value:
            for c in row[:13]: c.fill=warn
        row[13].hyperlink=row[13].value; row[13].value='Ouvrir'; row[13].font=Font(name='Arial',color='0563C1',underline='single')
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
    ws.freeze_panes='D2'; ws.auto_filter.ref=ws.dimensions
W=[26,5,38,22,11,11,11,11,10,9,12,16,60,9]
# Récap
rc=wb.active; rc.title='Récap'
rc.append(['Ravensmoor – objets placés dans les 15 autres nouveaux décors']); rc['A1'].font=Font(name='Arial',bold=True,size=14)
rc.append([f'Page 816 × 1456 px. X/Y = coin haut-gauche de l\'objet, comme dans Canva (Position). Décors validés : positions et tailles finales relevées dans Canva. Autres décors : tailles et positions après agrandissement à l\'échelle de la salle à manger (09/12). Repère : dans ta salle à manger finale, le plus grand côté d\'un objet va de {REF_MIN:.0f} à {REF_MAX:.0f} px (médiane {REF_MED:.0f} px) ; les objets hors de cette plage sont signalés.'])
rc['A2'].font=Font(name='Arial',italic=True,color='595959')
rc.append([])
rc.append(['Décor','Nombre d\'objets','Objets avec point d\'attention','Lien Canva','Statut'])
for c in rc[4]: c.fill=hdr_fill; c.font=hdr_font
for num,title,key,url in ROOMS:
    name=f'{num} {title}'
    r=rc.max_row+1
    rc.append([name,f'=COUNTIF(\'Tous les objets\'!A:A,A{r})',f'=COUNTIFS(\'Tous les objets\'!A:A,A{r},\'Tous les objets\'!M:M,"?*")','Ouvrir'])
    rc.cell(r,4).hyperlink=url; rc.cell(r,4).font=Font(name='Arial',color='0563C1',underline='single')
    rc.cell(r,5,'Validé par Xavier' if VALID[key] else 'À vérifier').font=Font(name='Arial',bold=VALID[key],color='2E7D32' if VALID[key] else '595959')
    for c in rc[r][:3]: c.font=base
t=rc.max_row+1
rc.append(['Total',f'=SUM(B5:B{t-1})',f'=SUM(C5:C{t-1})'])
for c in rc[t]: c.font=Font(name='Arial',bold=True)
for col,w in zip('ABCDE',[30,16,28,10,20]): rc.column_dimensions[col].width=w
sheet(wb.create_sheet('Tous les objets'),rows,W)
wb.save('/home/claude/work/Ravensmoor_objets_15_decors_v14.xlsx')
print(len(rows), sum(1 for r in rows if r[12]))
import collections
c=collections.Counter(r[0] for r in rows if r[12]); print(c)
print(sum(1 for r in rows if 'plus petit' in r[12]), sum(1 for r in rows if 'plus grand' in r[12]), sum(1 for r in rows if '«' in r[12]))
