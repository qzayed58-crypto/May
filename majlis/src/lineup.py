import sys; sys.path.insert(0,'.')
from scene import *
from PIL import Image, ImageDraw, ImageFont
f=ImageFont.truetype('Amiri-Bold.ttf',44)
W,H=480,860
sheet=Image.new('RGB',(W*4,H*2),(28,30,38))
def label(im,t,y):
    d=ImageDraw.Draw(im,'RGBA'); d.rounded_rectangle([60,y,im.width-60,y+68],20,fill=(0,0,0,200),outline=(255,207,58),width=3)
    d.text((im.width/2,y+30),t,font=f,fill=(255,255,255),anchor='mm',direction='rtl')
for i,c in enumerate(CAST):
    solo(i,stand=True); render('qusai/l%d'%i,(0.55,1.55,4.7),(0,1.05,0),34,W,H,studio=True,keep=True)
    im=Image.open('qusai/l%d.png'%i).convert('RGB'); label(im,c['name'],H-84)
    sheet.paste(im,((3-i%4)*W,(i//4)*H))
sheet.save('/home/claude/أزياء المجلس اليمنية.jpg',quality=92)
render('qusai/wide',(0,3.6,5.9),(0,0.7,-1.3),46,1600,1200,mouths=(0,)*7)
Image.open('qusai/wide.png').convert('RGB').save('/home/claude/المجلس بالأزياء اليمنية.jpg',quality=92)
