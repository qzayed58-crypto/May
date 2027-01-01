import sys; sys.path.insert(0,'.')
from scene import *
from PIL import Image, ImageDraw, ImageFont
for n,c in (('navy',(0.012,0.022,0.085)),('straw',(0.55,0.36,0.10)),('fblue',(0.02,0.05,0.16)),('fgreen',(0.012,0.09,0.06)),('silver',(0.45,0.47,0.5))): mat(n,c,0.08,20)
HY=0.46+0.10+0.37*0.92; HR=0.37
cap=lambda a,b,r1,r2,m,k=0.0:P(1,a,b,r1,r2,m=m,k=k,w=0)
ell=lambda p,rad,m,k=0.0:P(0,p,rad,m=m,k=k,w=0)
ring=lambda p,R,r,m,n=(0,1,0):P(3,p,n,R,r,m=m,w=0)
L=lambda p:(p[0],p[1]+0.75,p[2])
def c_(a,b,r1,r2,m,k=0.0): cap(L(a),L(b),r1,r2,m,k)
def belt(col='brown'): ring(L((0,0.06,-0.015)),0.215,0.036,col)
def jambiya():
    belt('gold')
    z=0.255
    pts=[((0,0.07,z),.042),((0,-0.05,z+.012),.040),((0.04,-0.13,z+.012),.034),((0.11,-0.15,z),.028),((0.165,-0.09,z-.02),.020)]
    for (a,r1),(b,r2) in zip(pts,pts[1:]): c_(a,b,r1,r2,'fgreen',0.01)
    for y in (0.055,-0.03): ring(L((0,y,z+.004)),0.043,0.010,'gold')
    c_((0,0.09,z),(0,0.19,z+.01),0.026,0.022,'cream'); ell(L((0,0.20,z+.012)),(0.05,0.028,0.03),'cream')
    ell(L((0,0.14,z+.035)),(0.012,0.012,0.012),'gold')
def jacket(col):
    c_((0,0.0,-0.065),(0,0.35,-0.055),0.232,0.185,col)
    for s in (-1,1):
        c_((s*0.15,-0.02,0.095),(s*0.12,0.37,0.075),0.108,0.085,col,0.02)
        c_((s*0.028,0.43,0.13),(s*0.10,0.24,0.205),0.020,0.014,col)
def turban(a,b):
    ell(L((0,HY+HR*0.66,-0.03)),(0.84*HR,0.44*HR,0.84*HR),a)
    for y,R,m in ((0.56,0.87,a),(0.70,0.80,b),(0.83,0.69,a),(0.95,0.54,b)):
        ring(L((0,HY+HR*y,-0.02)),R*HR,0.085*HR,m,(0.05 if m==b else -0.05,1,0.03))
    c_((0.80*HR,HY+HR*0.55,-0.10),(1.08*HR,HY-HR*0.35,-0.02),0.045,0.035,a)
    c_((1.08*HR,HY-HR*0.35,-0.02),(1.10*HR,HY-HR*0.60,-0.0),0.035,0.028,b)
def fouta(base,s1,s2):
    P(4,L((0,-0.20,0.0)),r=0.218,r2=0.25,m=base,w=0)
    for y,m in ((-0.10,s1),(-0.20,s2),(-0.30,s1),(-0.40,s2)): ring(L((0,y,0)),0.215,0.010,m)
    for k in range(10):
        a=k*math.tau/10+0.31; x,z=0.215*math.sin(a),0.215*math.cos(a)
        c_((x,0.0,z),(x,-0.44,z),0.010,0.010,s1 if k%2 else s2)
def shawl(col,stripe,sd=-1):
    path=[(sd*0.12,0.36,-0.17),(sd*0.19,0.45,-0.02),(sd*0.17,0.38,0.14),(sd*0.14,0.18,0.215),(sd*0.13,-0.08,0.235)]
    for a,b in zip(path,path[1:]): c_(a,b,0.058,0.058,col,0.02)
    for y in (-0.03,-0.07): ring(L((sd*0.131,y,0.235)),0.058,0.008,stripe)
def straw_hat():
    ell(L((0,HY+HR*0.74,-0.02)),(1.35*HR,0.07*HR,1.35*HR),'straw')
    c_((0,HY+HR*0.78,-0.02),(0,HY+HR*1.18,-0.02),0.66*HR,0.46*HR,'straw')
    ring(L((0,HY+HR*0.90,-0.02)),0.66*HR,0.05*HR,'brown')

def wear(**k): return dict(name='قصي', blush=0.0, **k)
def thobe(t,**k): return wear(thobe=t,body=t,legs=t,collar=t,**k)
def shirt(t,**k): return wear(body=t,sleeve=t,collar=t,**k)
def o1(): jacket('black'); jambiya(); turban('red','white')
def o2(): fouta('fblue','white','red'); belt('black'); shawl('white','red'); 
def o3(): fouta('fgreen','cream','white'); belt('brown'); shawl('fgreen','gold'); turban('white','cream')
def o4(): fouta('cream','brown','red'); belt('brown'); straw_hat()
OUT=[
 ('١. صنعاني: كوت وجنبية ومشدة', thobe('white',sleeve='black',shoe='brown'), o1),
 ('٢. عدني: معوز وكوفية وشال', shirt('white',shoe='brown',buttons='gold',hat='taqiyah',hatcol='white'), o2),
 ('٣. حضرمي: عمامة وشال ومعوز', shirt('cream',shoe='brown',buttons='gold'), o3),
 ('٤. تهامي: معوز ومظلة خوص', shirt('white',shoe='brown',buttons='brown'), o4),
]
W,H=540,960
sheet=Image.new('RGB',(W*2,H*2+40),(28,30,38))
f=ImageFont.truetype('Amiri-Bold.ttf',38)
import sys
for i,(label,c,extra) in enumerate(OUT):
    if len(sys.argv)>1 and i!=int(sys.argv[1]): pass
    CAST[0]=c
    solo(0,mouth=0,stand=True); extra()
    render('qusai/y%d'%i,(0.55,1.45,4.3),(0,0.98,0),34,W,H,studio=True,keep=True)
    im=Image.open('qusai/y%d.png'%i).convert('RGB'); d=ImageDraw.Draw(im,'RGBA')
    d.rounded_rectangle([20,H-90,W-20,H-20],20,fill=(0,0,0,200),outline=(255,207,58),width=3)
    d.text((W/2,H-58),label,font=f,fill=(255,255,255),anchor='mm',direction='rtl')
    sheet.paste(im,((1-i%2)*W,(i//2)*(H+40)))
sheet.save('/home/claude/أطقم قصي اليمنية.jpg',quality=92)
