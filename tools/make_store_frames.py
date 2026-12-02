import sys;sys.path.insert(0,'/home/claude/work')
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import icon as I, os
OUT='/home/claude/ravensmoor/store'
os.makedirs(OUT+'/ios',exist_ok=True);os.makedirs(OUT+'/android',exist_ok=True)
CAP={
 'fr':[('1title','Yorkshire, 1923.','Un lord est retrouvé mort.'),('8office','270 objets cachés','à retrouver'),('6talk2','Interrogez','les témoins'),('2map','14 lieux à fouiller','au manoir et dans le parc'),('5roomtoast','Rassemblez les indices,','démasquez le coupable')],
 'en':[('1title','Yorkshire, 1923.','A lord is found dead.'),('8office','270 hidden objects','to find'),('6talk2','Question','the witnesses'),('2map','14 places to search','in the manor and grounds'),('5roomtoast','Gather the clues,','unmask the killer')]}
ITAL='/tmp/cg-700-italic.ttf';MED='/tmp/cormorant-garamond-latin-500-italic.ttf'
def bg(W,H):
    im=Image.new('RGB',(W,H),I.BG);d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H;c=tuple(int(a+(b-a)*t) for a,b in zip((40,30,16),(14,11,7)));d.line([(0,y),(W,y)],fill=c)
    g=Image.new('L',(W,H),0);ImageDraw.Draw(g).ellipse((-W*.3,-H*.25,W*1.3,H*.35),fill=90);g=g.filter(ImageFilter.GaussianBlur(W*.15))
    im=Image.composite(Image.new('RGB',(W,H),(110,80,35)),im,g);return im.convert('RGBA')
def frame(shot,l1,l2,W,H,cap_h,shot_h):
    im=bg(W,H)
    a=I.gold_text(int(W*.085),l1,ITAL);b=I.gold_text(int(W*.07),l2,MED)
    for t in (a,b):
        if t.width>W*.94:
            k=W*.94/t.width;t2=t.resize((int(t.width*k),int(t.height*k)),Image.LANCZOS)
            if t is a:a=t2
            else:b=t2
    y=int(cap_h*.16);im.alpha_composite(a,((W-a.width)//2,y));im.alpha_composite(b,((W-b.width)//2,y+int(a.height*.78)))
    s=Image.open(f'/home/claude/work/shots/{shot}.png').convert('RGB')
    sw=int(s.width*shot_h/s.height);s=s.resize((sw,shot_h),Image.LANCZOS)
    r=int(W*.045);m=Image.new('L',(sw,shot_h),0);ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,shot_h-1),r,fill=255)
    x=(W-sw)//2;yy=cap_h
    sh=Image.new('L',(W,H),0);ImageDraw.Draw(sh).rounded_rectangle((x,yy+12,x+sw,yy+shot_h+12),r,fill=200);sh=sh.filter(ImageFilter.GaussianBlur(30))
    im=Image.composite(Image.new('RGBA',(W,H),(0,0,0,255)),im,sh)
    bw=max(3,W//300);ImageDraw.Draw(im).rounded_rectangle((x-bw,yy-bw,x+sw+bw,yy+shot_h+bw),r+bw,fill=(201,160,70,255))
    im.paste(s,(x,yy),m)
    return im.convert('RGB')
for lang,items in CAP.items():
    for i,(shot,l1,l2) in enumerate(items,1):
        frame(f'{lang}_{shot}',l1,l2,1320,2868,560,2200).save(f'{OUT}/ios/{lang}_{i}.png')
        frame(f'{lang}_{shot}',l1,l2,1080,1920,380,1470).save(f'{OUT}/android/{lang}_{i}.png')
print('ok')
