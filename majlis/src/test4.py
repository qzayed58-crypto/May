import sys; sys.path.insert(0,'.')
exec(open('gen.py',encoding='utf-8').read().split("place=[")[0])
exec("POSES"+open('gen.py',encoding='utf-8').read().split("\nPOSES")[1].split("for i,c in")[0])
o=Image.new('RGB',(1600,880))
for k,(L,R,m,lab) in enumerate(POSES):
    solo(0 if k!=3 else 1,m,gest={'L':L,'R':R}); orbit(0,3.9,1.4,1.1,30,400,440); o.paste(Image.open('g.png'),((k%4)*400,(k//4)*440))
o.save('mid.png')
