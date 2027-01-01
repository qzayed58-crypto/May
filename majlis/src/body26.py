def b_blank(d, u, D):
    vgrad(d, (2,3,8), (12,10,22)); stars(d, u, 30, 1150)

W_, G_, B_, R_ = (255,255,255), (255,215,90), (170,215,255), (255,170,140)

W_, G_, B_, R_ = (255,255,255), (255,215,90), (170,215,255), (255,170,140)

def land(d, sky1, sky2, ground):
    vgrad(d, sky1, sky2); d.rectangle([0,640,960,1200], fill=ground)

def palm(d, x, y, s=1.0, col=(50,130,60)):
    d.line([(x,y),(x+8*s,y-260*s)], fill=(130,90,50), width=int(18*s))
    for k in range(6):
        a=-math.pi/2+(k-2.5)*.55
        d.line([(x+8*s,y-260*s),(x+8*s+80*s*math.cos(a), y-260*s+80*s*math.sin(a)+40*s)], fill=col, width=int(16*s))

def vine(d, x, y, g=1.0, dead=False):
    d.line([(x,y),(x,y-60)], fill=(110,75,45), width=9)
    d.ellipse([x-42,y-105,x+42,y-45], fill=(120,95,60) if dead else (70,150,65))
    if not dead and g>.5:
        for i,(dx,dy) in enumerate(((-12,0),(4,0),(-4,13),(12,-12),(-20,-12))):
            d.ellipse([x+dx-8,y-68+dy,x+dx+8,y-52+dy], fill=(130,70,160))

def river(d, u, col=(70,160,220)):
    d.rectangle([430,640,530,1200], fill=col)
    for i in range(9):
        y=660+((u*90+i*65)%520); d.line([(450,y),(510,y)], fill=(210,240,255), width=5)

def gardens(d, u, dead=False):
    for x in (20,330,630,940): palm(d, x, 660, 1.0, (120,100,60) if dead else (50,130,60))
    for r,y in enumerate((760,890,1020,1150)):
        for x in (80,190,300,660,770,880):
            vine(d, x+(r%2)*25, y, 1, dead)

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.85*i/len(L): T(d, (480, top + i*step), l, 52, c)

def box(d, x, y, s, col, rib):
    d.rectangle([x-90*s,y-70*s,x+90*s,y+80*s], fill=col)
    d.rectangle([x-102*s,y-105*s,x+102*s,y-65*s], fill=col, outline=rib, width=5)
    d.rectangle([x-14*s,y-105*s,x+14*s,y+80*s], fill=rib)
    for k in (-1,1): d.ellipse([x+k*30*s-30*s,y-140*s,x+k*30*s+30*s,y-105*s], outline=rib, width=int(13*s))

def b_old(d, u, D):
    land(d, (110,105,120), (160,140,130), (110,90,75))
    sw=15*math.sin(u*1.5); c=(130,120,105)
    d.polygon([(330+sw,450),(450,420),(510,420),(630-sw,450),(700,580),(610,620),(590,560),(600,900),(540,870),(500,915),(440,875),(360,900),(370,560),(350,620),(260,580)], fill=c)
    for x,y in ((420,640),(530,760),(470,520)):
        d.rectangle([x-35,y-30,x+35,y+30], fill=(100,85,75), outline=(60,50,40), width=4)
    lab(d, 480, 130, 'ثَوْبٌ قَدِيمٌ مُمَزَّقٌ', W_, 56)
    if u > D*.5: lab(d, 480, 1045, 'مَا لَا أُرِيدُهُ!', R_, 56)

def b_love(d, u, D):
    land(d, (40,70,110), (220,170,130), (110,80,60))
    glow(d, 480, 600, 320, (255,230,150), 28)
    y=640+18*math.sin(u*2); box(d, 480, y, 1.7, (170,40,60), (255,205,70))
    for i in range(10):
        a=i*math.pi/5+u*.5
        heart(d, 480+300*math.cos(a), 640+240*math.sin(a), 24, (255,120,130))
    lab(d, 480, 130, 'مِمَّا تُحِبُّونَ', G_, 72)

def b_v(d, u, D):
    verse_(d, u, D, [('﴿لَن تَنَالُوا الْبِرَّ', W_), ('حَتَّىٰ تُنفِقُوا مِمَّا تُحِبُّونَ', G_), ('وَمَا تُنفِقُوا مِن شَيْءٍ', W_), ('فَإِنَّ اللَّهَ بِهِ عَلِيمٌ﴾', B_)], 300, 170)

def b_bayr(d, u, D):
    land(d, (110,185,240), (245,225,175), (140,160,85))
    glow(d, 800, 190, 130, (255,240,170), 28); d.ellipse([755,145,845,235], fill=(255,230,110))
    for x,y,k in ((90,700,1.3),(250,660,1.0),(720,660,1.0),(880,710,1.4),(180,950,1.6),(820,960,1.5)): palm(d, x, y, k)
    d.ellipse([340,880,620,1010], fill=(150,130,110)); d.ellipse([375,900,585,985], fill=(60,150,220))
    for i in range(3):
        r=20+((u*40+i*30)%90); d.ellipse([480-r,942-r*.4,480+r,942+r*.4], outline=(200,235,255), width=4)
    lab(d, 480, 130, 'بَيْرَحَاءُ', G_, 80)
    if u > D*.45: lab(d, 480, 270, 'أَحَبُّ مَالِهِ إِلَيْهِ', W_, 54)

def b_share(d, u, D):
    land(d, (60,110,140), (230,200,150), (150,130,90))
    palm(d, 480, 700, 1.5)
    q=ease(u/(D*.6))
    for i,x in enumerate((110,300,660,850)):
        man(d, x, 1050, 1.0, ((90,110,150),(150,90,60),(80,130,90),(130,80,120))[i])
        px=480+(x-480)*q; py=420+360*q
        d.ellipse([px-30,py-30,px+30,py+30], fill=(150,85,40))
        d.line([(px,py-30),(px+22,py-55)], fill=(60,140,60), width=10)
    lab(d, 480, 130, 'فِي الْأَقْرَبِينَ', G_, 68)

def b_bakh(d, u, D):
    vgrad(d, (20,70,60), (190,160,90))
    glow(d, 480, 560, 380, (255,230,140), 28)
    for i in range(30):
        p=(u*.25+i/30)%1; x=110+(i*137)%740; y=1100-750*p
        d.ellipse([x-20,y-20,x+20,y+20], fill=(255,205,60), outline=(160,115,20), width=4)
    T(d, (480,200), '«بَخٍ!', 80, W_, stroke_width=4, stroke_fill=(20,40,30))
    T(d, (480,350), 'ذَلِكَ مَالٌ رَابِحٌ»', 68, G_, stroke_width=4, stroke_fill=(20,40,30))

def b_any(d, u, D):
    night(d, u)
    for i,(t,c) in enumerate((('وَقْتٌ تُحِبُّهُ', R_), ('طَعَامٌ تَشْتَهِيهِ', G_), ('مَالٌ تَحْرِصُ عَلَيْهِ', (170,240,170)))):
        p=ease((u-D*.22*i)*2)
        if p<=0: continue
        y=300+i*250; x=480-(1-p)*900
        d.rounded_rectangle([x-370,y-85,x+370,y+85], 30, fill=(20,30,60,230), outline=(255,207,58), width=6)
        T(d, (x,y), t, 60, c)

def b_alim(d, u, D):
    night(d, u)
    glow(d, 480, 700, 300, (255,235,160), 30)
    heart(d, 480, 700, 130+8*math.sin(u*3), (235,80,100))
    T(d, (480,200), '﴿فَإِنَّ اللَّهَ', 72, W_, stroke_width=3, stroke_fill=(10,15,35))
    T(d, (480,350), 'بِهِ عَلِيمٌ﴾', 76, G_, stroke_width=3, stroke_fill=(10,15,35))

SC = dict(blank=b_blank if 'b_blank' in globals() else b_alim, old=b_old, love=b_love, v=b_v, bayr=b_bayr, share=b_share, bakh=b_bakh, any=b_any, alim=b_alim)
PTR = {}
