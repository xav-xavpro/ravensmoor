import sys
from PIL import Image, ImageDraw
src,out=sys.argv[1],sys.argv[2]
im=Image.open(src).convert('RGB'); d=ImageDraw.Draw(im)
for x in range(0,816,50): d.line([(x,0),(x,1456)],fill=(255,0,0) if x%100==0 else (255,160,160),width=1)
for y in range(0,1456,50): d.line([(0,y),(816,y)],fill=(255,0,0) if y%100==0 else (255,160,160),width=1)
for x in range(0,816,100):
  for y in range(0,1456,100): d.text((x+2,y+2),f"{x},{y}",fill=(255,255,0))
im.save(out)
