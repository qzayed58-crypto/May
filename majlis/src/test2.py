import sys,math; sys.path.insert(0,'.')
from scene import *
solo(0,2,gest={'R':'open','L':'rest'}); render('t0',(0,1.3,4.3),(0,1.05,0),30,600,750,studio=True,keep=True)
solo(3,0); render('t3',(2.8,1.4,3.2),(0,1.05,0),30,600,750,studio=True,keep=True)
for n,g in enumerate(('open','point','thumb','two','ok','fist')):
    solo(0,0,gest={'R':g}); w=1.0
    render('h%d'%n,(0.62,1.3,1.45),(0.40,1.24,0.28),21,400,400,studio=True,keep=True)
o=Image.new('RGB',(1200+400*3,800),(0,0,0))
o.paste(Image.open('t0.png'),(0,0)); o.paste(Image.open('t3.png'),(600,0))
for n in range(6): o.paste(Image.open('h%d.png'%n),(1200+(n%3)*400,(n//3)*400))
o.save('mid.png')
