def b_blank(d, u, D):
    vgrad(d, (2,3,8), (12,10,22)); stars(d, u, 30, 1150)

def land(d, u):
    vgrad(d, (130,185,230), (245,220,170))
    glow(d, 790, 200, 150, (255,230,140), 30); d.ellipse([735,145,845,255], fill=(255,220,90))
    d.ellipse([-200,760,560,1150], fill=(205,165,100)); d.ellipse([350,800,1200,1180], fill=(192,150,90))
    d.rectangle([0,900,960,1200], fill=(176,136,82))

def book(d, x, y, w, col, h=58):
    d.rounded_rectangle([x, y, x+w, y+h], 10, fill=col, outline=(70,40,25), width=4)
    d.rectangle([x+w-30, y+7, x+w-8, y+h-7], fill=(245,235,210))
    d.line([(x+26, y+4), (x+26, y+h-4)], fill=(255,215,90), width=6)

BC = ((140,60,50), (50,100,80), (60,75,125), (125,85,45), (100,55,100))

def donkey(d, x, y, u, walk=False, load=True, q=False):
    g, dk, lt = (135,128,122), (85,78,74), (205,198,188)
    bob = 7*math.sin(u*8) if walk else 0
    for i, lx in enumerate((-150, -95, 70, 125)):
        sw = 34*math.sin(u*8 + (i % 2)*math.pi) if walk else 0
        d.line([(x+lx, y+30+bob), (x+lx+sw, y+215)], fill=dk, width=34)
        d.ellipse([x+lx+sw-24, y+200, x+lx+sw+24, y+232], fill=(45,38,35))
    d.ellipse([x-200, y-75+bob, x+180, y+100+bob], fill=g)
    d.line([(x-190, y-20+bob), (x-245, y+90+bob)], fill=dk, width=14); d.ellipse([x-268, y+70+bob, x-228, y+125+bob], fill=(50,42,40))
    d.line([(x+115, y+bob), (x+180, y-85+bob)], fill=g, width=105)
    hx, hy = x+200, y-105+bob
    for ex, ang in ((-30, -.35), (20, .2)):
        d.polygon([(hx+ex-22, hy-40), (hx+ex+ang*120, hy-175), (hx+ex+24, hy-45)], fill=dk)
    d.ellipse([hx-70, hy-60, hx+80, hy+55], fill=g)
    d.ellipse([hx+30, hy-15, hx+120, hy+70], fill=lt)
    d.ellipse([hx+82, hy+18, hx+96, hy+32], fill=dk)
    d.ellipse([hx+5, hy-28, hx+33, hy], fill=(255,255,255)); d.ellipse([hx+17, hy-18, hx+31, hy-4], fill=(20,15,15))
    if load:
        d.rounded_rectangle([x-150, y-90+bob, x+100, y-60+bob], 12, fill=(150,60,45))
        for k in range(5):
            book(d, x-145 + (k % 2)*18, y-150 - k*60 + bob + (4*math.sin(u*8+k) if walk else 0), 220, BC[k])
    if q: T(d, (hx+80, hy-190), '؟', 120, (255,255,255), stroke_width=5, stroke_fill=(30,30,50))

def b_donkey(d, u, D):
    land(d, u)
    q = ease(u/D) if D else 0
    donkey(d, 270 + 220*q, 760, u, walk=0 < u < D)
    if u > D*.6: lab(d, 480, 130, 'حِمْلٌ ثَقِيلٌ!', (255,230,150), 62)

def b_books(d, u, D):
    land(d, u)
    donkey(d, 440, 760, u, q=u > D*.45)
    lab(d, 480, 130, 'كُتُبٌ!', (255,230,150), 72)
    if u > D*.6: lab(d, 480, 1045, 'وَلَا يَدْرِي مَا فِيهَا', (170,215,255), 54)

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.88*i/len(L): T(d, (480, top + i*step), l, 54, c)

def b_verse(d, u, D):
    w, g, b = (255,255,255), (255,215,90), (170,215,255)
    verse_(d, u, D, [('﴿مَثَلُ الَّذِينَ حُمِّلُوا التَّوْرَاةَ', w), ('ثُمَّ لَمْ يَحْمِلُوهَا', (255,170,140)), ('كَمَثَلِ الْحِمَارِ يَحْمِلُ أَسْفَارًا', g),
        ('بِئْسَ مَثَلُ الْقَوْمِ', b), ('الَّذِينَ كَذَّبُوا بِآيَاتِ اللَّهِ', b), ('وَاللَّهُ لَا يَهْدِي الْقَوْمَ الظَّالِمِينَ﴾', w)], 220, 150)

def b_sifr(d, u, D):
    vgrad(d, (30,22,40), (85,58,40))
    glow(d, 480, 620, 380, (255,215,120), 22)
    for k in range(3): book(d, 230 + 25*(k % 2), 760 - k*120, 500, BC[k], 112)
    lab(d, 480, 160, 'أَسْفَارٌ: جَمْعُ سِفْرٍ', (255,230,150), 62)
    if u > D*.5: lab(d, 480, 960, 'وَهُوَ الْكِتَابُ الْكَبِيرُ', (170,215,255), 58)

def b_scale(d, u, D):
    vgrad(d, (10,18,35), (35,45,75))
    q = ease(u/(D*.7))
    tl = 120*q
    d.polygon([(480,480), (420,900), (540,900)], fill=(190,150,80)); d.rectangle([340,900,620,940], fill=(150,115,60))
    for sgn, name in ((-1, 'حِفْظٌ'), (1, 'عَمَلٌ')):
        x, y = 480 + sgn*300, 480 - sgn*tl
        d.line([(480,480), (x, y)], fill=(215,175,95), width=20)
        d.line([(x, y), (x-105, y+190)], fill=(215,175,95), width=6); d.line([(x, y), (x+105, y+190)], fill=(215,175,95), width=6)
        d.pieslice([x-130, y+120, x+130, y+260], 0, 180, fill=(215,175,95))
        lab(d, x, y+310, name, (170,215,255) if sgn < 0 else (255,215,90), 56)
    d.ellipse([455,455,505,505], fill=(255,230,150))
    if u > D*.55: lab(d, 480, 170, 'الْعِلْمُ بِلَا عَمَلٍ لَا يَنْفَعُ صَاحِبَهُ', (255,255,255), 50)

def b_warn(d, u, D):
    night(d, u)
    glow(d, 480, 640, 360, (255,215,110), 26)
    d.polygon([(480,570), (180,520), (180,780), (480,840)], fill=(245,235,210)); d.polygon([(480,570), (780,520), (780,780), (480,840)], fill=(235,222,195))
    for k in range(5):
        d.line([(225, 580+k*45), (440, 615+k*45)], fill=(90,70,50), width=6); d.line([(520, 615+k*45), (735, 580+k*45)], fill=(90,70,50), width=6)
    d.line([(480,570), (480,840)], fill=(120,85,50), width=8)
    lab(d, 480, 160, 'وَالْقُرْآنُ؟', (255,230,150), 70)
    if u > D*.45: lab(d, 480, 990, 'حُجَّةٌ لَكَ أَوْ عَلَيْكَ', (170,240,170), 58)

def b_saff(d, u, D):
    vgrad(d, (25,12,30), (60,30,40))
    T(d, (480, 260), '﴿لِمَ تَقُولُونَ مَا لَا تَفْعَلُونَ', 58, (255,255,255))
    if u > D*.4: T(d, (480, 470), 'كَبُرَ مَقْتًا عِندَ اللَّهِ', 60, (255,170,140))
    if u > D*.65: T(d, (480, 650), 'أَن تَقُولُوا مَا لَا تَفْعَلُونَ﴾', 58, (255,215,90))

def b_steps(d, u, D):
    vgrad(d, (90,140,200), (240,220,180))
    d.rectangle([0,1000,960,1200], fill=(90,125,70))
    for i, t in enumerate(('تَعَلَّمْ', 'اِفْهَمْ', 'اِعْمَلْ')):
        p = ease((u - D*.2*i)*2)
        if p <= 0: continue
        x = 640 - i*250; y = 820 - i*200
        d.rounded_rectangle([x, y + (1-p)*500, x+260, 1010 + (1-p)*500], 18, fill=(215,190,150), outline=(140,110,75), width=6)
        lab(d, x+130, y - 55 + (1-p)*500, t, (255,230,150), 56)
    if u > D*.7:
        man(d, 270, 420, 1.0, (235,190,60))
        for i in range(8): sparkle(d, 150 + (i*53) % 260, 190 + (i*71) % 180, 10 + 5*math.sin(u*5+i), (255,250,200))

def b_dua(d, u, D):
    g = ease(u/(D*.7))
    mix = lambda a, b: tuple(int(p+(q-p)*g) for p, q in zip(a, b))
    vgrad(d, mix((8,10,26), (90,140,210)), mix((25,22,45), (255,220,165)))
    glow(d, 480, 900 - 200*g, 260, (255,240,180), 30); d.ellipse([350, 770 - 200*g, 610, 1030 - 200*g], fill=(255,230,130))
    d.rectangle([0, 960, 960, 1200], fill=(40,60,70))
    man(d, 480, 1030, 1.3, (25,20,30))
    T(d, (480, 180), '«اللَّهُمَّ إِنِّي أَعُوذُ بِكَ', 56, (255,255,255), stroke_width=3, stroke_fill=(20,20,40))
    T(d, (480, 300), 'مِنْ عِلْمٍ لَا يَنْفَعُ»', 60, (255,230,150), stroke_width=3, stroke_fill=(20,20,40))

SC = dict(blank=b_blank, donkey=b_donkey, books=b_books, verse=b_verse, sifr=b_sifr, scale=b_scale, warn=b_warn, saff=b_saff, steps=b_steps, dua=b_dua)
PTR = {}
