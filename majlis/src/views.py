import sys,math
sys.path.insert(0,'.')
from scene import *
def closeups():
    seats=build()
    seats=list(seats)
    for i,(hip,yaw) in enumerate(seats):
        a=yaw*0.85
        cam=(hip[0]+math.sin(a)*3.1,hip[1]+1.05,hip[2]+math.cos(a)*3.1)
        render('c%d'%i,cam,(hip[0]+math.sin(yaw)*0.2,hip[1]+0.40,hip[2]+math.cos(yaw)*0.2),36,540,660,mouths=[2]*7 if i==0 else [0]*7)
    F=lambda s:ImageFont.truetype('/tmp/a/work/Amiri-Bold.ttf',s)
    sheet=Image.new('RGB',(540*4+50,660*2+30+2*90),(28,24,34)); d=ImageDraw.Draw(sheet)
    for i,c in enumerate(CAST):
        col=i%4; row=i//4; x=10+col*550; y=10+row*760
        sheet.paste(Image.open('c%d.png'%i),(x,y))
        d.text((x+270,y+705),'%s .%s'%(c['name'],'١٢٣٤٥٦٧'[i]) if False else '%s - %s'%('١٢٣٤٥٦٧'[i],c['name']),font=F(58),fill=(255,224,120),anchor='mm',direction='rtl',language='ar')
    d.text((10+3*550+270,10+760+330),'مراجعة الشخصيات',font=F(58),fill=(230,230,240),anchor='mm',direction='rtl',language='ar')
    sheet.save('شخصيات المجلس.png')
def place():
    V=[('wide',(0,2.7,5.0),(0,0.75,-1.3),44,'١ - الواجهة'),
       ('right',(3.7,2.4,2.7),(-0.6,0.7,-1.3),48,'٢ - من اليمين'),
       ('left',(-3.7,2.4,2.7),(0.6,0.7,-1.3),48,'٣ - من اليسار'),
       ('top',(0,4.9,2.6),(0,0.2,-1.1),46,'٤ - من الأعلى'),
       ('host',(0.0,1.65,0.9),(0,1.15,-2.42),38,'٥ - لقطة المقدِّم'),
       ('behind',(-1.35,2.75,-3.45),(0.35,0.55,-0.2),62,'٦ - من خلف المقدِّم')]
    F=ImageFont.truetype('/tmp/a/work/Amiri-Bold.ttf',52)
    for n,cam,ta,fov,label in V:
        render(n,cam,ta,fov,1280,720,mouths=(2,0,0,0,0,0,0))
        im=Image.open(n+'.png'); d=ImageDraw.Draw(im,'RGBA')
        w=d.textlength(label,font=F,direction='rtl',language='ar'); d.rounded_rectangle((1280-w-60,14,1266,96),18,fill=(0,0,0,170))
        d.text((1243,55),label,font=F,fill=(255,224,120),anchor='rm',direction='rtl',language='ar'); im.save(n+'_l.png')
    s=Image.new('RGB',(1280*2+30,720*3+40),(28,24,34))
    for k,(n,*_) in enumerate(V): s.paste(Image.open(n+'_l.png'),(10+(k%2)*1290,10+(k//2)*730))
    s.save('زوايا المجلس.png')
if __name__=='__main__':
    place(); closeups()
