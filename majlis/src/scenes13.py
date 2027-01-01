def man(d, x, y, s, col=(25,18,22), ears=False, walk=0.0):
    ph = math.sin(walk*7) if walk else 0
    for sd in (-1, 1):
        d.line([(x, y-70*s), (x+sd*22*s+sd*ph*24*s, y)], fill=col, width=int(20*s))
    d.rounded_rectangle([x-36*s, y-175*s, x+36*s, y-60*s], int(30*s), fill=col)
    d.ellipse([x-38*s, y-255*s, x+38*s, y-179*s], fill=col)
    for sd in (-1, 1):
        if ears: d.line([(x+sd*30*s, y-150*s), (x+sd*78*s, y-170*s), (x+sd*38*s, y-217*s)], fill=col, width=int(17*s), joint='curve')
        else: d.line([(x+sd*30*s, y-150*s), (x+sd*58*s, y-85*s)], fill=col, width=int(17*s))

def flames(d, x, y, s, u):
    for k, (col, h, w) in enumerate((((235,80,30,235), 260, 120), ((255,150,30,245), 190, 85), ((255,230,110,255), 115, 48))):
        pts = [(x-w*s, y)]
        for i in range(1, 8):
            f = i/8
            pts.append((x-w*s+2*w*s*f, y - h*s*math.sin(math.pi*f)*(.75+.25*math.sin(u*9+i*2.3+k)) - (30*s if i % 2 else 0)))
        pts.append((x+w*s, y))
        d.polygon(pts, fill=col)
        d.ellipse([x-w*s, y-w*s*.45, x+w*s, y+w*s*.45], fill=col)

def logs(d, x, y):
    d.line([(x-150, y+55), (x+140, y)], fill=(90,55,30), width=34)
    d.line([(x+150, y+55), (x-140, y)], fill=(70,42,24), width=34)

def campsite(d, u, lit):
    mix = lambda a, b: tuple(int(p+(q-p)*lit) for p, q in zip(a, b))
    vgrad(d, mix((2,3,8), (25,20,55)), mix((6,6,12), (110,60,45)))
    stars(d, u, 22, 450)
    d.ellipse([-300, 780, 1260, 1600], fill=mix((10,10,14), (130,85,50)))
    for x, h in ((110, 260), (860, 310)):
        d.line([(x, 870), (x, 870-h)], fill=mix((12,12,16), (60,40,30)), width=26)
        for dx, dy, r in ((-50,0,70), (0,-50,85), (55,5,65)):
            d.ellipse([x+dx-r, 870-h+dy-r, x+dx+r, 870-h+dy+r], fill=mix((12,14,18), (50,85,45)))

def b_blank(d, u, D):
    vgrad(d, (2,3,8), (8,8,18)); stars(d, u, 30, 1150)

def b_fire(d, u, D):
    lit = ease((u - D*.25)/(D*.2))
    campsite(d, u, lit)
    if lit > 0:
        glow(d, 520, 880, 250 + 140*lit, (255,160,50), 22)
        flames(d, 520, 920, 1.25*lit, u)
    logs(d, 520, 920)
    man(d, 260 + 40*ease(u/(D*.25)), 1060, 1.3, (40,28,30))
    if u > D*.6: lab(d, 480, 130, 'فَلَمَّا أَضَاءَتْ مَا حَوْلَهُ', (255,230,150), 58)

def b_dark(d, u, D):
    lit = 1 - ease((u - .35)/.25)
    campsite(d, u, lit)
    if lit > 0:
        glow(d, 520, 880, 390*lit, (255,160,50), 22); flames(d, 520, 920, 1.25*lit, u)
    logs(d, 520, 920)
    for i in range(16):
        x = 520 - 110 + (i*47) % 220; y = 905 + (i*31) % 55
        r = 9 + 5*math.sin(u*6+i)
        glow(d, x, y, r*2.4, (255,60,20), 26); d.ellipse([x-r, y-r*.6, x+r, y+r*.6], fill=(255,100,40))
    for i in range(12):
        p = (u*.22 + i/12) % 1
        x = 520 + 110*math.sin(p*5+i) * p; y = 860 - 640*p; r = 25 + 80*p
        d.ellipse([x-r, y-r, x+r, y+r], fill=(120,120,130, int(75*(1-p)*(1-lit))))
    man(d, 300, 1060, 1.3, (30,30,40))
    if u > 1.0:
        for x, y in ((230, 700), (300, 660), (370, 705)):
            T(d, (x, y + 10*math.sin(u*5+x)), '؟', 80, (255,215,90))

def b_verse13(d, u, D):
    campsite(d, u, .18)
    L = [('﴿مَثَلُهُمْ كَمَثَلِ الَّذِي اسْتَوْقَدَ نَارًا', (255,255,255)), ('فَلَمَّا أَضَاءَتْ مَا حَوْلَهُ', (255,230,150)),
         ('ذَهَبَ اللَّهُ بِنُورِهِمْ', (255,160,130)), ('وَتَرَكَهُمْ فِي ظُلُمَاتٍ', (255,255,255)), ('لَّا يُبْصِرُونَ﴾', (255,255,255))]
    for i, (l, c) in enumerate(L):
        if u > i*D*.17: T(d, (480, 200 + i*130), l, 62, c)
    flames(d, 480, 1060, .6, u); logs(d, 480, 1060)

def mask_(d, x, y, s, col, smile):
    d.ellipse([x-130*s, y-165*s, x+130*s, y+165*s], fill=col, outline=(40,30,30), width=7)
    for sd in (-1, 1): d.ellipse([x+sd*55*s-30*s, y-55*s, x+sd*55*s+30*s, y-20*s], fill=(30,20,25))
    if smile: d.arc([x-70*s, y-10*s, x+70*s, y+90*s], 20, 160, fill=(30,20,25), width=14)
    else: d.arc([x-60*s, y+55*s, x+60*s, y+135*s], 200, 340, fill=(30,20,25), width=14)

def b_mask(d, u, D):
    vgrad(d, (30,20,55), (90,60,100))
    p = ease((u - D*.3)/(D*.35))
    mask_(d, 480, 620, 1.35, (110,105,130), False)
    mask_(d, 480 - 260*p, 620 - 40*p, 1.4, (255,205,70), True)
    lab(d, 480 - 230*p, 260, 'ظَاهِرٌ: إِيمَانٌ', (255,230,150), 52)
    if p > .5: lab(d, 560, 1000, 'بَاطِنٌ: كُفْرٌ', (255,170,150), 56)

def b_light(d, u, D):
    vgrad(d, (6,8,24), (20,18,40)); stars(d, u, 30, 500)
    off = ease((u - D*.62)/(D*.12))
    k = 1 - off
    d.polygon([(330, 1200), (630, 1200), (520, 540), (440, 540)], fill=(int(60+120*k), int(55+100*k), int(60+40*k)))
    if k > 0:
        glow(d, 480, 360, 300*k, (255,225,120), 24); d.ellipse([480-90*k, 360-90*k, 480+90*k, 360+90*k], fill=(255,240,180))
    q = ease(u/(D*.6))
    man(d, 480, 1120 - 260*q, 1.25 - .25*q, (15,12,18) if off < .5 else (105,105,130), walk=u if off < .5 else 0)
    lab(d, 480, 100, 'نُورُ الْإِيمَانِ' if off < .5 else 'أَعْرَضُوا .. فَذَهَبَ النُّورُ', (255,230,150) if off < .5 else (255,170,150), 56)

def b_nur(d, u, D):
    vgrad(d, (15,10,25), (55,30,30))
    p = ease((u - D*.45)/(D*.25))
    if p < 1: flames(d, 480, 760, 1.5*(1-.75*p), u)
    logs(d, 480, 760)
    if p > .4:
        for i in range(14):
            x = 380 + (i*47) % 200; y = 750 + (i*31) % 50; r = 11 + 5*math.sin(u*6+i)
            glow(d, x, y, r*2.6, (255,60,20), 26); d.ellipse([x-r, y-r*.6, x+r, y+r*.6], fill=(255,100,40))
    if p < 1:
        glow(d, 230 - 300*p, 330 - 200*p, 130, (255,235,140), 24)
        lab(d, 230 - 500*p, 330, 'النُّورُ', (255,240,170), 66)
        lab(d, 720, 330, 'الْإِحْرَاقُ', (255,170,130), 66)
    else:
        lab(d, 480, 230, 'ذَهَبَ النُّورُ', (190,200,220), 62)
        lab(d, 480, 990, 'وَبَقِيَ الْإِحْرَاقُ وَالدُّخَانُ', (255,170,130), 58)
        for i in range(12):
            q = (u*.25 + i/12) % 1; r = 30 + 70*q
            x = 300 + (i*91) % 360; y = 640 - 320*q
            d.ellipse([x-r, y-r, x+r, y+r], fill=(130,130,140,int(70*(1-q))))

def b_paths(d, u, D):
    vgrad(d, (20,30,60), (60,80,110))
    base = (480, 1120)
    for i, x in enumerate((40, 190, 760, 920, 330, 660)):
        if u > D*(.35 + .07*i):
            d.line([base, ((x+480)/2 + 60*(-1)**i, 800), (x, 420 + (i % 3)*90)], fill=(35,35,45), width=34, joint='curve')
            T(d, (x + (40 if x < 100 else -40 if x > 900 else 0), 370 + (i % 3)*90), '؟', 64, (255,150,130))
    d.line([base, (480, 250)], fill=(255,215,90), width=56)
    glow(d, 480, 220, 140, (255,235,150), 26); d.ellipse([420, 160, 540, 280], fill=(255,245,200))
    lab(d, 480, 112, 'النُّورُ وَاحِدٌ', (255,230,150), 56)
    if u > D*.55: lab(d, 480, 1065, 'وَالظُّلُمَاتُ كَثِيرَةٌ', (255,180,160), 52)

def b_summ(d, u, D):
    vgrad(d, (12,12,28), (40,35,60))
    for i, (w, m) in enumerate((('صُمٌّ', 'لَا يَسْمَعُونَ الْحَقَّ'), ('بُكْمٌ', 'لَا يَنْطِقُونَ بِهِ'), ('عُمْيٌ', 'لَا يُبْصِرُونَهُ'))):
        p = ease((u - D*.2*i)*2)
        if p <= 0: continue
        y = 250 + i*300
        x = 750 + (1-p)*500
        d.ellipse([x-110, y-110, x+110, y+110], fill=(255,207,58))
        T(d, (x, y), w, 84, (40,25,20))
        lab(d, 340 - (1-p)*700, y, m, size=52)
    if u > D*.75: lab(d, 480, 1120, '﴿فَهُمْ لَا يَرْجِعُونَ﴾', (160,240,180), 58)

def sky(d, u, flash=True, rain=1.0):
    vgrad(d, (12,16,32), (45,55,80))
    for x0, y0 in ((160,170), (480,120), (800,190)):
        for dx, dy, r in ((-110,20,90), (0,-30,125), (115,20,85)):
            d.ellipse([x0+dx-r+12*math.sin(u), y0+dy-r, x0+dx+r+12*math.sin(u), y0+dy+r], fill=(70,75,95))
    for i in range(int(90*rain)):
        x = (i*83) % 990; y = 280 + (u*800 + i*131) % 900
        d.line([(x, y), (x-12, y+48)], fill=(130,180,240,200), width=5)

def bolt(d, x, y, s):
    pts = [(x, y), (x-70*s, y+230*s), (x-5*s, y+220*s), (x-90*s, y+520*s), (x+90*s, y+170*s), (x+20*s, y+180*s), (x+80*s, y)]
    d.polygon(pts, fill=(255,240,140), outline=(255,255,255))

def b_storm(d, u, D):
    sky(d, u)
    if (u % 1.7) < .25: d.rectangle([0, 0, 960, 1200], fill=(220,230,255,110)); bolt(d, 250 + (int(u/1.7) % 3)*230, 250, 1.1)
    T(d, (480, 700), '﴿أَوْ كَصَيِّبٍ مِّنَ السَّمَاءِ', 70, (255,255,255))
    if u > D*.45: T(d, (480, 850), 'فِيهِ ظُلُمَاتٌ وَرَعْدٌ وَبَرْقٌ﴾', 70, (255,230,150))

def b_rainlife(d, u, D):
    vgrad(d, (90,120,160), (190,215,235))
    for x0 in (250, 700):
        for dx, dy, r in ((-90,10,70), (0,-30,95), (95,10,65)):
            d.ellipse([x0+dx-r, 210+dy-r, x0+dx+r, 210+dy+r], fill=(235,238,245))
    for i in range(50):
        x = (i*83) % 960; y = 290 + (u*520 + i*97) % 620
        d.line([(x, y), (x-6, y+34)], fill=(60,130,235), width=6)
    g = ease(u/D)
    d.ellipse([-200, 900-40*g, 1160, 1600], fill=(int(120-60*g), int(90+60*g), 55))
    for i, x in enumerate((120, 260, 400, 560, 700, 840)):
        flower(d, x, 1030 + (i % 2)*80, ease((u - D*(.15+.09*i))/(D*.3)), [(230,80,110), (150,90,210), (255,140,40)][i % 3])
    lab(d, 480, 440, 'الْوَحْيُ حَيَاةُ الْقُلُوبِ', (170,240,170), 60)

def b_storm2(d, u, D):
    sky(d, u)
    if (u % 2.0) < .2: d.rectangle([0, 0, 960, 1200], fill=(220,230,255,90))
    for i, (a, b, c) in enumerate((('الظُّلُمَاتُ', 'الشُّكُوكُ', (190,200,230)), ('الرَّعْدُ', 'الْوَعِيدُ', (255,180,150)), ('الْبَرْقُ', 'نُورُ الْحُجَجِ', (255,235,120)))):
        if u > D*.28*i:
            y = 470 + i*240
            lab(d, 730, y, a, c, 62); lab(d, 230, y, b, c, 56)
            arrow(d, (590, y), (400, y), ease((u - D*.28*i)*1.8), (255,207,58), 10)

def b_ears(d, u, D):
    sky(d, u)
    for i in range(6):
        p = (u*.7 + i/6) % 1
        d.arc([480-600*p, 260-600*p, 480+600*p, 260+600*p], 20, 160, fill=(255,170,120,int(230*(1-p))), width=12)
    d.ellipse([-200, 960, 1160, 1500], fill=(25,30,35))
    for i, x in enumerate((230, 480, 730)):
        man(d, x + 4*math.sin(u*30+i), 1040 + (i == 1)*40, 1.35, (15,12,20), ears=True)
    if u > D*.55: lab(d, 480, 560, '﴿وَاللَّهُ مُحِيطٌ بِالْكَافِرِينَ﴾', (160,240,180), 54)

def b_walk(d, u, D):
    per = 3.2
    on = (u % per) < per*.55
    n = int(u/per)
    dist = n*per*.55 + min(u % per, per*.55)
    if on:
        vgrad(d, (190,205,240), (245,240,215)); bolt(d, 780, 40, .9)
    else:
        vgrad(d, (6,8,18), (18,20,34))
    d.rectangle([0, 900, 960, 1200], fill=(120,95,70) if on else (22,20,24))
    for i in range(30):
        x = (i*83) % 990; y = (u*800 + i*131) % 880
        d.line([(x, y), (x-12, y+44)], fill=(90,130,200,170), width=4)
    x = 820 - (dist*85) % 660
    man(d, x, 1010, 1.4, (25,20,28) if on else (75,75,90), walk=u if on else 0)
    lab(d, 480, 1130, '﴿مَّشَوْا فِيهِ﴾' if on else '﴿قَامُوا﴾', (160,240,180) if on else (255,170,150), 60)
    if not on: T(d, (x, 560), '!', 110, (255,170,150))

def b_dua(d, u, D):
    night(d, u)
    for i in range(26):
        p = (u*.25 + i/26) % 1
        x = 480 + (((i*137) % 640) - 320)*(.35+p); y = 820 - 660*p
        sparkle(d, x, y, 17*(1-p)+4, (255,230,140))
    glow(d, 480, 800, 220, (255,200,120), 20)
    heart(d, 480, 800, 130 + 10*math.sin(u*3), (225,70,80))
    T(d, (480, 250), '«يَا مُقَلِّبَ الْقُلُوبِ', 70, (255,255,255))
    T(d, (480, 390), 'ثَبِّتْ قَلْبِي عَلَى دِينِكَ»', 70, (255,215,90))
    T(d, (480, 500), 'رَوَاهُ التِّرْمِذِيُّ', 40, (190,205,240))

SC = dict(blank=b_blank, fire=b_fire, dark=b_dark, verse=b_verse13, mask=b_mask, light=b_light, nur=b_nur, paths=b_paths,
          summ=b_summ, storm=b_storm, rainlife=b_rainlife, storm2=b_storm2, ears=b_ears, walk=b_walk, dua=b_dua)
PTR = {}

def board(key, t):
    im = Image.new('RGB', (960, 1200), (250, 249, 245))
    d = ImageDraw.Draw(im, 'RGBA')
    a, b = spans.get(key, (0, 1))
    u = max(0, t - a)
    SC[key](d, u, b - a)
    z = 1 + .07*ease(u/max(1, b - a)) if key != 'blank' else 1
    nw, nh = int(960*z), int(1200*z)
    im = im.resize((nw, nh), Image.BILINEAR).crop(((nw-960)//2, (nh-1200)//2, (nw-960)//2+960, (nh-1200)//2+1200))
    ImageDraw.Draw(im).rectangle([0, 0, 959, 1199], outline=(255, 207, 58), width=14)
    return im

def popout(fr, key, u, t):
    d = ImageDraw.Draw(fr, 'RGBA')
    if key in ('fire', 'nur', 'verse'):
        for i in range(30):
            p = (t*.35 + i/30) % 1
            x = 540 + (((i*137) % 500) - 250)*(.4+p) + 30*math.sin(t*3+i); y = 1350 - 1100*p
            r = 9*(1-p) + 2
            d.ellipse([x-r, y-r, x+r, y+r], fill=(255, 150 + (i*13) % 90, 50, int(255*(1-p))))
    if key in ('storm', 'storm2', 'ears', 'rainlife'):
        for i in range(34):
            x = (i*149) % 1080; y = (t*900 + i*211) % 1620
            d.line([(x, y), (x-9, y+46)], fill=(130,190,255,170), width=5)
    if key in ('dua', 'paths'):
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))

# surprised members around the board (the hook)
def gasp(fr, c, t):
    u = t - spans['dark'][0]
    if .35 < u < .75: fr = Image.blend(fr, Image.new('RGB', (W, H), 'black'), .6*(1 - abs(u-.55)/.2))
    if u < .75: return fr
    for k, (who, x) in enumerate(((5, 75), (4, 405), (1, 735))):
        p = ease((u - .75 - .15*k)/.3)
        if p <= 0: continue
        m = mouth_at(c, t) if who == c['sp'] else 3
        s = int(270*(.4 + .6*p))
        av = head_crop('c%d_%d' % (who, m), t).resize((s, s), Image.LANCZOS)
        cx, cy = x + 135, 195 + int(6*math.sin(t*8+k))
        fr.paste(av, (cx - s//2, cy - s//2), CIRC.resize((s, s)))
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse([cx-s//2, cy-s//2, cx+s//2, cy+s//2], outline=(255, 90, 60) if who != c['sp'] else (255, 207, 58), width=8)
        T(d, (cx + 118, cy - 105), '!', 90, (255, 207, 58), stroke_width=4, stroke_fill=(0,0,0))
    pill(ImageDraw.Draw(fr, 'RGBA'), 540, 380, NAMES[c['sp']], 42)
    return fr
