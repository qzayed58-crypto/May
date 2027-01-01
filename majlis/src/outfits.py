import sys; sys.path.insert(0,'.')
from scene import *
from PIL import Image, ImageDraw, ImageFont
mat('navy',(0.012,0.022,0.085),0.05,16)
def wear(**k): return dict(name='قصي', blush=0.0, **k)
def thobe(t, **k): return wear(thobe=t, body=t, legs=t, collar=k.pop('collar', t), **k)
OUT=[
 ('١. بشت أسود وغترة بيضاء', thobe('white', bisht='black', sleeve='black', hat='ghutra', hatcol='white', shoe='brown')),
 ('٢. ثوب كحلي وطاقية بيضاء', thobe('navy', buttons='gold', collar='gold', hat='taqiyah', hatcol='white', shoe='black')),
 ('٣. ثوب أخضر وطاقية ذهبية', thobe('green', buttons='gold', collar='gold', hat='taqiyah', hatcol='gold', band='white', shoe='brown')),
 ('٤. ثوب سكري وغترة بيضاء', thobe('cream', buttons='gold', hat='ghutra', hatcol='white', agal='black', shoe='brown')),
]
W,H=540,960
sheet=Image.new('RGB',(W*2,H*2+40),(28,30,38))
f=ImageFont.truetype('Amiri-Bold.ttf',40)
for i,(label,c) in enumerate(OUT):
    CAST[0]=c
    solo(0, mouth=0, stand=True)
    render('qusai/%d'%i,(0.55,1.45,4.3),(0,0.98,0),34,W,H,studio=True,keep=True)
    im=Image.open('qusai/%d.png'%i).convert('RGB'); d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle([30,H-90,W-30,H-20],20,fill=(0,0,0,200),outline=(255,207,58),width=3)
    d.text((W/2,H-58),label,font=f,fill=(255,255,255),anchor='mm',direction='rtl')
    sheet.paste(im,((1-i%2)*W,(i//2)*(H+40)))
sheet.save('/home/claude/ملابس قصي.jpg',quality=92)
