import sys,math,os,json
sys.path.insert(0,'.')
from scene import *
os.makedirs('site/img',exist_ok=True); items=[]
def save(name,sec,cap):
    Image.open('g.png').save('site/img/%s.jpg'%name,quality=88); items.append((sec,name,cap))
    print(len(items),name,flush=True)
def orbit(ang,dist,y,ty,fov,W,H,tx=0.0):
    a=math.radians(ang); render('g',(tx+math.sin(a)*dist,y,math.cos(a)*dist),(tx,ty,0),fov,W,H,studio=True,keep=True)
place=[('wide',(0,2.7,5.0),(0,0.75,-1.3),44,'المجلس من الواجهة'),('right',(3.7,2.4,2.7),(-0.6,0.7,-1.3),48,'من اليمين'),
 ('left',(-3.7,2.4,2.7),(0.6,0.7,-1.3),48,'من اليسار'),('top',(0,4.9,2.6),(0,0.2,-1.1),46,'من الأعلى'),
 ('hostshot',(0,1.65,0.9),(0,1.15,-2.42),38,'لقطة المقدِّم'),('behind',(-1.35,2.75,-3.45),(0.35,0.55,-0.2),62,'من خلف المقدِّم'),
 ('lsofa',(1.2,1.7,0.9),(-2.3,0.85,-0.6),42,'أريكة اليمين في الصورة: ٢ و٣ و٤'),('rsofa',(-1.2,1.7,0.9),(2.3,0.85,-0.6),42,'أريكة الجهة المقابلة: ٥ و٦ و٧'),
 ('table',(0.5,1.5,0.9),(0,0.45,-0.55),34,'طاولة القهوة والتمر')]
for n,cam,ta,fov,cap in place:
    render('g',cam,ta,fov,1280,720,mouths=(2,0,0,0,0,0,0))
    if n=='lsofa': cap='أريكة اليسار: أبو ثابت وسالم والشيخ حكيم'
    if n=='rsofa': cap='أريكة اليمين: نايف ومازن وبدر'
    save(n,'المكان',cap)
seats=build()
for i,(hip,yaw) in enumerate(seats):
    a=yaw*0.85
    render('g',(hip[0]+math.sin(a)*3.1,hip[1]+1.05,hip[2]+math.cos(a)*3.1),(hip[0]+math.sin(yaw)*0.2,hip[1]+0.40,hip[2]+math.cos(yaw)*0.2),36,720,880,mouths=[2]*7 if i==0 else [0]*7)
    save('s%d_sit'%i,CAST[i]['name'],'جالسًا في المجلس')
POSES=(('pointme','hip',0,'يشير إليك'),('high','high',2,'يرحّب بيديه'),('pointme','shrug',3,'يشير ويلوّح'),('low','low',2,'يفرد يديه ويشرح'),
 ('shrug','shrug',1,'متعجِّب'),('thumb','hip',2,'إعجاب'),('side','side',3,'يشير إلى الجانبين'),('shrug','thumb',0,'يلوّح ويُعجب'))
for i,c in enumerate(CAST):
    sec=c['name']; p='p%d_'%i; top=0.75+(0.46*c.get('h',1)+0.1+c.get('hr',0.37)*0.92)
    solo(i,0)
    for k,(ang,lab) in enumerate(((0,'واقفًا من الأمام'),(40,'من زاوية مائلة'),(90,'من الجانب'),(180,'من الخلف'),(-90,'من الجانب الآخر'))):
        orbit(ang,4.4,1.45,1.05,30,720,900); save(p+'a%d'%k,sec,lab)
    orbit(12,2.3,1.15,0.98,30,720,720); save(p+'cloth',sec,'تفاصيل الملابس')
    for k,(m,e,lab) in enumerate(((0,0,'الوجه: ابتسامة'),(2,0,'الوجه: يتكلم'),(1,0,'الوجه: متعجِّب'),(3,1,'الوجه: ضاحك'))):
        solo(i,m,e); orbit(8 if k%2 else -8,2.0,top+0.12,top+0.02,30,720,720); save(p+'f%d'%k,sec,lab)
    w=c.get('w',1.0)
    for k,(L,R,m,lab) in enumerate(POSES):
        solo(i,m,gest={'L':L,'R':R}); orbit(0,3.9,1.4,1.1,30,720,800); save(p+'g%d'%k,sec,lab)
    for n,(nm,lab) in enumerate((('shrug','اليد عن قرب: كفٌّ مفتوحة'),('low','اليد عن قرب: مبسوطة للشرح'),('side','اليد عن قرب: يشير'),('thumb','اليد عن قرب: إعجاب'))):
        solo(i,0,gest={'R':nm}); el,hp,cd,*_=ARM(nm,1,w)
        t=(hp[0]+vn(cd)[0]*0.09,0.75+hp[1]+vn(cd)[1]*0.09,hp[2]+vn(cd)[2]*0.09)
        render('g',(t[0]+0.25,t[1]+0.12,t[2]+1.3),t,23,640,640,studio=True,keep=True); save(p+'h%d'%n,sec,lab)
    solo(i,0,stand=False); orbit(32,3.6,1.7,0.85,32,720,880); save(p+'stool',sec,'جالسًا على مقعد')
json.dump(items,open('site/items.json','w',encoding='utf-8'),ensure_ascii=False)
print('DONE')
