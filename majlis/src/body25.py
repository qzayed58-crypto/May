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

def b_garden(d, u, D):
    land(d, (110,185,240), (240,230,185), (120,165,80))
    glow(d, 800, 190, 130, (255,240,170), 28); d.ellipse([755,145,845,235], fill=(255,230,110))
    river(d, u); gardens(d, u)
    lab(d, 480, 130, 'جَنَّتَانِ', G_, 76)
    if u > D*.5: lab(d, 480, 270, 'أَعْنَابٌ وَنَخْلٌ وَزَرْعٌ وَنَهَرٌ', W_, 46)

def b_boast(d, u, D):
    land(d, (150,180,220), (245,210,160), (130,160,80))
    palm(d, 80, 700); palm(d, 880, 700)
    for x in (110,220,320): vine(d, x, 1140)
    man(d, 300, 940, 1.9, (150,40,50)); man(d, 700, 980, 1.3, (60,80,110))
    for i in range(12):
        p=(u*.4+i/12)%1; x=150+(i*97)%320; y=480+300*p
        d.ellipse([x-18,y-18,x+18,y+18], fill=(255,205,60), outline=(150,110,20), width=4)
    lab(d, 480, 130, '﴿أَنَا أَكْثَرُ مِنكَ مَالًا﴾', R_, 58)
    if u > D*.5: lab(d, 480, 270, '﴿وَأَعَزُّ نَفَرًا﴾', R_, 58)

def b_forever(d, u, D):
    land(d, (170,140,180), (250,180,120), (110,150,70))
    river(d, u); gardens(d, u)
    k = 480 - 90 + 90*ease(u/(D*.7))
    man(d, k, 1010, 1.6, (150,40,50))
    lab(d, 480, 130, '﴿مَا أَظُنُّ أَن تَبِيدَ هَٰذِهِ أَبَدًا﴾', R_, 52)
    if u > D*.55: lab(d, 480, 270, 'غُرُورٌ.. وَنِسْيَانٌ لِلْآخِرَةِ', W_, 46)

def b_advice(d, u, D):
    night(d, u)
    man(d, 480, 1060, 1.9, (60,100,140))
    for i,(t,c) in enumerate((('﴿أَكَفَرْتَ بِالَّذِي خَلَقَكَ', W_), ('مِن تُرَابٍ ثُمَّ مِن نُّطْفَةٍ', G_), ('ثُمَّ سَوَّاكَ رَجُلًا﴾', G_))):
        if u > D*.2*i: T(d, (480, 190+i*130), t, 54, c, stroke_width=3, stroke_fill=(15,18,35))

def b_masha(d, u, D):
    land(d, (30,90,100), (170,200,130), (90,140,70))
    glow(d, 480, 520, 380, (255,235,150), 28)
    for x in (110,850): palm(d, x, 700)
    for x in (110,260,700,850): vine(d, x, 1100)
    man(d, 480, 1030, 1.4, (240,240,230))
    T(d, (480,190), '«مَا شَاءَ اللَّهُ', 72, W_, stroke_width=4, stroke_fill=(20,50,40))
    T(d, (480,340), 'لَا قُوَّةَ إِلَّا بِاللَّهِ»', 68, G_, stroke_width=4, stroke_fill=(20,50,40))

def b_storm(d, u, D):
    land(d, (10,10,22), (60,45,60), (70,55,45))
    gardens(d, u, dead=u > D*.35)
    for i in range(7):
        x=i*160+30*math.sin(u*2+i); d.ellipse([x-130,40+(i%2)*60,x+130,190+(i%2)*60], fill=(40,40,55))
    if int(u*3)%3==0 and u<D*.75:
        x=300+(int(u*3)*137)%360
        d.line([(x,230),(x-50,420),(x+20,430),(x-60,660)], fill=(255,250,180), width=14)
    if u > D*.45: lab(d, 480, 330, '﴿وَأُحِيطَ بِثَمَرِهِ﴾', G_, 62)

def b_regret(d, u, D):
    land(d, (60,55,75), (140,110,100), (90,70,55))
    gardens(d, u, dead=True)
    k=int(34*math.sin(u*4))
    man(d, 480, 1060, 2.0, (110,70,70))
    for s in (-1,1): d.ellipse([480+s*(95+k)-28, 830, 480+s*(95+k)+28, 886], fill=(255,200,60))
    lab(d, 480, 130, '﴿يُقَلِّبُ كَفَّيْهِ﴾', W_, 62)
    if u > D*.45: lab(d, 480, 270, '﴿يَا لَيْتَنِي لَمْ أُشْرِكْ بِرَبِّي أَحَدًا﴾', R_, 46)

def b_end(d, u, D):
    vgrad(d, (25,40,80), (240,190,130))
    glow(d, 480, 860, 260, (255,235,170), 30); d.ellipse([370,750,590,970], fill=(255,225,130))
    d.rectangle([0,900,960,1200], fill=(50,70,55))
    for i,(t,c) in enumerate((('﴿هُنَالِكَ الْوَلَايَةُ لِلَّهِ الْحَقِّ', W_), ('هُوَ خَيْرٌ ثَوَابًا', G_), ('وَخَيْرٌ عُقْبًا﴾', G_))):
        T(d, (480, 190+i*135), t, 56, c, stroke_width=3, stroke_fill=(20,20,40))

SC = dict(blank=b_blank, garden=b_garden, boast=b_boast, forever=b_forever, advice=b_advice, masha=b_masha, storm=b_storm, regret=b_regret, end=b_end)
PTR = {}
