import sys; sys.path.insert(0,'.')
exec(open('gen.py',encoding='utf-8').read().split("place=[")[0])
out=[]
for gs in ('open','back','palmup','point','up','pinch','thumb'):
    solo(0,0,gest={'R':gs}); hx=0.215+(0.14 if gs=='point' else 0.17); hy=0.75+(0.36 if gs=='point' else 0.27 if gs in ('palmup','pinch') else 0.46)+(0 if gs in ('palmup','pinch') else 0.07)
    hz=0.42 if gs in ('point','palmup','pinch') else 0.27
    off=(0.75,0.62,1.05) if gs in ('palmup','pinch') else (0.85,0.25,1.15) if gs=='point' else (0.25,0.08,1.35)
    render('g',(hx+off[0],hy+off[1],hz+off[2]),(hx,hy,hz),23,400,400,studio=True,keep=True); out.append(Image.open('g.png').copy())
solo(1,2,gest={'R':'palmup','L':'palmup'}); orbit(0,3.6,1.5,1.05,30,400,400); out.append(Image.open('g.png').copy())
o=Image.new('RGB',(1600,800))
for n,im in enumerate(out): o.paste(im,((n%4)*400,(n//4)*400))
o.save('mid.png')
