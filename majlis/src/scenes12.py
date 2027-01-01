from PIL import ImageFilter
def vgrad(d, c1, c2, y0=0, y1=1200):
    for y in range(y0, y1, 6):
        k = (y-y0)/(y1-y0)
        d.rectangle([0, y, 960, y+6], fill=tuple(int(a+(b-a)*k) for a, b in zip(c1, c2)))

def glow(d, x, y, r, col, a=26):
    for i in range(7, 0, -1):
        rr = r*i/4
        d.ellipse([x-rr, y-rr, x+rr, y+rr], fill=col+(a,))

def lab(d, x, y, t, col=(255,255,255), size=60):
    w = d.textlength(t, font=FB(size), direction='rtl', language='ar')
    d.rounded_rectangle([x-w/2-34, y-size*.95, x+w/2+34, y+size*.95], 46, fill=(10,12,24,190), outline=(255,207,58), width=4)
    d.text((x, y), t, font=FB(size), fill=col, anchor='mm', direction='rtl', language='ar')

def stars(d, u, n=40, h=700):
    for i in range(n):
        x = (i*211+37) % 960; y = (i*97+19) % h
        r = 2.5 + 2*math.sin(u*3+i)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255,245,200,220))

def mosq(d, x, y, s, u, flip=1, body=(45,38,42)):
    P = lambda dx, dy: (x+dx*s*flip, y+dy*s)
    def ell(cx, cy, rx, ry, **k):
        px, py = P(cx, cy); d.ellipse([px-rx*s, py-ry*s, px+rx*s, py+ry*s], **k)
    f = math.sin(u*55)
    for k, a in ((0, 0), (1, 30)):
        d.polygon([P(0,-18), P(-60-a, -140-45*f+a*.3), P(-135-a, -150-50*f), P(-150-a, -112-40*f), P(-55, -20)], fill=(190,215,245,150-60*k), outline=(120,140,180,220))
    for i, (kx, ky, fx, fy) in enumerate(((40,40,85,125), (0,55,-5,150), (-35,45,-110,120))):
        d.line([P(15-i*20, 10), P(kx, ky), P(fx, fy+5*math.sin(u*6+i))], fill=body, width=max(2, int(6*s)), joint='curve')
    for i in range(6):
        cx = -38 - i*26; cy = 8 + i*i*1.6
        ell(cx, cy, 24-i*2, 22-i*2.4, fill=body)
        ell(cx, cy, 6, 20-i*2.4, fill=(220,190,150,170))
    ell(5, 0, 40, 32, fill=body)
    ell(52, -10, 26, 24, fill=body)
    ell(62, -16, 13, 13, fill=(200,60,45)); ell(66, -20, 4, 4, fill=(255,255,255))
    d.line([P(70, 2), P(112, 45), P(132, 92)], fill=body, width=max(2, int(7*s)), joint='curve')
    for dy in (-26, -6):
        d.line([P(68, -30), P(108, -62+dy), P(140, -60+dy)], fill=body, width=max(1, int(3*s)))

def leaf(d, x, y, rx, ry, col=(55,130,60)):
    pts = [(x+rx*math.cos(a), y+ry*math.sin(a)*(abs(math.sin(a))**.3)) for a in [i*math.pi/20 for i in range(40)]]
    d.polygon(pts, fill=col); d.line([(x-rx, y), (x+rx, y)], fill=(150,200,120), width=7)
    for i in range(-3, 4):
        d.line([(x+i*rx/5, y), (x+i*rx/5+rx/6, y-ry*.6)], fill=(150,200,120,160), width=4)
        d.line([(x+i*rx/5, y), (x+i*rx/5+rx/6, y+ry*.6)], fill=(150,200,120,160), width=4)

def night(d, u):
    vgrad(d, (8,14,45), (40,60,105))
    stars(d, u)
    glow(d, 780, 170, 130, (255,250,210), 14); d.ellipse([705, 95, 855, 245], fill=(250,245,215))
    d.ellipse([-300, 960, 620, 1500], fill=(18,60,45)); d.ellipse([350, 1000, 1300, 1500], fill=(12,45,35))

def b_verse12(d, u, D):
    night(d, u)
    L = [('﴿إِنَّ اللَّهَ لَا يَسْتَحْيِي', (255,255,255)), ('أَن يَضْرِبَ مَثَلًا مَّا', (255,255,255)), ('بَعُوضَةً فَمَا فَوْقَهَا﴾', (255,215,90))]
    for i, (l, c) in enumerate(L):
        if u > .2 + i*D*.2: T(d, (480, 340 + i*170), l, 76, c)
    mosq(d, 480 + 260*math.sin(u*1.1), 960 + 70*math.sin(u*2.3), 1.15, u, 1 if math.cos(u*1.1) > 0 else -1, (210,190,170))

def b_sabab(d, u, D):
    vgrad(d, (255,150,80), (250,215,150))
    glow(d, 480, 700, 200, (255,240,180), 22); d.ellipse([360, 620, 600, 860], fill=(255,225,120))
    d.ellipse([-200, 800, 700, 1500], fill=(190,125,70)); d.ellipse([300, 860, 1200, 1500], fill=(165,105,60))
    cx, cy = 190, 230
    for i in range(10):
        a = i*math.pi/5
        d.line([(cx, cy), (cx+180*math.cos(a), cy+180*math.sin(a))], fill=(255,255,255,210), width=3)
    for r in (45, 85, 125, 170):
        d.line([(cx+r*math.cos(i*math.pi/5), cy+r*math.sin(i*math.pi/5)) for i in range(11)], fill=(255,255,255,210), width=3)
    sy = cy + 40 + 90*abs(math.sin(u*.9))
    d.line([(cx, cy), (cx, sy)], fill=(70,50,40), width=3)
    d.ellipse([cx-22, sy-18, cx+22, sy+24], fill=(40,28,30))
    for i in range(4):
        for sd in (-1, 1): d.line([(cx+sd*12, sy), (cx+sd*42, sy-18+i*13), (cx+sd*55, sy+i*15)], fill=(40,28,30), width=5)
    fx, fy = 720+90*math.sin(u*3), 250+60*math.sin(u*4.3)
    for sd in (-1, 1): d.ellipse([fx+sd*8-25, fy-45-10*math.sin(u*40), fx+sd*30+25, fy-5], fill=(220,235,255,170))
    d.ellipse([fx-30, fy-20, fx+30, fy+24], fill=(50,45,50))
    for i, x in enumerate((210, 740)):
        d.ellipse([x-75, 900, x+75, 1050], fill=(60,35,45)); d.pieslice([x-130, 1020, x+130, 1300], 180, 360, fill=(60,35,45))
        if u > D*(.25 + .2*i): lab(d, x + (60 if i == 0 else -50), 800 - i*190, 'مَاذَا أَرَادَ اللَّهُ؟', (255,230,200), 48)

def b_haya(d, u, D):
    vgrad(d, (90,110,150), (210,225,240))
    r = ease(u/(D*.7))
    y = 900 - 480*r
    for i in range(16):
        a = i*math.pi/8 + u*.2
        d.line([(480+160*math.cos(a), y+160*math.sin(a)), (480+(230+250*r)*math.cos(a), y+(230+250*r)*math.sin(a))], fill=(255,220,110,150), width=14)
    glow(d, 480, y, 220, (255,230,140), 24); d.ellipse([350, y-130, 610, y+130], fill=(255,205,60))
    for i, (cx, cy) in enumerate(((330, 420), (640, 520), (470, 640))):
        x = cx + (1 if i % 2 else -1)*560*r
        for dx, dy, rr in ((-80,10,75), (0,-30,100), (90,10,70)):
            d.ellipse([x+dx-rr, cy+dy-rr, x+dx+rr, cy+dy+rr], fill=(245,246,250,235))
    d.polygon([(0, 1200), (0, 900), (250, 760), (470, 960), (720, 780), (960, 940), (960, 1200)], fill=(60,90,70))
    if u > D*.45: lab(d, 480, 1100, 'الْحَقُّ لَا يُسْتَحْيَا مِنْ بَيَانِهِ', (255,240,200), 54)

def b_macro(d, u, D):
    vgrad(d, (30,80,55), (130,180,100))
    for i in range(14):
        glow(d, (i*173) % 960, (i*241) % 1200, 40+i*3, (210,255,180), 9)
    leaf(d, 480, 880, 520, 200)
    k = 1.9 + .35*ease(u/D)
    mosq(d, 540, 640 + 10*math.sin(u*2), k, u*.45)
    for i, (t, x, y, px, py, f) in enumerate((('جَنَاحَانِ', 220, 190, 330, 400, .12), ('خُرْطُومٌ دَقِيقٌ', 670, 1090, 790, 800, .4), ('سِتُّ أَرْجُلٍ', 240, 1090, 380, 850, .65))):
        if u > D*f:
            d.line([(x, y), (px, py)], fill=(255,255,255,230), width=5); d.ellipse([px-10, py-10, px+10, py+10], fill=(255,207,58))
            lab(d, x, y, t)

def b_sense(d, u, D):
    vgrad(d, (5,5,20), (25,15,45))
    stars(d, u, 16, 300)
    for i, (x, y, r) in enumerate(((300, 880, 150), (460, 910, 120), (600, 940, 100), (190, 820, 110))):
        glow(d, x, y, r, (255,70,40), 20)
        d.ellipse([x-r*.75, y-r*.55, x+r*.75, y+r*.55], fill=(235,110,50,190))
    for i in range(9):
        p = (u*.35 + i/9) % 1
        x = 190 + 520*p; y = 720 - 420*p + 40*math.sin(p*9+i)
        d.ellipse([x-20-40*p, y-20-40*p, x+20+40*p, y+20+40*p], outline=(150,220,255,int(200*(1-p))), width=6)
    q = ease(u/(D*.85))
    mosq(d, 830 - 420*q, 300 + 380*q + 25*math.sin(u*5), 1.0, u, -1, (215,200,190))
    lab(d, 480, 110, 'تَلْتَقِطُ نَفَسَكَ وَحَرَارَتَكَ', (170,225,255), 58)

def fly_(d, x, y, s, u):
    for sd in (-1, 1): d.ellipse([x+sd*5*s-35*s, y-70*s-12*s*math.sin(u*40), x+sd*45*s+35*s, y-8*s], fill=(215,230,250,180))
    d.ellipse([x-45*s, y-30*s, x+45*s, y+36*s], fill=(45,45,55)); d.ellipse([x+25*s, y-22*s, x+75*s, y+22*s], fill=(150,45,45))
    for i in range(-1, 2): d.line([(x+i*24*s, y+25*s), (x+i*38*s, y+70*s)], fill=(30,30,35), width=int(7*s)+1)

def eagle(d, x, y, s, u):
    f = 60*math.sin(u*5)
    d.polygon([(x-30*s, y), (x-290*s, y-(70+f)*s), (x-230*s, y+25*s), (x-40*s, y+40*s)], fill=(110,70,40))
    d.polygon([(x+30*s, y), (x+290*s, y-(70+f)*s), (x+230*s, y+25*s), (x+40*s, y+40*s)], fill=(110,70,40))
    d.ellipse([x-55*s, y-30*s, x+55*s, y+90*s], fill=(95,58,35)); d.ellipse([x-30*s, y-75*s, x+30*s, y-15*s], fill=(245,240,230))
    d.polygon([(x-10*s, y-38*s), (x+10*s, y-38*s), (x, y-10*s)], fill=(240,180,40))

def b_bigger(d, u, D):
    vgrad(d, (90,170,235), (200,230,250))
    d.ellipse([-300, 960, 700, 1600], fill=(100,165,80)); d.ellipse([300, 1010, 1300, 1600], fill=(80,145,65))
    lab(d, 480, 100, 'أَكْبَرُ مِنْهَا', (255,215,90), 64)
    mosq(d, 800, 930, .55, u)
    if u > D*.2: fly_(d, 580, 790, 1.0, u)
    if u > D*.4:
        d.line([(300, 200), (300, 560+20*math.sin(u*2))], fill=(240,240,240), width=4)
        y = 560+20*math.sin(u*2); d.ellipse([255, y-35, 345, y+60], fill=(40,30,35))
        for i in range(4):
            for sd in (-1, 1): d.line([(300+sd*20, y), (300+sd*90, y-45+i*30), (300+sd*125, y+i*40)], fill=(40,30,35), width=9)
    if u > D*.6: eagle(d, 640 - 60*math.sin(u), 360, 1.15, u)
    arrow(d, (880, 1100), (130, 300), ease((u - D*.3)/(D*.5)), (255,207,58), 12)

def wing(d, x, y, s, u):
    pts = [(x-380*s, y+90*s), (x-200*s, y-140*s), (x+180*s, y-200*s), (x+390*s, y-110*s), (x+330*s, y+30*s), (x+40*s, y+120*s)]
    d.polygon(pts, fill=(185,215,250,130), outline=(235,245,255,255))
    for px, py in ((390,-110), (300,-170), (330,30), (180,-80), (40,120)):
        d.line([(x-380*s, y+90*s), (x-80*s, y+(py*.35)*s), (x+px*s, y+py*s)], fill=(240,248,255,230), width=max(2, int(5*s)), joint='curve')
    for i in range(30):
        d.ellipse([x+(-200+(i*61)%520)*s, y+(-120+(i*47)%190)*s, x+(-200+(i*61)%520)*s+6, y+(-120+(i*47)%190)*s+6], fill=(255,255,255,210))

def b_smaller(d, u, D):
    vgrad(d, (10,30,60), (25,80,100))
    z = ease((u - D*.15)/(D*.55))
    lab(d, 480, 100, 'أَوْ: مَا فَاقَهَا فِي الصِّغَرِ', (255,215,90), 58)
    mosq(d, 480, 620 - 200*z, 1.9*(1-z) + .5, u*.5, 1, (220,200,180))
    if z > .05: wing(d, 480, 820, z*1.05, u)
    cx, cy = 300 + 260*z, 800
    d.ellipse([cx-190, cy-190, cx+190, cy+190], outline=(255,207,58), width=18)
    d.line([(cx+135, cy+135), (cx+300, cy+300)], fill=(160,110,50), width=40)
    if u > D*.6: lab(d, 480, 1110, 'حَتَّى جَنَاحُهَا!', size=60)

def b_dunya(d, u, D):
    vgrad(d, (20,8,45), (70,35,90)); stars(d, u, 60, 1200)
    tilt = 110*ease((u - D*.35)/(D*.4))
    d.polygon([(440, 1120), (520, 1120), (492, 470), (468, 470)], fill=(200,160,60)); d.ellipse([350, 1090, 610, 1160], fill=(170,130,45))
    ly = (480 - tilt, 480 + tilt)
    d.line([(190, ly[0]), (770, ly[1])], fill=(235,195,80), width=22); d.ellipse([455, 455, 505, 505], fill=(255,225,130))
    for i, x in enumerate((190, 770)):
        py = ly[i] + 290
        for dx in (-120, 120): d.line([(x, ly[i]), (x+dx, py)], fill=(235,195,80), width=6)
        d.pieslice([x-135, py-60, x+135, py+60], 0, 180, fill=(235,195,80))
    y = ly[1] + 190
    glow(d, 770, y, 100, (90,180,255), 18); d.ellipse([665, y-105, 875, y+105], fill=(50,130,215))
    off = (u*40) % 90
    for dx, dy, r in ((-45,-30,38), (30,10,48), (-20,55,26), (55,-55,22)):
        d.ellipse([770+dx-r, y+dy-r*.7, 770+dx+r, y+dy+r*.7], fill=(80,170,90))
    wing(d, 190, ly[0]+240, .32, u)
    lab(d, 190, ly[0]-70, 'جَنَاحُ بَعُوضَةٍ', size=44); lab(d, 770, ly[1]-70, 'الدُّنْيَا', size=48)
    if u > D*.7: lab(d, 480, 150, 'لَا تَعْدِلُهُ عِنْدَ اللَّهِ!', (255,215,90), 62)

def flower(d, x, y, g, col):
    if g <= 0: return
    h = 190*g
    d.line([(x, y), (x, y-h)], fill=(45,130,55), width=12)
    d.ellipse([x-55*g, y-h*.55, x, y-h*.3], fill=(70,160,70))
    for i in range(6):
        a = i*math.pi/3
        px, py = x+38*g*math.cos(a), y-h+38*g*math.sin(a)
        d.ellipse([px-30*g, py-30*g, px+30*g, py+30*g], fill=col)
    d.ellipse([x-22*g, y-h-22*g, x+22*g, y-h+22*g], fill=(255,210,60))

def b_two12(d, u, D):
    vgrad(d, (110,135,170), (200,215,235))
    d.rectangle([480, 820, 960, 1200], fill=(120,80,50))
    d.polygon([(0, 1200), (0, 880), (130, 800), (300, 860), (480, 810), (480, 1200)], fill=(120,118,120))
    for x0 in (240, 720):
        for dx, dy, r in ((-90,10,70), (0,-30,95), (95,10,65)):
            d.ellipse([x0+dx-r, 220+dy-r, x0+dx+r, 220+dy+r], fill=(235,238,245))
        for i in range(26):
            x = x0-150+(i*53) % 300; y = 310+(u*520+i*97) % 500
            d.line([(x, y), (x-6, y+34)], fill=(70,140,230), width=7)
    for i, x in enumerate((560, 680, 800, 900)):
        flower(d, x, 1000+(i % 2)*90, ease((u - D*(.15+.1*i))/(D*.3)), [(230,80,110), (150,90,210), (255,140,40), (230,80,110)][i])
    for i in range(5):
        x = 60+i*95; d.line([(x, 930+i*30 % 70), (x+40, 990), (x+20, 1080)], fill=(70,68,72), width=7)
    lab(d, 720, 90, '﴿وَيَهْدِي بِهِ كَثِيرًا﴾', (160,240,160), 46)
    lab(d, 240, 90, '﴿يُضِلُّ بِهِ كَثِيرًا﴾', (255,170,150), 46)
    lab(d, 480, 1140, 'مَطَرٌ وَاحِدٌ .. وَأَرْضَانِ', size=54)

def link_(d, x, y, col):
    d.rounded_rectangle([x-85, y-48, x+85, y+48], 48, outline=col, width=28)

def b_fasiq(d, u, D):
    vgrad(d, (25,20,30), (70,45,45))
    b = ease((u - D*.3)/(D*.2))
    for i in range(3):
        link_(d, 110+i*125 - 40*b, 560, (200,200,210)); link_(d, 850-i*125 + 40*b, 560, (200,200,210))
    if b < .5: link_(d, 480, 560, (255,207,58))
    else:
        for i in range(10):
            a = i*math.pi/5
            d.line([(480+50*math.cos(a), 560+50*math.sin(a)), (480+(90+90*b)*math.cos(a), 560+(90+90*b)*math.sin(a))], fill=(255,120,70), width=12)
        d.arc([380, 490, 500, 640], 90, 270, fill=(255,207,58), width=28)
        d.arc([480, 520, 600, 670], 270, 90, fill=(255,207,58), width=28)
    lab(d, 480, 230, '﴿الَّذِينَ يَنقُضُونَ عَهْدَ اللَّهِ﴾', (255,190,160), 56)
    lab(d, 480, 920, 'الْفَاسِقُ: الْخَارِجُ عَنِ الطَّاعَةِ', size=52)

def b_ulama(d, u, D):
    vgrad(d, (10,22,50), (45,60,95))
    glow(d, 480, 760, 260, (255,225,130), 22)
    for i in range(30):
        p = (u*.3 + i/30) % 1
        x = 480 + (((i*137) % 600) - 300)*(.3+p); y = 800 - 640*p
        sparkle(d, x, y, 16*(1-p)+4, (255,230,140))
    d.polygon([(110, 760), (480, 850), (850, 760), (850, 1000), (480, 1100), (110, 1000)], fill=(250,238,210), outline=(150,100,40), width=8)
    d.line([(480, 850), (480, 1100)], fill=(150,100,40), width=8)
    for i in range(4):
        d.line([(170, 820+i*45), (430, 882+i*45)], fill=(150,120,90), width=7)
        d.line([(790, 820+i*45), (530, 882+i*45)], fill=(150,120,90), width=7)
    T(d, (480, 200), '﴿وَتِلْكَ الْأَمْثَالُ نَضْرِبُهَا لِلنَّاسِ', 52, (255,255,255))
    T(d, (480, 310), 'وَمَا يَعْقِلُهَا إِلَّا الْعَالِمُونَ﴾', 58, (255,215,90))

def b_sum12(d, u, D):
    night(d, u)
    for i, (l, c) in enumerate((('الْحَقُّ لَا يُسْتَحْيَا مِنْهُ', (255,230,150)), ('فِي الصَّغِيرِ آيَةٌ عَظِيمَةٌ', (170,240,170)), ('الدُّنْيَا لَا تَسْتَحِقُّ الْغُرُورَ', (170,220,255)), ('تَأَمَّلِ الْمَثَلَ لِتَهْتَدِيَ', (255,180,160)))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        y = 320 + i*200 + 8*math.sin(u*2+i)
        glow(d, 480, y, 130, c, 8); lab(d, 480 - (1-p)*900, y, l, c, 56)
    mosq(d, 480+300*math.sin(u), 1110+20*math.sin(u*3), .7, u, 1 if math.cos(u) > 0 else -1, (210,190,170))

SC = dict(blank=b_blank, verse=b_verse12, sabab=b_sabab, haya=b_haya, macro=b_macro, sense=b_sense, bigger=b_bigger, smaller=b_smaller, dunya=b_dunya, two=b_two12, fasiq=b_fasiq, ulama=b_ulama, sum=b_sum12)
PTR = {}

def board(key, t):
    im = Image.new('RGB', (960, 1200), (250, 249, 245))
    d = ImageDraw.Draw(im, 'RGBA')
    a, b = spans.get(key, (0, 1))
    u = max(0, t - a)
    SC[key](d, u, b - a)
    if key == 'blank':
        d.rectangle([14, 14, 945, 1185], outline=(214, 205, 186), width=4); return im
    z = 1 + .07*ease(u/max(1, b - a))
    nw, nh = int(960*z), int(1200*z)
    im = im.resize((nw, nh), Image.BILINEAR).crop(((nw-960)//2, (nh-1200)//2, (nw-960)//2+960, (nh-1200)//2+1200))
    ImageDraw.Draw(im).rectangle([0, 0, 959, 1199], outline=(255, 207, 58), width=14)
    return im

def popout(fr, key, u, t):
    d = ImageDraw.Draw(fr, 'RGBA')
    if key in ('verse', 'macro', 'bigger') and u > 1.2:
        p = ease((u-1.2)/1.2)
        x = 540 + p*470*math.sin(t*1.3); y = 900 - p*(560 - 190*math.sin(t*2.1))
        mosq(d, x, y, .35 + .5*p, t, 1 if math.cos(t*1.3) > 0 else -1)
    if key == 'two':
        for i in range(34):
            x = (i*149) % 1080; y = (t*900 + i*211) % 1620
            d.line([(x, y), (x-9, y+46)], fill=(130,190,255,170), width=5)
    if key in ('ulama', 'haya'):
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
