import math
from PIL import Image,ImageDraw
FILL=(251,205,68); FAR=(232,180,50); EDGE=(214,146,20); LIGHT=(255,232,140); DARK=(62,26,14); K=3
def side(mouth,legA=(0,0),legB=(0,0),arm=0.0):
    """3/4 view facing left, 300x440; each leg = (thigh angle, knee bend) in degrees, + is forward"""
    im=Image.new('RGBA',(300*K,440*K)); d=ImageDraw.Draw(im)
    S=lambda *p:[(v+(20 if i%2==0 else 0))*K for i,v in enumerate(p)]
    def limb(pts,w,col):
        for width,c in ((w+9,EDGE),(w,col)):
            q=[((x+20)*K,y*K) for x,y in pts]; d.line(q,fill=c,width=width*K,joint='curve')
            for x,y in (q[0],q[-1]): r=width*K/2; d.ellipse((x-r,y-r,x+r,y+r),fill=c)
    def oval(x0,y0,x1,y1,col): d.ellipse(S(x0-4,y0-4,x1+4,y1+4),fill=EDGE); d.ellipse(S(x0,y0,x1,y1),fill=col)
    def leg(a,col,hx):
        t,k=map(math.radians,a); hip=(hx,292)
        knee=(hip[0]-56*math.sin(t),hip[1]+56*math.cos(t))
        ank=(knee[0]-54*math.sin(t-k),knee[1]+54*math.cos(t-k))
        limb([hip,knee,ank],34,col); oval(ank[0]-52,ank[1]-10,ank[0]+20,ank[1]+22,col)
    def arm_(a,col,sx):
        a=math.radians(a); sh=(sx,208); el=(sh[0]-48*math.sin(a),sh[1]+48*math.cos(a)); hd=(el[0]-44*math.sin(a+.35),el[1]+44*math.cos(a+.35))
        limb([sh,el,hd],26,col); oval(hd[0]-19,hd[1]-19,hd[0]+19,hd[1]+19,col)
    arm_(-arm,FAR,146); leg(legB,FAR,142)
    oval(80,178,172,322,FILL); d.ellipse(S(94,200,120,268),fill=LIGHT)
    leg(legA,FILL,116)
    oval(20,6,224,196,FILL); d.ellipse(S(108,20,176,48),fill=LIGHT)
    for x0,x1 in ((36,56),(80,112)):  # eyes look where he is going
        d.ellipse(S(x0,70,x1,112),fill=DARK); w=x1-x0
        d.ellipse(S(x0+w*.2,76,x0+w*.6,90),fill=(255,255,255)); d.ellipse(S(x0+w*.3,96,x0+w*.45,103),fill=(255,255,255))
    o=(0,16,26,11,22,30,14,24,9,19)[mouth]
    if o<=0: d.arc(S(36,104,108,152),35,145,fill=DARK,width=8*K)
    else:
        d.chord(S(46,134-o*.9,100,134+o*1.1),0,180,fill=DARK)
        if o>12: d.chord(S(58,134+o*.45,90,134+o*1.05),0,360,fill=(232,96,80))
    d.ellipse(S(122,116,148,132),fill=(250,160,70))
    arm_(arm,FILL,112)
    return im.resize((300,440),Image.LANCZOS)
