import sys; sys.path.insert(0,'.')
import compose3 as c
from PIL import Image
print(c.TOTAL,len(c.chunks))
o=Image.new('RGB',(2160,1280))
for k,i in enumerate([0,2,7,9,13,17,22,25,30,32,33,36]):
    ch=c.chunks[i]; tt=ch['a']+(ch['b']-ch['a'])*(.95 if i!=2 else .6)
    o.paste(c.frame_at(tt).resize((360,640)),((k%6)*360,(k//6)*640))
o.save('ep3/test.jpg')
