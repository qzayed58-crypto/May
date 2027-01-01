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

def b_well(d, u, D):
    night(d, u)
    d.rectangle([0,820,960,1200], fill=(75,58,40))
    d.ellipse([250,760,710,940], fill=(150,125,100)); d.ellipse([300,790,660,910], fill=(6,6,10))
    for x in (270,690): d.line([(x,850),(x,460)], fill=(110,75,45), width=26)
    d.line([(250,470),(710,470)], fill=(110,75,45), width=26)
    y=520+300*ease(u/(D*.8))
    d.line([(480,470),(480,y)], fill=(200,170,110), width=8); d.polygon([(445,y),(515,y),(502,y+60),(458,y+60)], fill=(150,95,50))
    lab(d, 480, 130, 'الْبِئْرُ', B_, 84)

def b_sold(d, u, D):
    land(d, (210,150,110), (245,200,140), (190,150,95))
    for x,y in ((180,760),(720,720)): d.polygon([(x-230,900),(x,y-160),(x+230,900)], fill=(170,125,75))
    for i in range(10):
        p=ease((u-i*.2)*1.5); x=300+(i%4)*120; y=300+(1000-300)*p - (i//4)*45
        if p>0: d.ellipse([x-34,y-22,x+34,y+22], fill=(215,215,225), outline=(110,110,125), width=5)
    lab(d, 480, 130, '﴿بِثَمَنٍ بَخْسٍ﴾', W_, 70)

def b_door(d, u, D):
    vgrad(d, (50,25,45), (120,60,50))
    for k,x in enumerate((110,380,650)):
        d.rounded_rectangle([x,360,x+200,940], 20, fill=(95,55,35), outline=(230,190,90), width=8)
        d.ellipse([x+150,640,x+175,665], fill=(255,215,90))
    glow(d, 480, 1000, 200, (255,235,160), 25)
    lab(d, 480, 130, '﴿مَعَاذَ اللَّهِ﴾', G_, 92)
    if u > D*.45: lab(d, 480, 260, 'تَقْوَى.. وَلَوْ أُغْلِقَتِ الْأَبْوَابُ', W_, 48)

def b_jail(d, u, D):
    vgrad(d, (20,20,28), (60,55,55))
    d.rounded_rectangle([330,330,630,620], 130, fill=(120,160,200))
    glow(d, 480, 470, 130, (255,240,190), 30)
    for x in range(370,630,65): d.line([(x,320),(x,630)], fill=(35,35,40), width=20)
    d.polygon([(380,620),(580,620),(760,1200),(200,1200)], fill=(255,230,160,45))
    for i in range(7):
        x=130+i*42; d.ellipse([x,900+(i%2)*14,x+55,940+(i%2)*14], outline=(150,150,160), width=11)
    lab(d, 480, 130, 'السِّجْنُ', W_, 84)
    if u > D*.45: lab(d, 480, 1045, 'صَبْرٌ.. بِضْعَ سِنِينَ', G_, 54)

def b_palace(d, u, D):
    land(d, (120,190,240), (250,230,180), (170,140,80))
    for x in (130,300,660,830):
        d.rectangle([x-35,330,x+35,700], fill=(235,210,160)); d.rectangle([x-52,300,x+52,345], fill=(200,160,80))
    d.polygon([(80,300),(480,150),(880,300)], fill=(215,180,110))
    d.rounded_rectangle([390,480,570,700], 30, fill=(160,40,60), outline=(255,210,90), width=10)
    for i in range(22):
        x=40+i*42; h=(150+40*(i%3))*ease((u-i*.08)*.8)
        d.line([(x,1100),(x+6*math.sin(u*2+i),1100-h)], fill=(190,150,50), width=7)
        d.ellipse([x-13,1100-h-42,x+13,1100-h+6], fill=(255,210,80))
    if u > D*.4: lab(d, 480, 800, 'عَلَى خَزَائِنِ مِصْرَ', W_, 58)

def b_forgive(d, u, D):
    vgrad(d, (30,60,100), (240,190,140))
    glow(d, 480, 760, 340, (255,235,170), 30)
    heart(d, 480, 760, 140+8*math.sin(u*3), (235,80,100))
    for i in range(14):
        p=(u*.25+i/14)%1; sparkle(d, 160+(i*173)%640, 1100-600*p, 16*(1-p)+5, (255,240,180))
    T(d, (480,190), '﴿لَا تَثْرِيبَ', 76, W_, stroke_width=4, stroke_fill=(20,30,60))
    T(d, (480,340), 'عَلَيْكُمُ الْيَوْمَ﴾', 72, G_, stroke_width=4, stroke_fill=(20,30,60))

def b_v(d, u, D):
    verse_(d, u, D, [('﴿قَالَ أَنَا يُوسُفُ وَهَٰذَا أَخِي', W_), ('قَدْ مَنَّ اللَّهُ عَلَيْنَا', W_), ('إِنَّهُ مَن يَتَّقِ وَيَصْبِرْ', G_), ('فَإِنَّ اللَّهَ لَا يُضِيعُ', B_), ('أَجْرَ الْمُحْسِنِينَ﴾', B_)], 260, 165)

def b_two(d, u, D):
    night(d, u)
    for i,(t,c) in enumerate((('التَّقْوَى: تَتْرُكُ الْحَرَامَ', (170,240,170)), ('الصَّبْرُ: تَثْبُتُ عِنْدَ الْبَلَاءِ', B_), ('وَالنَّتِيجَةُ: لَا يَضِيعُ أَجْرُكَ', G_))):
        p=ease((u-D*.22*i)*2)
        if p<=0: continue
        y=300+i*250; x=480-(1-p)*900
        d.rounded_rectangle([x-390,y-85,x+390,y+85], 30, fill=(20,30,60,230), outline=(255,207,58), width=6)
        T(d, (x,y), t, 54, c)

SC = dict(blank=b_blank, well=b_well, sold=b_sold, door=b_door, jail=b_jail, palace=b_palace, v=b_v, forgive=b_forgive, two=b_two)
PTR = {}
