import sys; sys.path.insert(0,'.')
from scene import *
for name,sleeve in (('hq','skin'),('hh','brown')):
    groups.clear(); who.clear(); G()
    d=vn((-0.55,0.80,0.12))
    P(1,(0.62,1.28,0.0),(0.075,1.90,0),0.085,0.052,m=sleeve)
    hand(lambda x,y,z:(x,y,z),-1,(0,2,0),d,(0.1,0.2,1),(-0.8,-0.55,0.1),'point')
    G(); P(2,(0,2,-1.0),(3,1.9,0.05),0.01,m='key')
    L=['cam 0.08 1.92 2.0 0.08 1.92 0 36 700 1000']
    L+=['mat %f %f %f %f %f %d'%(*c,s,g,t) for c,s,g,t in MATS]
    L.append('studio %d'%M('key'))
    for g in groups:
        L.append('g'); L+=['p %d %f %f %f %f %f %f %f %f %f %d %f %d'%p for p in g]
    open('ep1/%s.txt'%name,'w').write('\n'.join(L))
    subprocess.run(['./r','ep1/%s.txt'%name,'ep1/%s.ppm'%name],check=True)
    Image.open('ep1/%s.ppm'%name).save('ep1/%s.png'%name)
