import sys; sys.path.insert(0,'.')
import compose4 as c
from PIL import Image
print(c.TOTAL,len(c.chunks))
o=Image.new('RGB',(2160,1280))
for k,i in enumerate([0,3,7,11,14,19,21,24,28,29,12,6]):
    ch=c.chunks[i]; tt=ch['a']+(ch['b']-ch['a'])*(.95 if i!=3 else .6)
    o.paste(c.frame_at(tt).resize((360,640)),((k%6)*360,(k//6)*640))
o.save('ep4/test.jpg')
