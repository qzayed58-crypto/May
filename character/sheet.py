# Builds the walking poses from puppet.py: python3 sheet.py
import os
from PIL import Image
from puppet import side
here=os.path.dirname(os.path.abspath(__file__))
poses=[('1-standing',5,(0,0),(0,0),0),('2-leap-leg-a',3,(52,18),(-38,70),-42),
       ('3-landing',5,(12,30),(-10,45),-10),('4-leap-leg-b',3,(-38,70),(52,18),42)]
sheet=Image.new('RGBA',(300*4,440*2),(30,50,90,255))
for i,(name,mouth,a,b,arm) in enumerate(poses):
    left=side(mouth,a,b,arm)
    for row,(way,im) in enumerate((('left',left),('right',left.transpose(Image.FLIP_LEFT_RIGHT)))):
        im.save(os.path.join(here,f'{name}-{way}.png')); sheet.alpha_composite(im,(i*300,row*440))
sheet.save(os.path.join(here,'walk-sheet.png'))
