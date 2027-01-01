import sys,json,math,os; sys.path.insert(0,'.')
from scene import *
os.makedirs('ep1',exist_ok=True)
W,H=900,1600; meta={}; PART=int(sys.argv[1])
def emit(name,cam,ta,fov,mouths,parch=None,eyes=0,poses=None,who_i=None,w=W,h=H):
    seats=build(mouths,empty=True,poses=poses,eyes=eyes)
    if parch is not None:
        G(); P(2,(0,0.441,-0.55),(0.36,0.006,0.45),0.004,yaw=parch,m='key')
    L=['cam %f %f %f %f %f %f %f %d %d'%(*cam,*ta,fov,w,h)]
    L+=['mat %f %f %f %f %f %d'%(*c,s,g,t) for c,s,g,t in MATS]
    L+=['who %f %f %f %f %f %d %d %f'%x for x in who]
    for s in (-1,1): L.append('lamp %f 1.75 -2.85 1.0 0.55 0.2 0.85'%(s*2.0))
    L.append('lamp 0 2.7 -1.9 1.0 0.66 0.3 0.9')
    for gr in groups:
        L.append('g'); L+=['p %d %f %f %f %f %f %f %f %f %f %d %f %d'%p for p in gr]
    m=dict(cam=cam,ta=ta,fov=fov,yaw=parch,w=w,h=h)
    if who_i is not None: m['head']=who[who_i][:4]
    meta[name]=m; json.dump(meta,open('ym/meta%d.json'%PART,'w'))
    if os.path.exists('ym/%s.png'%name): return
    open('ym/s%d.txt'%PART,'w').write('\n'.join(L))
    subprocess.run(['./r','ym/s%d.txt'%PART,'ym/s%d.ppm'%PART],check=True)
    Image.open('ym/s%d.ppm'%PART).save('ym/%s.tmp.png'%name); os.rename('ym/%s.tmp.png'%name,'ym/%s.png'%name); print(name,flush=True)
def spk(i):
    hip,yaw=build((0,)*7)[i]; f=(math.sin(yaw),0,math.cos(yaw))
    cam=(hip[0]+f[0]*4.3,2.75,hip[2]+f[2]*4.3); ta=(hip[0]+f[0]*1.0,0.62,hip[2]+f[2]*1.0); return cam,ta,yaw
def one(i,pose=None,tag=''):
    cam,ta,yaw=spk(i)
    for m in (0,2,3):
        mm=[0]*7; mm[i]=m
        emit('c%d%s_%d'%(i,tag,m),cam,ta,47,tuple(mm),parch=yaw,poses={i:pose} if pose else ({0:{}} if i==0 else None),who_i=i)
WIDE=((0,3.6,5.9),(0,0.7,-1.3),46)
jobs=[lambda:emit('wide_empty',*WIDE,(0,)*7,w=1080,h=880), lambda:emit('wide_parch',*WIDE,(0,)*7,parch=0.0,w=1080,h=880),
 lambda:emit('wide_end',*WIDE,(3,2,2,2,2,2,2),parch=0.0,w=1080,h=880), lambda:emit('top',(0,3.1,0.02),(0,0.44,-0.55),46,(0,)*7),
 lambda:one(0), lambda:one(5), lambda:one(4), lambda:one(2), lambda:one(3), lambda:one(1), lambda:one(6), lambda:one(0,{'R':'down'},'p'), lambda:one(3,{'L':'down'},'p')]
for j in jobs[PART::2]: j()
print('DONE')
