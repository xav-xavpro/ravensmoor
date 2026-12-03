from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops
import sys
SRC='/home/claude/ravensmoor/assets/manoir.jpg'
BG=(18,15,10)
CAPS='/tmp/cormorant-garamond-latin-700-normal.ttf'; ITAL='/tmp/cg-700-italic.ttf'

def gold_text(size, text, font, tracking=0):
    """Texte doré dégradé avec ombre portée, renvoie un calque RGBA."""
    f=ImageFont.truetype(font,size)
    # largeur avec interlettrage
    widths=[f.getlength(ch) for ch in text]
    W=int(sum(widths)+tracking*(len(text)-1))+40; H=int(size*1.5)
    mask=Image.new('L',(W,H),0);d=ImageDraw.Draw(mask);x=20
    for ch,w in zip(text,widths):
        d.text((x,int(size*.12)),ch,font=f,fill=255);x+=w+tracking
    bb=mask.getbbox();mask=mask.crop((bb[0]-12,bb[1]-12,bb[2]+12,bb[3]+12))
    w,h=mask.size
    grad=Image.new('RGB',(w,h));gd=ImageDraw.Draw(grad)
    stops=[(0,(255,240,190)),(.45,(232,200,120)),(.55,(201,160,70)),(1,(150,108,40))]
    for y in range(h):
        t=y/max(1,h-1)
        for (a,ca),(b,cb) in zip(stops,stops[1:]):
            if a<=t<=b:
                k=(t-a)/(b-a);c=tuple(int(ca[i]+(cb[i]-ca[i])*k) for i in range(3));break
        gd.line([(0,y),(w,y)],fill=c)
    layer=Image.new('RGBA',(w,h),(0,0,0,0));layer.paste(grad,(0,0),mask)
    # ombre et lueur
    sh=Image.new('RGBA',(w+60,h+60),(0,0,0,0))
    blk=Image.new('RGBA',(w,h),(0,0,0,255));sm=Image.new('L',(w+60,h+60),0);sm.paste(mask,(30,34))
    shadow=Image.new('RGBA',(w+60,h+60),(0,0,0,0));shadow.putalpha(sm.filter(ImageFilter.GaussianBlur(size/14)).point(lambda v:min(255,int(v*1.3))))
    glow=Image.new('RGBA',(w+60,h+60),(255,200,110,0));gm=Image.new('L',(w+60,h+60),0);gm.paste(mask,(30,30));glow.putalpha(gm.filter(ImageFilter.GaussianBlur(size/6)).point(lambda v:int(v*.35)))
    out=Image.alpha_composite(shadow,glow);out.alpha_composite(layer,(30,30))
    return out

def scene(box, size):
    src=Image.open(SRC).convert('RGB')
    im=src.crop(box).resize((size,size),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
    return im

def icon(size=1024, title=True):
    # cadrage sur le portail et l'entrée (coordonnées Canva 816×1456)
    im=scene((20,560,796,1336),size).convert('RGBA')
    # vignette + assombrissement du bas pour le titre
    v=Image.new('L',(size,size),0);d=ImageDraw.Draw(v);d.ellipse((-size*.25,-size*.2,size*1.25,size*1.25),fill=255);v=v.filter(ImageFilter.GaussianBlur(size*.16))
    dark=Image.new('RGBA',(size,size),BG+(255,))
    im=Image.composite(im,dark,v)
    if title:
        g=Image.new('L',(1,size),0)
        for y in range(size):
            t=max(0,(y/size-.52)/.48);g.putpixel((0,y),int(235*min(1,t**1.15)))
        g=g.resize((size,size));im=Image.composite(dark,im,g)
        r=gold_text(int(size*.155),'RAVENSMOOR',CAPS,tracking=size*.012)
        if r.width>size*.92:r=r.resize((int(size*.92),int(r.height*size*.92/r.width)),Image.LANCZOS)
        m=gold_text(int(size*.15),'Mystery',ITAL)
        yR=int(size*.645);im.alpha_composite(r,((size-r.width)//2,yR))
        # filet doré avec losange
        d=ImageDraw.Draw(im);cy=int(yR+r.height*.97);cx=size//2;L=int(size*.2)
        for sgn in(-1,1):d.line([(cx+sgn*int(size*.045),cy),(cx+sgn*(int(size*.045)+L),cy)],fill=(201,160,70,255),width=max(2,size//340))
        s=int(size*.018);d.polygon([(cx,cy-s),(cx+s,cy),(cx,cy+s),(cx-s,cy)],fill=(232,200,120,255))
        im.alpha_composite(m,((size-m.width)//2,cy-int(m.height*.06)))
    return im.convert('RGB')

if __name__=='__main__':
    out=sys.argv[1] if len(sys.argv)>1 else '/tmp/icon_new.png'
    icon().save(out)

def android_layers(size=1024):
    """Icône adaptative : fond = scène assombrie en bas ; premier plan = titre réduit dans la zone sûre."""
    full=icon(size,True).convert('RGBA')
    bg=icon(size,True)  # placeholder, remplacé ci-dessous
    # fond sans texte mais avec le dégradé du bas
    import types
    return full
