import math,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
MATS=[];IDX={}
def mat(name,col,spec=0.04,gloss=20,tex=0):
    IDX[name]=len(MATS); MATS.append((col,spec,gloss,tex))
mat('floor',(0.16,0.075,0.028),0.08,40,1); mat('wall',(0.035,0.11,0.12),0.0,10,2); mat('side',(0.30,0.17,0.085),0,10)
mat('skin',(1.0,0.56,0.025),0.45,45,3); mat('hand',(1.0,0.55,0.03),0.16,18,0)
C=dict(black=(0.012,0.012,0.016),white=(0.80,0.78,0.72),red=(0.45,0.018,0.012),brown=(0.13,0.055,0.018),green=(0.018,0.17,0.075),
 blue=(0.022,0.09,0.36),maroon=(0.17,0.01,0.035),gold=(0.75,0.43,0.05),dgray=(0.06,0.065,0.08),teal=(0.012,0.12,0.15),
 cush=(0.46,0.21,0.035),sofa=(0.19,0.018,0.028),wood=(0.11,0.042,0.014),leaf=(0.03,0.17,0.035),pot=(0.42,0.13,0.05),beard=(0.62,0.6,0.57),cream=(0.62,0.48,0.3))
C.update(navy=(0.012,0.022,0.085),straw=(0.55,0.36,0.10),fblue=(0.02,0.05,0.16),fgreen=(0.012,0.09,0.06))
for k,v in C.items(): mat(k,v,0.6 if k=='gold' else 0.05,50 if k=='gold' else 16)
mat('glow',(1.0,0.72,0.34),0,10,4); mat('key',(1,0,1),0,10,6)
M=IDX.__getitem__
groups=[];who=[]
def G(): groups.append([])
def P(t,a,b=(0,0,0),r=0,r2=0,yaw=0,m='white',k=0.0,w=-1): groups[-1].append((t,*a,*b,r,r2,yaw,M(m),k,w))
def frame(o,yaw):
    f=(math.sin(yaw),0,math.cos(yaw)); r=(math.cos(yaw),0,-math.sin(yaw))
    return lambda x,y,z:(o[0]+r[0]*x+f[0]*z, o[1]+y, o[2]+r[2]*x+f[2]*z), f, r

def vn(v):
    l=math.sqrt(sum(x*x for x in v)); return tuple(x/l for x in v)
GEST=dict(rest=((.20,.24,.28,.34),.15),open=((0,0,0,0),0),back=((0,0,0,0),0),palmup=((.10,.12,.16,.22),0),
          point=((0,1,1,1),.9),up=((0,1,1,1),.8),two=((0,0,1,1),.9),thumb=((1,1,1,1),-1),pinch=((.40,.46,.55,.65),.25),ok=((.62,0,.05,.1),.55),fist=((1,1,1,1),.8))
def hand(T,i,pos,c,b,t,g='rest',S=1.62):
    """emoji hand: wide soft palm, four long rounded fingers and a thick thumb"""
    c,b,t=vn(c),vn(b),vn(t); curls,th=GEST[g]
    at=lambda x,y,z:T(*(pos[k]+S*(t[k]*x+b[k]*y+c[k]*z) for k in range(3)))
    cap=lambda p,q,r1,r2,k=0.008:P(1,at(*p),at(*q),r1*S,r2*S,m='hand',k=k,w=i)
    for x in (0.031,0,-0.031): cap((x*.8,0,-0.035),(x,0,0.030),0.030,0.028,0.020)
    cap((0,0,-0.075),(0,0,-0.02),0.037,0.044,0.025)
    spread=dict(open=.66,back=.66,palmup=.45,two=.5).get(g,.12)
    for n,x in enumerate((0.047,0.0157,-0.0157,-0.047)):
        q=curls[n]; L=(0.049,0.054,0.051,0.041)[n]; dx=x*spread
        a1=math.radians(q*80); a2=math.radians(q*175)
        k0=(x,0,0.036); k1=(x+dx*.55,-math.sin(a1)*L,0.036+math.cos(a1)*L)
        k2=(k1[0]+dx*.55,k1[1]-math.sin(a2)*L*.82,k1[2]+math.cos(a2)*L*.82)
        cap(k0,k1,0.0192,0.0184,0.004); cap(k1,k2,0.0184,0.0172,0.003)
    b0=(0.040,-0.004,-0.038)
    if th<0: k1=(0.090,0.004,-0.026); k2=(0.148,0.006,-0.018)
    else:
        k1=(0.088-th*0.022,-0.004-th*0.024,-0.004+th*0.014); k2=(k1[0]+0.030-th*0.072,k1[1]-th*0.016,k1[2]+0.040-th*0.012)
    cap(b0,k1,0.028,0.021,0.016); cap(k1,k2,0.021,0.0168,0.005)
def ARM(name,sd,w):
    """arm poses copied from the reference sheet: elbow, wrist, finger dir, back of hand, thumb side, finger shape"""
    W=0.215*w; front=(0,0,-1); inw=(-sd,0.35,0)
    return dict(
      down=((sd*(W+.15),0.19,0.13),(sd*(W+.04),0.16,0.34),(-sd*0.12,-0.5,1),(0,1,0.5),(-sd,0,0),'point'),
      hip=((sd*(W+.25),0.17,-0.01),(sd*(W+.07),0.05,0.06),(-sd,-0.35,0.25),(0,0,1),(0,1,0),'fist'),
      high=((sd*(W+.20),0.33,0.03),(sd*(W+.36),0.52,0.12),(sd*.55,1,0.1),front,inw,'open'),
      shrug=((sd*(W+.16),0.17,0.08),(sd*(W+.27),0.34,0.20),(sd*.40,1,0.1),front,inw,'open'),
      low=((sd*(W+.17),0.18,0.03),(sd*(W+.30),0.08,0.15),(sd,-0.55,0.35),(0,0.2,-1),(0,1,0),'palmup'),
      pointme=((sd*(W+.17),0.15,0.12),(sd*(W+.00),0.30,0.36),(0,0.05,1),(sd*0.4,1,0),(-sd,0.6,0),'point'),
      side=((sd*(W+.18),0.17,0.05),(sd*(W+.27),0.29,0.16),(sd,0.55,0.12),front,(-sd*0.55,1,0),'point'),
      thumb=((sd*(W+.20),0.17,0.07),(sd*(W+.25),0.30,0.20),(-sd,0,0.15),(0,0.05,1),(0,1,0),'thumb'),
    )[name]
def yemen(c,i,T,f,cap,ell,chest,hy,hr,w,h,stand):
    ring=lambda p,R,r,m,n=(0,1,0):P(3,T(*p),n,R,r,m=m,w=i)
    wide=max(0,w-1)
    if c.get('fouta'):
        base,s1,s2=c['fouta']
        if stand:
            P(4,T(0,-0.20,0),r=0.218*w,r2=0.25,m=base,w=i)
            for y,m in ((-0.10,s1),(-0.20,s2),(-0.30,s1),(-0.40,s2)): ring((0,y,0),0.215*w,0.010,m)
            for k in range(10):
                a=k*math.tau/10+0.31; x,z=0.215*w*math.sin(a),0.215*w*math.cos(a)
                cap((x,0.0,z),(x,-0.44,z),0.010,0.010,s1 if k%2 else s2)
        else:
            foot=-0.64
            cap((0,0.0,0.06),(0,0.01,0.41*h),0.19*w,0.155*w,base,0.07)
            cap((0,-0.02,0.43*h),(0,-0.27,0.47*h),0.155*w,0.145*w,base,0.07)
            for q in (-1,1):
                cap((q*0.155*w,0.0,0.43*h),(q*0.158*w,-0.28,0.476*h),0.092*(0.45+0.55*w)*1.22,0.092*(0.45+0.55*w)*1.16,base,0.02)
                cap((q*0.11*w,0.0,0.02),(q*0.155*w,0.0,0.43*h),0.092*(0.45+0.55*w)*1.27,0.092*(0.45+0.55*w)*1.2,base,0.03)
            d=f
            for j,z in enumerate((0.14,0.24,0.34)): ring((0,0.005,z*h),(0.19-0.085*z)*w,0.009,(s1,s2)[j%2],d)
            for j,y in enumerate((-0.10,-0.20)): [ring((q*0.157*w,y,0.455*h),0.092*(0.45+0.55*w)*1.2,0.009,(s1,s2)[j%2]) for q in (-1,1)]
            for k,a in enumerate((-0.9,-0.45,0,0.45,0.9)):
                p0=(0.185*w*math.sin(a),0.185*w*math.cos(a),0.08); p1=(0.155*w*math.sin(a),0.155*w*math.cos(a),0.40*h)
                cap(p0,p1,0.009,0.009,(s1,s2)[k%2])
    yb=0.06 if stand else 0.19*w
    if c.get('belt'): ring((0,yb,-0.015),0.215*w if w<1.15 else 0.235*w,0.034,c['belt'])
    if c.get('jambiya'):
        sh=c['jambiya']; z=(0.255 if stand else 0.235)*w+(0.05 if w>1.15 else 0); y0=yb-0.06
        pts=[((0,y0+0.07,z),.042),((0,y0-0.05,z+.012),.040),((0.04,y0-0.13,z+.014),.034),((0.11,y0-0.15,z+.008),.028),((0.165,y0-0.09,z-.01),.020)]
        for (a,r1),(b,r2) in zip(pts,pts[1:]): cap(a,b,r1,r2,sh,0.01)
        for dy in (0.055,-0.03): ring((0,y0+dy,z+.004),0.043,0.010,'gold')
        cap((0,y0+0.09,z),(0,y0+0.19,z+.01),0.026,0.022,'cream'); ell((0,y0+0.20,z+.012),(0.05,0.028,0.03),'cream')
    if c.get('coat'):
        col=c['coat']; zp=0.095+wide*0.2
        cap((0,0.0,-0.065),(0,chest*0.76,-0.055),0.232*w,0.185*(0.5+w/2),col)
        for s in (-1,1):
            cap((s*0.15*w,-0.02,zp),(s*0.12*w,chest*0.8,zp-0.02),0.105*w,0.085,col,0.02)
            cap((s*0.028,chest*0.93,0.13),(s*0.10*w,chest*0.52,zp+0.11),0.020,0.014,col)
    if c.get('shawl'):
        col,stripe=c['shawl']; zf=0.2*w+wide*0.08
        path=[(-0.12*w,chest*0.78,-0.17),(-0.19*w,chest*0.98,-0.02),(-0.17*w,chest*0.83,zf*0.72),(-0.14*w,chest*0.42,zf+0.02),(-0.13*w,0.02 if stand else 0.2,zf+0.045)]
        for a,b in zip(path,path[1:]): cap(a,b,0.056,0.056,col,0.02)
        for dy in (0.05,0.09): ring((-0.131*w,(0.02 if stand else 0.2)+dy,zf+0.043),0.056,0.008,stripe)
    if c.get('masht'):
        a,b=c['masht']
        ell((0,hy+hr*0.66,-0.03),(0.84*hr,0.44*hr,0.84*hr),a)
        for y,R,m in ((0.56,0.87,a),(0.70,0.80,b),(0.83,0.69,a),(0.95,0.54,b)):
            ring((0,hy+hr*y,-0.02),R*hr,0.085*hr,m,(0.05 if m==b else -0.05,1,0.03))
        cap((0.80*hr,hy+hr*0.55,-0.10),(1.08*hr,hy-hr*0.35,-0.02),0.045,0.035,a)
        cap((1.08*hr,hy-hr*0.35,-0.02),(1.10*hr,hy-hr*0.60,0.0),0.035,0.028,b)
    if c.get('straw'):
        ell((0,hy+hr*0.74,-0.02),(1.35*hr,0.07*hr,1.35*hr),'straw')
        cap((0,hy+hr*0.78,-0.02),(0,hy+hr*1.18,-0.02),0.66*hr,0.46*hr,'straw')
        ring((0,hy+hr*0.90,-0.02),0.66*hr,0.05*hr,'brown')

def person(c,hip,yaw,mouth=0,eyes=0,stand=False,gest=None):
    T,f,r=frame(hip,yaw); G(); i=len(who)
    S=1.0 if stand else c.get('sit_scale',1.0)
    w=c.get('w',1.0); h=c.get('h',1.0); hr=c.get('hr',0.37)
    body=c.get('body','skin'); legs=c.get('legs','skin'); sleeve=c.get('sleeve',body)
    ell=lambda p,rad,m,k=0.0:P(0,T(*p),rad,m=m,k=k,w=i)
    cap=lambda a,b,r1,r2,m,k=0.0:P(1,T(*a),T(*b),r1,r2,m=m,k=k,w=i)
    chest=0.46*h
    cap((0,0.03,-0.02),(0,chest*0.78,-0.03),0.215*w,0.165*(0.5+w/2),body)
    if w>1.15: ell((0,0.17*h,0.04),(0.24*w,0.21,0.22*w),body,0.09)
    cap((0,chest*0.8,-0.02),(0,chest+0.12,0),0.085,0.08,'skin')
    lw=0.092*(0.45+0.55*w); foot_y=-hip[1]/S+0.07
    for sd in (-1,1):
        kx=sd*(0.12 if stand else 0.155)*w
        knee=(kx,-0.35,0.01) if stand else (kx,0.0,0.43*h)
        ankle=(kx*1.04,foot_y+0.07,0.0) if stand else (kx,foot_y+0.06,0.49*h)
        cap((sd*0.11*w,0.0,0.0),knee,lw*1.15,lw,c.get('thigh',legs),0.03); cap(knee,ankle,lw,lw*0.85,legs,0.03)
        ell((kx*1.08,foot_y,0.06 if stand else 0.56*h),(0.105,0.07,0.15),c.get('shoe','skin'))
    if c.get('thobe') and stand:
        cap((0,0.04,-0.01),(0,foot_y+0.30,0.0),0.215*w,0.215*w,c['thobe'],0.06)
    elif c.get('thobe'):
        t=c['thobe']
        cap((0,0.0,0.06),(0,0.01,0.41*h),0.175*w,0.14*w,t,0.07)
        cap((0,-0.02,0.43*h),(0,foot_y+0.17,0.50*h),0.14*w,0.13*w,t,0.07)
    hy_=(0.235*w if c.get('fouta') else 0.215*w if c.get('thobe') else 0.135*(0.6+0.4*w))
    for sd in (-1,1):
        sh=(sd*0.185*(0.4+0.6*w),chest*0.82,-0.02)
        key='R' if sd>0 else 'L'
        custom=(gest or {}).get(key) or (c.get('pose') or {}).get(key)
        if custom and custom!='rest':
            el,hp,cdir,bdir,tdir,g=ARM(custom,sd,w)
        elif stand:
            el=(sd*(0.215*w+0.115),0.19,0.0); hp=(sd*(0.215*w+0.15),-0.01,0.03); cdir=(sd*0.12,-1,0.12); bdir=(sd*0.4,0,1); tdir=(-sd,0,0.5); g='rest'
        else:
            hp=(sd*0.11,hy_,0.27); el=(sd*0.30*w,max(0.19,(sh[1]+hp[1])/2-0.07),0.05); g='rest'; cdir=(-sd*0.15,-0.12,1); bdir=(0,1,0.1); tdir=(-sd,0,0.15)
        cap(sh,el,0.078*(0.6+0.4*w),0.066,sleeve,0.035); cap(el,hp,0.063,0.050,sleeve,0.02)
        hand(T,i,tuple(hp[k]+vn(cdir)[k]*0.085 for k in range(3)),cdir,bdir,tdir,g)
    if c.get('vest'):
        for s in (-1,1): cap((s*0.11*w,0.06,0.155*w),(s*0.10*w,chest*0.8,0.09*w),0.075*w,0.06,c['vest'],0.02)
    if c.get('bisht'):
        b=c['bisht']
        for s in (-1,1):
            cap((s*0.185*w,chest*0.86,-0.02),(s*0.25*w,-0.36 if stand else 0.02,0.02),0.085,0.12,b,0.05)
            cap((s*0.155*w,chest*0.82,0.07),(s*0.13*w,0.05,0.19*w),0.03,0.035,'gold')
        cap((0,chest*0.75,-0.11),(0,-0.38 if stand else 0.0,-0.12),0.18*w,0.23*w,b,0.06)
    if c.get('buttons'):
        for j in range(3): ell((0,0.12+j*0.09,0.215*w-j*0.012+(0.03 if w>1.15 else 0)),(0.017,0.017,0.017),c['buttons'])
    if c.get('collar'): P(3,T(0,chest*0.9,-0.015),(0,1,0),0.095,0.028,m=c['collar'],w=i)
    hy=chest+0.10+hr*0.92
    head=T(0,hy,0.01)
    ell((0,hy,0.01),(hr,hr*0.98,hr*0.96),'skin')
    H=lambda x,y,z:(x*hr,hy+y*hr,0.01+z*hr)
    hat=c.get('hat'); col=c.get('hatcol','white')
    if hat=='taqiyah': ell(H(0,0.66,-0.06),(0.83*hr,0.47*hr,0.83*hr),col); P(3,T(*H(0,0.62,-0.06)),(0,1,0),0.77*hr,0.028*hr/0.37,m=c.get('band','gold'),w=i)
    if hat=='cap':
        ell(H(0,0.62,-0.04),(0.95*hr,0.52*hr,0.95*hr),col); ell(H(0,0.60,0.88),(0.55*hr,0.075*hr,0.45*hr),col); ell(H(0,1.14,-0.04),(0.09*hr,0.06*hr,0.09*hr),'white')
    if hat=='ghutra':
        ell(H(0,0.17,-0.30),(1.14*hr,1.04*hr,1.0*hr),col)
        for s in (-1,1):
            cap(H(s*0.92,0.2,-0.2),H(s*1.02,-0.95,0.05),0.27*hr,0.20*hr,col,0.05)
        cap(H(0,0.0,-0.85),H(0,-1.15,-0.65),0.55*hr,0.6*hr,col,0.08)
        for yy,rr in ((0.73,0.80),(0.86,0.69)): P(3,T(*H(0,yy,-0.14)),(0,1,0),rr*hr,0.062*hr,m=c.get('agal','black'),w=i)
    if c.get('beard'):
        ell(H(0,-0.80,0.52),(0.55*hr,0.30*hr,0.36*hr),'beard',0.04); ell(H(0,-0.98,0.55),(0.3*hr,0.28*hr,0.24*hr),'beard',0.06)
    if c.get('glasses'):
        for s in (-1,1):
            P(3,T(*H(s*0.34,0.07,1.01)),f,0.205*hr,0.022*hr,m=c['glasses'],w=i)
            cap(H(s*0.545,0.09,0.99),H(s*0.97,0.12,0.25),0.016,0.016,c['glasses'])
        cap(H(-0.135,0.11,1.02),H(0.135,0.11,1.02),0.011,0.011,c['glasses'])
    yemen(c,i,T,f,cap,ell,chest,hy,hr,w,h,stand)
    who.append((*head,hr,yaw,mouth,eyes,c.get('blush',0.55)))
    if S!=1.0:  # enlarge the whole seated figure evenly around its hip: same face, same proportions
        sc=lambda p:tuple(hip[k]+(p[k]-hip[k])*S for k in range(3))
        groups[-1][:]=[(q[0],*sc(q[1:4]),*(sc(q[4:7]) if q[0] in (1,) else (tuple(v*S for v in q[4:7]) if q[0] in (0,2) else q[4:7])),q[7]*(S if q[0]!=3 or True else 1),q[8]*S,*q[9:]) for q in groups[-1]]
        h_=who[-1]; who[-1]=(*sc(h_[0:3]),h_[3]*S,*h_[4:])

def thobe(n,t,**k): return dict(name=n,thobe=t,body=t,legs=t,collar=t,**k)
def fouta(n,sh,f,**k): return dict(name=n,body=sh,sleeve=sh,collar=sh,legs='skin',thigh=f[0],fouta=f,**k)
CAST=[
 thobe('قصي','white',sit_scale=1.13,blush=0.0,sleeve='black',shoe='brown',coat='black',belt='gold',jambiya='fgreen',masht=('red','white')),
 fouta('أبو ثابت','black',('maroon','white','gold'),w=1.40,shoe='dgray',buttons='gold',belt='brown',hat='taqiyah',hatcol='white',shawl=('white','black')),
 fouta('سالم','white',('cream','red','brown'),w=0.78,h=1.14,hr=0.34,shoe='brown',buttons='red',belt='brown',straw=True),
 fouta('الشيخ حكيم','white',('brown','cream','white'),w=1.08,shoe='brown',buttons='gold',belt='black',shawl=('brown','gold'),masht=('white','cream'),beard=True,glasses='gold',blush=0.4),
 fouta('بدر','green',('navy','white','green'),w=1.28,h=0.96,hr=0.39,shoe='black',buttons='white',belt='black',hat='taqiyah',hatcol='green',glasses='black',shawl=('cream','green')),
 thobe('مازن','cream',w=0.82,h=0.84,hr=0.355,sleeve='blue',shoe='black',coat='blue',belt='gold',jambiya='brown',masht=('blue','white'),blush=0.75),
 thobe('نايف','white',w=1.02,h=1.05,sleeve='maroon',shoe='black',coat='maroon',belt='gold',jambiya='black',masht=('black','white')),
]

def sofa(o,yaw,half,cushions):
    T,f,r=frame(o,yaw); G()
    box=lambda p,b,rad,m:P(2,T(*p),b,rad,yaw=yaw,m=m)
    box((0,0.29,0),(half,0.19,0.50),0.08,'sofa'); box((0,0.80,-0.55),(half,0.50,0.16),0.14,'sofa')
    for s in (-1,1):
        box((s*(half+0.12),0.47,-0.06),(0.15,0.34,0.62),0.11,'sofa'); box((s*(half+0.12),0.83,-0.06),(0.17,0.035,0.62),0.03,'gold')
        for z in (-0.5,0.4): P(4,T(s*(half-0.05),0.07,z),r=0.05,r2=0.07,m='wood')
    box((0,0.135,0.49),(half,0.025,0.025),0.015,'gold')
    for x,col in cushions: box((x,0.73,-0.34),(0.24,0.23,0.085),0.08,col)

def furniture(empty=False):
    hx=(0,0,-2.45)
    sofa(hx,0,0.72,[(-0.42,'cush'),(0.42,'cush')])
    sofa((-2.35,0,-0.55),1.12,1.55,[(-1.2,'teal'),(-0.4,'cush'),(0.4,'teal'),(1.2,'cush')])
    sofa((2.35,0,-0.55),-1.12,1.55,[(-1.2,'cush'),(-0.4,'teal'),(0.4,'cush'),(1.2,'teal')])
    G()  # coffee table
    P(4,(0,0.40,-0.55),r=0.60,r2=0.035,m='wood'); P(3,(0,0.40,-0.55),(0,1,0),0.60,0.024,m='gold'); P(4,(0,0.2,-0.55),r=0.10,r2=0.2,m='wood'); P(4,(0,0.03,-0.55),r=0.34,r2=0.03,m='wood')
    n_=len(groups)
    G()  # dallah, cups, dates
    bx,by,bz=-0.17,0.435,-0.62
    P(4,(bx,by+0.015,bz),r=0.085,r2=0.015,m='gold'); P(0,(bx,by+0.11,bz),(0.12,0.095,0.12),m='gold'); P(1,(bx,by+0.17,bz),(bx,by+0.28,bz),0.052,0.07,m='gold',k=0.03)
    P(1,(bx,by+0.30,bz),(bx,by+0.40,bz),0.06,0.012,m='gold'); P(0,(bx,by+0.41,bz),(0.02,0.024,0.02),m='gold')
    P(1,(bx+0.08,by+0.12,bz),(bx+0.25,by+0.30,bz+0.02),0.03,0.012,m='gold',k=0.02); P(3,(bx-0.12,by+0.18,bz),(0,0,1),0.085,0.015,m='gold')
    for cx,cz in ((0.12,-0.36),(0.27,-0.45),(0.05,-0.22),(-0.3,-0.3)):
        P(4,(cx,by+0.035,cz),r=0.038,r2=0.037,m='white'); P(3,(cx,by+0.07,cz),(0,1,0),0.035,0.005,m='gold')
    P(4,(0.23,by+0.025,-0.72),r=0.15,r2=0.028,m='white')
    for j in range(9): a=j*2.4; rr=0.03+0.075*(j/9); P(0,(0.23+rr*math.cos(a),by+0.07+(0.03 if j<3 else 0),-0.72+rr*math.sin(a)),(0.042,0.027,0.03),m='brown')
    if empty: del groups[n_:]
    for s in (-1,1):  # floor lamps
        G(); x=s*2.0; z=-3.15
        P(4,(x,0.02,z),r=0.2,r2=0.03,m='gold'); P(1,(x,0,z),(x,1.55,z),0.022,0.022,m='gold'); P(4,(x,1.66,z),r=0.19,r2=0.17,m='glow')
        P(3,(x,1.83,z),(0,1,0),0.19,0.018,m='gold'); P(3,(x,1.49,z),(0,1,0),0.19,0.018,m='gold')
        G(); x=s*3.75; z=-2.7  # plants
        P(1,(x,0.08,z),(x,0.45,z),0.17,0.25,m='pot'); P(3,(x,0.6,z),(0,1,0),0.21,0.03,m='pot')
        for j in range(16):
            a=j*2.39; h_=0.8+0.55*((j*7)%10)/10; d=0.16+0.28*((j*3)%7)/7
            P(1,(x,0.55,z),(x+d*math.cos(a),h_+0.1,z+d*math.sin(a)),0.012,0.008,m='leaf'); P(0,(x+d*math.cos(a),h_+0.12,z+d*math.sin(a)),(0.13,0.055,0.09),m='leaf')
    G()  # hanging lantern and frame
    P(1,(0,3.6,-2.2),(0,2.98,-2.2),0.008,0.008,m='gold'); P(0,(0,2.82,-2.2),(0.14,0.17,0.14),m='glow')
    P(3,(0,2.98,-2.2),(0,1,0),0.09,0.022,m='gold'); P(3,(0,2.68,-2.2),(0,1,0),0.09,0.022,m='gold'); P(3,(0,2.82,-2.2),(0,1,0),0.145,0.012,m='gold')
    G()  # shelf with books
    for s in (-1,1):
        x=s*4.35
        for y in (1.55,2.25): P(2,(x,y,-1.6),(0.2,0.03,0.9),0.01,m='wood')
        cols=['red','teal','cream','green','blue','maroon']
        for j in range(14):
            z=-2.35+j*0.1; hh=0.17+0.07*((j*5)%4)/4; P(2,(x,1.58+hh,z),(0.14,hh,0.038),0.008,m=cols[(j+(s>0)*2)%6])

def build(mouths=(0,)*7,empty=False,poses=None,eyes=0):
    groups.clear(); who.clear(); furniture(empty)
    seats=[((0,0.64,-2.42),0)]
    for side,yaw,offs in ((-1,1.12,(-1.05,0.02,1.08)),(1,-1.12,(1.05,-0.02,-1.08))):
        T,f,r=frame((side*2.35,0,-0.55),yaw)
        for o in offs: seats.append((T(o,0.64,-0.06),yaw))
    # order: left sofa back->front, then right sofa back->front
    for i,(c,(hip,yaw)) in enumerate(zip(CAST,seats)):
        cc=dict(c)
        if i==0: cc['pose']={'R':'shrug'}
        if poses and i in poses: cc['pose']=poses[i]
        person(cc,hip,yaw,mouths[i],eyes)
    return seats

def solo(idx,mouth=0,eyes=0,stand=True,gest=None):
    groups.clear(); who.clear()
    person(CAST[idx],(0,0.75,0),0,mouth,eyes,stand,gest)
    if not stand: G(); P(4,(0,0.55,0),r=0.34,r2=0.05,m='wood'); P(4,(0,0.27,0),r=0.06,r2=0.27,m='gold'); P(4,(0,0.02,0),r=0.26,r2=0.02,m='gold')
def render(name,cam,ta,fov,W,H,mouths=(1,0,0,0,0,0,0),studio=False,keep=False):
    seats=None if keep else build(mouths)
    L=['cam %f %f %f %f %f %f %f %d %d'%(*cam,*ta,fov,W,H)]
    L+=['mat %f %f %f %f %f %d'%(*c,s,g,t) for c,s,g,t in MATS]
    L+=['who %f %f %f %f %f %d %d %f'%w for w in who]
    if studio: L.append('studio %d'%M('dgray')); L.append('lamp -1.8 2.2 -1.2 0.5 0.6 1.0 1.4')
    else:
        for s in (-1,1): L.append('lamp %f 1.75 -2.85 1.0 0.55 0.2 0.85'%(s*2.0))
        L.append('lamp 0 2.7 -1.9 1.0 0.66 0.3 0.9')
    for g in groups:
        L.append('g')
        L+=['p %d %f %f %f %f %f %f %f %f %f %d %f %d'%p for p in g]
    open(name+'.txt','w').write('\n'.join(L))
    subprocess.run(['./r',name+'.txt',name+'.ppm'],check=True)
    Image.open(name+'.ppm').save(name+'.png')
    return seats
if __name__=='__main__':
    pass
