def b_blank(d, u, D):
    vgrad(d, (2,3,8), (12,10,22)); stars(d, u, 30, 1150)

SILK = (235,245,255,230)
def web(d, cx, cy, r, g=1.0, broken=0.0, u=0.0):
    n = 12
    for i in range(n):
        if i/n > g: break
        a = i*2*math.pi/n
        drift = broken*(260 + 60*(i % 4))
        sx = drift*math.cos(a*.3) if broken else 0; sy = drift*.5*math.sin(a*2) if broken else 0
        inner = r*.55*broken
        d.line([(cx+inner*math.cos(a)+sx, cy+inner*math.sin(a)+sy), (cx+r*math.cos(a)+sx, cy+r*math.sin(a)+sy)], fill=SILK, width=4)
    for k, f in enumerate((.25, .45, .65, .85, 1.0)):
        for i in range(n):
            if (k*n+i)/(5*n) > g: break
            a, b = i*2*math.pi/n, (i+1)*2*math.pi/n
            sx = broken*(300*math.cos(i*2.4+k) + 150); sy = broken*(250*math.sin(i*1.7+k*2)) + broken*broken*200
            d.line([(cx+f*r*math.cos(a)+sx, cy+f*r*math.sin(a)+sy), (cx+f*r*math.cos(b)+sx+40*broken, cy+f*r*math.sin(b)+sy-30*broken)], fill=SILK, width=3)

def spider(d, x, y, s):
    for sd in (-1, 1):
        for i in range(4):
            d.line([(x, y), (x+sd*60*s, y-50*s+i*30*s), (x+sd*88*s, y+(-10+i*34)*s)], fill=(30,22,28), width=max(2, int(9*s)), joint='curve')
    d.ellipse([x-32*s, y-22*s, x+32*s, y+48*s], fill=(45,30,38)); d.ellipse([x-22*s, y-48*s, x+22*s, y-8*s], fill=(45,30,38))
    for sd in (-1, 1): d.ellipse([x+sd*9*s-5*s, y-36*s, x+sd*9*s+5*s, y-26*s], fill=(255,80,60))

def land(d, u, dark=0.0):
    mix = lambda a, b: tuple(int(p+(q-p)*dark) for p, q in zip(a, b))
    vgrad(d, mix((95,150,215), (20,24,40)), mix((235,215,180), (70,70,90)))
    d.ellipse([-300, 940, 1260, 1600], fill=mix((120,150,80), (40,48,45)))

def house(d, g, broken, u):
    web(d, 480, 600, 390, g, broken, u)

def b_house(d, u, D):
    land(d, u)
    g = ease(u/(D*.75))*1.05
    house(d, g, 0, u)
    if g < 1:
        a = g*2*math.pi*5
        spider(d, 480+(100+270*g)*math.cos(a), 600+(100+270*g)*math.sin(a), .7)
    else: spider(d, 700, 330, .7)
    q = ease((u - D*.45)/(D*.45))
    man(d, 120 + 360*q, 900 - 40*q, 1.25, (45,30,35), walk=u if 0 < q < 1 else 0)
    if q >= 1: lab(d, 480, 1045, 'بَيْتِي يَحْمِينِي!', (255,230,150), 58)

def b_gale(d, u, D):
    dark = ease(u/(D*.25))
    land(d, u, dark)
    br = ease((u - D*.35)/(D*.45))
    if br < 1: house(d, 1.05, br, u)
    if u > D*.2:
        for i in range(26):
            x = (u*950 + i*173) % 1400 - 250; y = 120 + (i*101) % 850
            d.line([(x, y), (x+130, y+12*math.sin(i))], fill=(220,230,245,150), width=5)
        for i in range(9):
            x = (u*620 + i*211) % 1300 - 150; y = 200 + (i*137) % 800 + 60*math.sin(u*5+i)
            d.ellipse([x-18, y-9, x+18, y+9], fill=(150,120,60))
    shake = 7*math.sin(u*30) if br > 0 else 0
    man(d, 480+shake, 860+40*br, 1.25, (45,30,35) if br < .6 else (110,105,125), ears=br > .5)
    if br > .1: spider(d, 700 + 500*br, 330 - 200*br, .7)
    if u > D*.82: lab(d, 480, 1045, 'تَمَزَّقَ الْبَيْتُ!', (255,160,130), 62)

def b_verse(d, u, D):
    vgrad(d, (10,18,40), (45,40,70)); stars(d, u, 30, 300)
    web(d, 120, 1080, 200, 1.05)
    spider(d, 120, 1080, .5)
    L = [('﴿مَثَلُ الَّذِينَ اتَّخَذُوا', (255,255,255), 0), ('مِن دُونِ اللَّهِ أَوْلِيَاءَ', (255,170,140), .12),
         ('كَمَثَلِ الْعَنكَبُوتِ اتَّخَذَتْ بَيْتًا', (255,255,255), .3), ('وَإِنَّ أَوْهَنَ الْبُيُوتِ', (255,255,255), .5),
         ('لَبَيْتُ الْعَنكَبُوتِ', (255,215,90), .62), ('لَوْ كَانُوا يَعْلَمُونَ﴾', (170,240,170), .8)]
    for i, (l, c, f) in enumerate(L):
        if u > D*f: T(d, (480, 180 + i*135), l, 58, c)

def b_awliya(d, u, D):
    vgrad(d, (45,25,55), (110,70,60))
    man(d, 480, 1040, 1.3, (20,15,25))
    items = (((190,270), 'صَنَمٌ'), ((480,200), 'مَالٌ'), ((770,270), 'جَاهٌ'))
    for i, ((x, y), t) in enumerate(items):
        if u > D*.2*i:
            d.line([(480, 790), (x, y+90)], fill=SILK, width=4)
            glow(d, x, y, 110, (255,215,110), 16); d.ellipse([x-95, y-95, x+95, y+95], fill=(228,176,52))
            T(d, (x, y), t, 64, (40,25,20))
    if u > D*.6: lab(d, 480, 560, 'يَرْجُونَ النَّصْرَ وَالنَّفْعَ', (255,230,150), 52)

def b_weak(d, u, D):
    seg = min(2, int(u/max(D/3, .1)))
    bg = [((255,150,60), (255,220,150)), ((120,170,220), (220,240,255)), ((35,45,70), (90,100,130))][seg]
    vgrad(d, *bg)
    d.ellipse([-300, 940, 1260, 1600], fill=(100,115,85))
    web(d, 480, 640, 340, 1.05)
    man(d, 480 + (6*math.sin(u*28) if seg else 0), 860, 1.25, (45,30,35))
    if seg == 0:
        glow(d, 800, 170, 150, (255,230,120), 40); d.ellipse([725, 95, 875, 245], fill=(255,215,60))
    else:
        for i in range(40):
            x = (i*83) % 960; y = (u*(260 if seg == 1 else 800) + i*97) % 950
            if seg == 1: d.ellipse([x-7, y-7, x+7, y+7], fill=(255,255,255,230))
            else: d.line([(x, y), (x-12, y+44)], fill=(130,180,240,220), width=5)
    lab(d, 480, 1045, ['لَا يَقِي حَرًّا', 'وَلَا بَرْدًا', 'وَلَا مَطَرًا'][seg], (255,230,150), 66)

def b_strong(d, u, D):
    vgrad(d, (15,40,55), (50,90,100))
    d.line([(80, 300), (880, 300)], fill=(130,95,60), width=44)
    y = 700 + 25*math.sin(u*2)
    d.line([(480, 320), (480, y)], fill=SILK, width=5)
    spider(d, 480, y+40, 1.6)
    lab(d, 480, 130, 'الْخَيْطُ مَتِينٌ', (170,240,170), 60)
    if u > D*.5: lab(d, 480, 1045, 'لَكِنَّ الْبَيْتَ لَا يَحْمِي', (255,160,130), 60)

def b_know(d, u, D):
    vgrad(d, (20,15,45), (60,45,90)); stars(d, u, 40, 1100)
    lab(d, 480, 160, '﴿لَوْ كَانُوا يَعْلَمُونَ﴾', (170,240,170), 62)
    lab(d, 480, 430, 'وَهْنُ الْبَيْتِ يَعْرِفُهُ النَّاسُ', (220,225,240), 48)
    if u > D*.3:
        d.line([(180, 370), (780, 490)], fill=(235,70,60), width=14); d.line([(780, 370), (180, 490)], fill=(235,70,60), width=14)
    if u > D*.55:
        arrow(d, (480, 540), (480, 700), ease((u - D*.55)*2), (255,215,90), 16)
        lab(d, 480, 800, 'لَوْ عَلِمُوا أَنَّ أَوْلِيَاءَهُمْ', (255,230,150), 52)
        lab(d, 480, 950, 'مِثْلُ هَذَا الْبَيْتِ!', (255,230,150), 56)

def b_aziz(d, u, D):
    vgrad(d, (6,10,40), (60,80,140)); stars(d, u, 70, 800)
    for x, h in ((150, 420), (480, 560), (820, 380)):
        d.polygon([(x-300, 1200), (x, 1200-h), (x+300, 1200)], fill=(40,45,70)); d.polygon([(x-60, 1200-h+84), (x, 1200-h), (x+60, 1200-h+84)], fill=(230,235,245))
    T(d, (480, 160), '﴿إِنَّ اللَّهَ يَعْلَمُ مَا يَدْعُونَ', 56, (255,255,255))
    T(d, (480, 280), 'مِن دُونِهِ مِن شَيْءٍ', 56, (255,255,255))
    if u > D*.55: T(d, (480, 420), 'وَهُوَ الْعَزِيزُ الْحَكِيمُ﴾', 64, (255,215,90))

def b_asbab(d, u, D):
    land(d, u)
    q = ease(u/(D*.45))
    d.rectangle([250, 900-420*q, 710, 900], fill=(170,110,75), outline=(100,60,40), width=8)
    if q > .9:
        d.polygon([(210, 480), (480, 270), (750, 480)], fill=(140,60,50))
        d.rectangle([430, 710, 530, 900], fill=(90,55,35)); d.rectangle([300, 560, 390, 650], fill=(255,230,150)); d.rectangle([570, 560, 660, 650], fill=(255,230,150))
    man(d, 830, 1000, 1.15, (45,30,35))
    lab(d, 480, 110, 'خُذْ بِالْأَسْبَابِ', (170,240,170), 58)
    if u > D*.55: lab(d, 480, 1045, 'وَقَلْبُكَ مُعَلَّقٌ بِاللَّهِ', (255,215,90), 60)

def b_ask_(d, u, D):
    night(d, u)
    d.ellipse([360, 960, 600, 1060], fill=(20,30,30))
    man(d, 480, 1020, 1.5, (20,18,30))
    for i in range(18):
        p = (u*.28 + i/18) % 1
        sparkle(d, 480 + 110*math.sin(i*2.1 + u)*(1-p), 640 - 450*p, 14*(1-p)+4, (255,230,140))
    T(d, (480, 230), '«وَاعْلَمْ أَنَّ الْأُمَّةَ لَوِ اجْتَمَعَتْ', 52, (255,255,255))
    T(d, (480, 340), 'عَلَى أَنْ يَنْفَعُوكَ بِشَيْءٍ،', 52, (255,255,255))
    if u > D*.45: T(d, (480, 450), 'لَمْ يَنْفَعُوكَ إِلَّا بِشَيْءٍ', 52, (255,215,90)); T(d, (480, 560), 'قَدْ كَتَبَهُ اللَّهُ لَكَ»', 52, (255,215,90))

SC = dict(blank=b_blank, house=b_house, gale=b_gale, verse=b_verse, awliya=b_awliya, weak=b_weak, strong=b_strong, know=b_know, aziz=b_aziz, asbab=b_asbab, ask=b_ask_)
PTR = {}
