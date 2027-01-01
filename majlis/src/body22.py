def b_blank(d, u, D):
    vgrad(d, (2,3,8), (12,10,22)); stars(d, u, 30, 1150)

def hot(d, u):
    vgrad(d, (240,170,90), (255,225,160))
    glow(d, 760, 230, 190, (255,245,200), 32); d.ellipse([695,165,825,295], fill=(255,240,170))
    d.ellipse([-200,790,620,1180], fill=(200,140,80)); d.rectangle([0,920,960,1200], fill=(170,115,70))

def dog(d, x, y, u, run=False, s=1.0, col=(150,100,55)):
    dk = (100,65,38)
    pant = math.sin(u*13)
    bob = 9*math.sin(u*14) if run else 3*pant
    P = lambda a, b: (x+a*s, y+b*s)
    for i, lx in enumerate((-120,-70,60,110)):
        if run:
            sw = 55*math.sin(u*14 + (i%2)*math.pi)
            d.line([P(lx, 20+bob), P(lx+sw, 150)], fill=dk, width=int(30*s))
        else:
            d.line([P(lx, 20), P(lx+(30 if i>1 else -10), 150)], fill=dk, width=int(30*s))
    d.ellipse([*P(-165,-65+bob), *P(145,70+bob)], fill=col)
    d.line([P(-150,-20+bob), P(-230,-90+bob+12*math.sin(u*7))], fill=dk, width=int(22*s))
    d.line([P(100,-10+bob), P(160,-90+bob)], fill=col, width=int(80*s))
    d.ellipse([*P(105,-170+bob), *P(235,-55+bob)], fill=col)
    d.ellipse([*P(190,-125+bob), *P(290,-60+bob)], fill=(195,150,100))
    d.ellipse([*P(268,-118+bob), *P(296,-92+bob)], fill=(40,25,20))
    d.polygon([P(120,-150+bob), P(95,-60+bob), P(160,-125+bob)], fill=dk)
    d.ellipse([*P(175,-140+bob), *P(197,-118+bob)], fill=(30,20,15))
    L = 62 + 26*pant
    d.rounded_rectangle([*P(225,-68+bob), *P(262,-68+bob+L)], int(17*s), fill=(225,90,105))
    d.line([P(244,-55+bob), P(244,-75+bob+L)], fill=(180,60,75), width=int(4*s))
    for i in range(4):
        p = (u*1.3 + i/4) % 1
        xx, yy = P(244 + 14*math.sin(i*2), -40+bob+L + 100*p)
        d.ellipse([xx-6, yy-9, xx+6, yy+9], fill=(170,215,255, int(230*(1-p))))

def b_dog(d, u, D):
    hot(d, u)
    dog(d, 420, 800, u, run=u < D*.5 if D else False, s=1.25)
    lab(d, 480, 140, 'يَلْهَثُ.. وَيَلْهَثُ!', (255,230,150), 66)

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.85*i/len(L): T(d, (480, top + i*step), l, 54, c)

W_, G_, B_, R_ = (255,255,255), (255,215,90), (170,215,255), (255,170,140)
def b_v1(d, u, D):
    verse_(d, u, D, [('﴿وَاتْلُ عَلَيْهِمْ نَبَأَ الَّذِي', W_), ('آتَيْنَاهُ آيَاتِنَا', G_), ('فَانسَلَخَ مِنْهَا', R_), ('فَأَتْبَعَهُ الشَّيْطَانُ', B_), ('فَكَانَ مِنَ الْغَاوِينَ﴾', W_)], 260, 165)
def b_v2(d, u, D):
    verse_(d, u, D, [('﴿وَلَوْ شِئْنَا لَرَفَعْنَاهُ بِهَا', G_), ('وَلَٰكِنَّهُ أَخْلَدَ إِلَى الْأَرْضِ', R_), ('وَاتَّبَعَ هَوَاهُ﴾', R_)], 360, 190)
def b_v3(d, u, D):
    verse_(d, u, D, [('﴿فَمَثَلُهُ كَمَثَلِ الْكَلْبِ', G_), ('إِن تَحْمِلْ عَلَيْهِ يَلْهَثْ', W_), ('أَوْ تَتْرُكْهُ يَلْهَث﴾', B_)], 360, 190)

def b_salakh(d, u, D):
    vgrad(d, (14,12,32), (48,34,52))
    q = ease((u - D*.2)/(D*.55))
    glow(d, 480, 620, 330*(1-q)+20, (255,225,130), 28)
    man(d, 480, 930, 2.0, (int(235-140*q), int(190-110*q), int(60+20*q)))
    cx, cy = 480 - 300*q, 500 + 400*q
    d.polygon([(cx-60,cy), (cx+60,cy), (cx+130,cy+330-200*q), (cx-130,cy+330-200*q)], fill=(255,230,140, int(190*(1-.6*q))))
    lab(d, 480, 130, 'اِنْسَلَخَ مِنْهَا', G_, 66)
    if u > D*.6: lab(d, 480, 1040, 'خَرَجَ مِنَ الْعَمَلِ بِهَا', B_, 54)

def b_earth(d, u, D):
    vgrad(d, (60,120,200), (210,225,235))
    q = ease(u/(D*.8))
    for x in (640, 770): d.line([(x,200), (x,900)], fill=(230,190,90), width=14)
    for y in range(240, 900, 90): d.line([(640,y), (770,y)], fill=(230,190,90), width=12)
    glow(d, 705, 190, 120, (255,245,190), 34)
    d.rectangle([0,900,960,1200], fill=(110,80,55))
    man(d, 420 - 140*q, 900 + 45*q, 1.6, (120,90,60))
    for i in range(14):
        cx, cy = 120 + (i*97)%430, 940 + (i*41)%140
        d.ellipse([cx-26,cy-16,cx+26,cy+16], fill=(235,190,60) if i%2 else (190,190,200))
    lab(d, 480, 130, 'أَخْلَدَ إِلَى الْأَرْضِ', W_, 62)
    if u > D*.55: lab(d, 330, 420, 'آثَرَ الدُّنْيَا', (255,230,150), 56)

def b_both(d, u, D):
    hot(d, u)
    d.rectangle([0,590,960,615], fill=(90,60,45))
    dog(d, 380, 390, u, run=True, s=.85)
    dog(d, 420, 850, u + .5, run=False, s=.85)
    lab(d, 480, 130, 'إِنْ طَرَدْتَهُ: يَلْهَثُ', W_, 56)
    if u > D*.45: lab(d, 480, 1045, 'وَإِنْ تَرَكْتَهُ: يَلْهَثُ', (255,230,150), 56)

def b_thirst(d, u, D):
    vgrad(d, (30,16,30), (90,45,45))
    heart(d, 480, 640, 280, (150,55,70))
    d.ellipse([370,520,590,740], fill=(20,10,18))
    for i, t in enumerate(('الْمَالُ', 'الشُّهْرَةُ', 'الشَّهْوَةُ')):
        p = (u*.28 + i/3) % 1
        a = i*2.1 + u*.9
        r = 420*(1-p) + 20
        lab(d, 480 + r*math.cos(a)*.75, 630 + r*math.sin(a)*.6, t, (255,230,150), int(58 - 22*p))
    lab(d, 480, 130, 'هَوًى لَا يَشْبَعُ', R_, 66)

def b_guard(d, u, D):
    night(d, u)
    for i, (t, c) in enumerate((('اعْمَلْ بِمَا تَعْلَمُ', W_), ('اصْحَبِ الصَّالِحِينَ', G_), ('اسْأَلِ اللَّهَ الثَّبَاتَ', B_))):
        p = ease((u - D*.2*i)*2)
        if p <= 0: continue
        y = 300 + i*240
        d.rounded_rectangle([110 - (1-p)*900, y-80, 850 - (1-p)*900, y+80], 30, fill=(20,30,60,230), outline=(255,207,58), width=6)
        T(d, (480 - (1-p)*900, y), t, 58, c)

def b_dua(d, u, D):
    g = ease(u/(D*.7))
    mix = lambda a, b: tuple(int(p+(q-p)*g) for p, q in zip(a, b))
    vgrad(d, mix((8,10,26), (90,140,210)), mix((25,22,45), (255,220,165)))
    glow(d, 480, 900 - 200*g, 260, (255,240,180), 30); d.ellipse([350, 770 - 200*g, 610, 1030 - 200*g], fill=(255,230,130))
    d.rectangle([0, 960, 960, 1200], fill=(40,60,70))
    man(d, 480, 1030, 1.3, (25,20,30))
    T(d, (480, 180), '«يَا مُقَلِّبَ الْقُلُوبِ', 62, (255,255,255), stroke_width=3, stroke_fill=(20,20,40))
    T(d, (480, 310), 'ثَبِّتْ قَلْبِي عَلَى دِينِكَ»', 58, (255,230,150), stroke_width=3, stroke_fill=(20,20,40))

SC = dict(blank=b_blank, dog=b_dog, v1=b_v1, salakh=b_salakh, v2=b_v2, earth=b_earth, v3=b_v3, both=b_both, thirst=b_thirst, guard=b_guard, dua=b_dua)
PTR = {}
