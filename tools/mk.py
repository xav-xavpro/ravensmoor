import json
from PIL import Image, ImageDraw, ImageFont
M=json.load(open('map.json'));S=96;R='/home/claude/rv/assets/thumbs/'
sheet=[]
for k,els in M.items():
    row=[]
    for i,e in enumerate(els):
        if e['m'].startswith('TEXT'):
            row.append(Image.open(R+f'{k}_{i}.webp').convert('RGBA'));continue
        im=Image.open(f'src/{e["m"]}.png').convert('RGBA')
        if e['c']:
            cl,ct,cw,ch=e['c'];W,H=im.size
            x0=max(0,-cl/cw);x1=min(1,(e['w']-cl)/cw);y0=max(0,-ct/ch);y1=min(1,(e['h']-ct)/ch)
            im=im.crop((round(x0*W),round(y0*H),round(x1*W),round(y1*H)))
        if e['fx']: im=im.transpose(Image.FLIP_LEFT_RIGHT)
        if abs(e['r'])>0.5: im=im.rotate(-e['r'],resample=Image.BICUBIC,expand=True)
        # objets très fins : on les met en diagonale pour qu'ils restent lisibles
        b0=im.getchannel('A').point(lambda a:255 if a>12 else 0).getbbox()
        if b0:
            im=im.crop(b0);ar=max(im.size)/max(1,min(im.size))
            if ar>3.2: im=im.rotate(45 if im.width>im.height else -45,resample=Image.BICUBIC,expand=True)
        bb=im.getchannel('A').point(lambda a:255 if a>12 else 0).getbbox()
        if bb: im=im.crop(bb)
        f=(S-6)/max(im.size);im=im.resize((max(1,round(im.width*f)),max(1,round(im.height*f))),Image.LANCZOS)
        t=Image.new('RGBA',(S,S),(0,0,0,0));t.paste(im,((S-im.width)//2,(S-im.height)//2),im)
        t.save(R+f'{k}_{i}.webp','WEBP',quality=88,method=6);row.append(t)
    sheet.append((k,row))
C=Image.new('RGB',(20*S,len(sheet)*(S+14)),(52,42,28));d=ImageDraw.Draw(C)
O=json.loads(open('/home/claude/rv/objects.js').read().split('=',1)[1].rstrip(';\n'))
for r,(k,row) in enumerate(sheet):
    for c,t in enumerate(row):
        C.paste(t,(c*S,r*(S+14)),t);d.text((c*S+2,r*(S+14)+S),O[k][c]['n'][:16],fill=(230,220,190))
C.save('/tmp/sheet2.jpg',quality=80);print(C.size)
