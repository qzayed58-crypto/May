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


def trio(sp):
    o = [w for w in (5, 4, 1, 6, 2) if w != sp][:2]
    return ((o[0], 75), (sp, 405), (o[1], 735))

def temple(d, u):
    vgrad(d, (35,18,50), (120,70,50))
    for x in (60, 900):
        d.rectangle([x-45, 150, x+45, 900], fill=(90,60,50)); d.rectangle([x-70, 120, x+70, 165], fill=(120,85,60))
        glow(d, x, 420, 90, (255,170,60), 22); flames(d, x, 440, .25, u)
    d.rectangle([0, 900, 960, 1200], fill=(70,45,35))

GD, GD2, ED = (228,176,52), (190,140,40), (120,82,20)
def idol(d, u, x=480):
    glow(d, x, 420, 300, (255,215,110), 14)
    d.rectangle([x-230, 780, x+230, 900], fill=(110,80,65), outline=ED, width=6); d.rectangle([x-190, 730, x+190, 780], fill=(135,100,80))
    d.rounded_rectangle([x-150, 430, x+150, 740], 60, fill=GD, outline=ED, width=8)
    for sd in (-1, 1):
        d.line([(x+sd*140, 480), (x+sd*195, 640), (x+sd*80, 690)], fill=GD2, width=52, joint='curve')
    d.rounded_rectangle([x-120, 180, x+120, 450], 80, fill=GD, outline=ED, width=8)
    d.polygon([(x-130, 220), (x-100, 90), (x-45, 180), (x, 60), (x+45, 180), (x+100, 90), (x+130, 220)], fill=(255,205,70), outline=ED)
    d.ellipse([x-18, 130, x+18, 166], fill=(200,40,60))
    for sd in (-1, 1):
        d.ellipse([x+sd*55-30, 270, x+sd*55+30, 305], fill=(245,240,220), outline=ED, width=5); d.ellipse([x+sd*55-10, 276, x+sd*55+10, 300], fill=(40,25,20))
    d.polygon([(x, 290), (x-24, 362), (x+24, 362)], fill=GD2)
    d.line([(x-50, 400), (x+50, 400)], fill=ED, width=10)
    d.arc([x-90, 420, x+90, 520], 20, 160, fill=(60,160,200), width=18)

def plate(d, bite=False):
    d.ellipse([540, 930, 860, 1020], fill=(215,215,225), outline=(130,130,145), width=6)
    for i, (x, y) in enumerate(((620,950), (690,935), (765,955), (660,975), (730,980))):
        if bite and i == 1: continue
        d.ellipse([x-38, y-30, x+38, y+26], fill=[(240,160,40), (200,60,50), (235,180,50)][i % 3])

def crowd(d, u):
    for i, x in enumerate((130, 300)):
        b = 30*math.sin(u*2 + i)
        d.ellipse([x-85, 1000+b, x+85, 1150+b*.3], fill=(25,18,28))
        d.ellipse([x+30, 970+b*1.3, x+110, 1050+b*1.3], fill=(25,18,28))
        d.line([(x-60, 1140), (x+110, 1140)], fill=(25,18,28), width=34)

def b_blank(d, u, D):
    vgrad(d, (2,3,8), (12,10,22)); stars(d, u, 30, 1150)

def wall(d):
    vgrad(d, (38,26,30), (16,11,18))
    for j, y in enumerate(range(0, 1200, 90)):
        d.line([(0, y), (960, y)], fill=(70,50,48, 90), width=3)
        for x in range((j % 2)*90, 960, 180): d.line([(x, y), (x, y+90)], fill=(70,50,48, 90), width=3)

def niche(d, fill):
    d.pieslice([200, 240, 760, 800], 180, 360, fill=fill)
    d.rectangle([200, 520, 760, 920], fill=fill)
    d.arc([200, 240, 760, 800], 180, 360, fill=(190,150,90), width=16)
    d.line([(200, 520), (200, 920), (760, 920), (760, 520)], fill=(190,150,90), width=16)

def lamp(d, x, y, s, u, on=1.0):
    d.polygon([(x-110*s, y+40*s), (x+110*s, y+40*s), (x+55*s, y+120*s), (x-55*s, y+120*s)], fill=(175,125,45))
    d.ellipse([x-110*s, y+15*s, x+110*s, y+65*s], fill=(215,165,70))
    if on > 0:
        h = (170 + 12*math.sin(u*9))*s*on
        for k, c in ((1.0, (255,150,40)), (.68, (255,200,70)), (.38, (255,245,190))):
            d.ellipse([x-46*s*k, y+30*s-h*k, x+46*s*k, y+38*s], fill=c)

def glass(d, x, y, s, a=1.0):
    d.ellipse([x-190*s, y-240*s, x+190*s, y+150*s], fill=(200,230,255, int(45*a)), outline=(215,240,255, int(235*a)), width=8)
    d.arc([x-160*s, y-210*s, x+160*s, y+120*s], 195, 250, fill=(255,255,255, int(220*a)), width=12)

def b_niche(d, u, D):
    wall(d); niche(d, (26,17,22))
    on = ease((u - D*.35)/(D*.3))
    if on > 0: glow(d, 480, 700, 420*on, (255,200,90), 28)
    lamp(d, 480, 750, 1.0, u, on)
    if u > D*.7: lab(d, 480, 1030, 'مِصْبَاحٌ فِي مِشْكَاةٍ', (255,230,150), 58)

def b_star(d, u, D):
    wall(d); niche(d, (55,36,28))
    p = ease(u/(D*.5))
    glow(d, 480, 660, 300 + 260*p, (255,220,120), 26)
    lamp(d, 480, 750, 1.0, u)
    glass(d, 480, 720, 1.0, p)
    for i in range(16):
        a = i*math.tau/16 + u*.35; r = 230 + 90*p + 25*math.sin(u*4 + i)
        d.line([(480+r*.82*math.cos(a), 670+r*.82*math.sin(a)), (480+r*math.cos(a), 670+r*math.sin(a))], fill=(255,240,180, int(210*p)), width=7)
    if u > D*.55: lab(d, 480, 140, 'كَأَنَّهَا كَوْكَبٌ دُرِّيٌّ', (170,215,255), 62)

def verse_(d, u, D, L, top, step):
    vgrad(d, (10,14,35), (45,32,30)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.9*i/len(L): T(d, (480, top + i*step), l, 52, c)

def b_verse1(d, u, D):
    w, g, b = (255,255,255), (255,215,90), (170,215,255)
    verse_(d, u, D, [('﴿اللَّهُ نُورُ السَّمَاوَاتِ وَالْأَرْضِ', g), ('مَثَلُ نُورِهِ كَمِشْكَاةٍ', w), ('فِيهَا مِصْبَاحٌ', w), ('الْمِصْبَاحُ فِي زُجَاجَةٍ', b),
        ('الزُّجَاجَةُ كَأَنَّهَا كَوْكَبٌ دُرِّيٌّ', b), ('يُوقَدُ مِن شَجَرَةٍ مُّبَارَكَةٍ', w), ('زَيْتُونَةٍ لَّا شَرْقِيَّةٍ وَلَا غَرْبِيَّةٍ﴾', w)], 180, 135)

def b_verse2(d, u, D):
    w, g, b = (255,255,255), (255,215,90), (170,215,255)
    verse_(d, u, D, [('﴿يَكَادُ زَيْتُهَا يُضِيءُ', w), ('وَلَوْ لَمْ تَمْسَسْهُ نَارٌ', w), ('نُّورٌ عَلَىٰ نُورٍ', g), ('يَهْدِي اللَّهُ لِنُورِهِ مَن يَشَاءُ', g),
        ('وَيَضْرِبُ اللَّهُ الْأَمْثَالَ لِلنَّاسِ', b), ('وَاللَّهُ بِكُلِّ شَيْءٍ عَلِيمٌ﴾', b)], 220, 150)

def b_mishkah(d, u, D):
    wall(d); niche(d, (50,34,30))
    glow(d, 480, 660, 330, (255,205,100), 24)
    lamp(d, 480, 750, 1.0, u)
    lab(d, 480, 130, 'الْمِشْكَاةُ: كُوَّةٌ غَيْرُ نَافِذَةٍ', (255,215,90), 54)
    if u > D*.5: lab(d, 480, 1030, 'تَجْمَعُ النُّورَ', (170,215,255), 52)

def b_heart(d, u, D):
    vgrad(d, (20,14,38), (60,32,48))
    heart(d, 480, 610, 300, (150,55,70))
    glow(d, 480, 640, 300, (255,215,110), 28)
    glass(d, 480, 650, .9)
    lamp(d, 480, 680, .7, u)
    if u > D*.1: lab(d, 480, 120, 'الْمِشْكَاةُ: الصَّدْرُ', (255,255,255), 52)
    if u > D*.38: lab(d, 480, 250, 'الزُّجَاجَةُ: الْقَلْبُ', (170,215,255), 52)
    if u > D*.66: lab(d, 480, 1030, 'الْمِصْبَاحُ: نُورُ الْإِيمَانِ', (255,215,90), 52)

def b_clear(d, u, D):
    vgrad(d, (8,18,38), (30,55,80))
    glow(d, 480, 580, 400, (255,230,150), 26)
    lamp(d, 480, 640, 1.2, u)
    glass(d, 480, 600, 1.35)
    lab(d, 480, 120, 'صَافِيَةٌ', (170,215,255), 66)
    if u > D*.35: lab(d, 480, 920, 'رَقِيقَةٌ', (255,255,255), 62)
    if u > D*.65: lab(d, 480, 1040, 'كَقَلْبِ الْمُؤْمِنِ', (255,215,90), 56)

def b_tree(d, u, D):
    q = ease(u/(D*.95))
    vgrad(d, (100,170,230), (245,215,160))
    a = math.pi*(1 - q)
    sx, sy = 480 + 390*math.cos(a), 640 - 440*math.sin(a)
    glow(d, sx, sy, 170, (255,235,150), 34); d.ellipse([sx-62, sy-62, sx+62, sy+62], fill=(255,220,80))
    d.rectangle([0, 930, 960, 1200], fill=(150,120,70))
    d.polygon([(440, 940), (520, 940), (505, 620), (455, 620)], fill=(110,75,45))
    for x, y, r in ((380,590,135), (580,590,135), (480,490,160), (330,690,95), (630,690,95)):
        d.ellipse([x-r, y-r*.8, x+r, y+r*.8], fill=(75,125,65))
    for i in range(26):
        x = 310 + (i*83) % 340; y = 450 + (i*47) % 260
        d.ellipse([x-12, y-17, x+12, y+17], fill=(45,70,30))
    lab(d, 480, 120, 'لَا شَرْقِيَّةٍ وَلَا غَرْبِيَّةٍ', (255,230,150), 58)
    if u > D*.5: lab(d, 480, 1040, 'الشَّمْسُ تُصِيبُهَا طُولَ النَّهَارِ', (255,255,255), 48)

def b_oil(d, u, D):
    vgrad(d, (20,12,28), (60,40,30))
    g = .5 + .5*math.sin(u*3)
    glow(d, 480, 680, 300 + 50*g, (255,200,60), 24)
    d.rounded_rectangle([330, 500, 630, 920], 80, fill=(215,240,255, 50), outline=(215,240,255), width=8)
    d.rounded_rectangle([345, 620, 615, 905], 65, fill=(225,170,35, 235))
    d.rectangle([420, 420, 540, 505], outline=(215,240,255), width=8)
    for i in range(10):
        sparkle(d, 370 + (i*61) % 230, 650 + (i*97) % 220, 9 + 7*abs(math.sin(u*4 + i)), (255,245,190))
    lab(d, 480, 160, 'يَكَادُ يُضِيءُ!', (255,230,150), 68)
    if u > D*.5: lab(d, 480, 1030, 'فِطْرَةٌ تَمِيلُ إِلَى الْحَقِّ', (170,215,255), 52)

def b_nur2(d, u, D):
    vgrad(d, (6,8,24), (30,24,45)); stars(d, u, 30, 1000)
    q = ease(u/(D*.6))
    x1, x2 = 220 + 190*q, 740 - 190*q
    glow(d, x1, 620, 270, (120,190,255), 30); glow(d, x2, 620, 270, (255,200,80), 30)
    d.ellipse([x1-90, 530, x1+90, 710], fill=(170,215,255, 200)); d.ellipse([x2-90, 530, x2+90, 710], fill=(255,220,110, 200))
    lab(d, x1, 860, 'الْفِطْرَةُ', (170,215,255), 52); lab(d, x2, 990, 'الْوَحْيُ', (255,215,90), 52)
    if u > D*.62: lab(d, 480, 180, 'نُورٌ عَلَىٰ نُورٍ', (255,255,255), 76)

def b_mosque(d, u, D):
    vgrad(d, (8,12,35), (45,48,85)); stars(d, u, 40, 480)
    d.rectangle([0, 900, 960, 1200], fill=(30,35,48))
    d.rectangle([200, 600, 680, 900], fill=(200,180,145))
    d.pieslice([290, 450, 590, 750], 180, 360, fill=(60,140,120))
    d.rectangle([730, 390, 800, 900], fill=(200,180,145)); d.polygon([(718, 390), (765, 290), (812, 390)], fill=(60,140,120))
    glow(d, 440, 760, 280, (255,215,120), 24)
    for x in (250, 395, 560):
        d.pieslice([x, 680, x+80, 780], 180, 360, fill=(255,220,120)); d.rectangle([x, 730, x+80, 860 if x != 395 else 900], fill=(255,220,120))
    T(d, (480, 160), '﴿فِي بُيُوتٍ أَذِنَ اللَّهُ أَن تُرْفَعَ', 56, (255,255,255))
    T(d, (480, 270), 'وَيُذْكَرَ فِيهَا اسْمُهُ﴾', 58, (255,215,90))
    if u > D*.5: lab(d, 480, 1030, 'الصَّلَاةُ وَالذِّكْرُ', (170,240,170), 56)

def b_clean(d, u, D):
    vgrad(d, (18,14,34), (55,35,55))
    p = ease(u/(D*.8))
    heart(d, 480, 620, 290, (160,55,75))
    glow(d, 480, 640, 120 + 330*p, (255,225,130), 26)
    for i in range(14):
        x = 290 + (i*97) % 380; y = 470 + (i*61) % 270
        if i/14 > p: d.ellipse([x-30, y-24, x+30, y+24], fill=(25,18,22, 220))
        else: sparkle(d, x, y, 12 + 5*math.sin(u*5 + i), (255,240,170))
    lab(d, 480, 120, 'نَقِّ قَلْبَكَ مِنَ الذُّنُوبِ', (255,255,255), 54)
    if u > D*.35: lab(d, 480, 250, 'وَأَمِدَّهُ بِالْقُرْآنِ', (255,215,90), 54)
    if u > D*.65: lab(d, 480, 1030, 'يَزْدَدْ نُورًا', (170,215,255), 60)

SC = dict(blank=b_blank, niche=b_niche, star=b_star, verse1=b_verse1, verse2=b_verse2, mishkah=b_mishkah, heart=b_heart, clear=b_clear, tree=b_tree, oil=b_oil, nur2=b_nur2, mosque=b_mosque, clean=b_clean)
PTR = {}

def board(key, t):
    im = Image.new('RGB', (960, 1200), (250, 249, 245))
    d = ImageDraw.Draw(im, 'RGBA')
    a, b = spans.get(key, (0, 1))
    u = min(max(0, t - a), b - a)      # the screen freezes while the members talk
    SC[key](d, u, b - a)
    z = 1 + .07*ease(u/max(1, b - a)) if key != 'blank' else 1
    nw, nh = int(960*z), int(1200*z)
    im = im.resize((nw, nh), Image.BILINEAR).crop(((nw-960)//2, (nh-1200)//2, (nw-960)//2+960, (nh-1200)//2+1200))
    ImageDraw.Draw(im).rectangle([0, 0, 959, 1199], outline=(255, 207, 58), width=14)
    return im

def popout(fr, key, u, t):
    d = ImageDraw.Draw(fr, 'RGBA')
    if key in ('niche', 'oil'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'mosque':
        for i in range(26):
            p = (t*.2 + i/26) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 16*(1-p)+4, (255,225,120))

def pause_icon(d):
    d.ellipse([130, 450, 230, 550], fill=(0,0,0,190), outline=(255,255,255), width=5)
    for x in (158, 190): d.rounded_rectangle([x, 475, x+14, 525], 6, fill=(255,255,255))

# surprised members around the board (the hook)
def gasp(fr, c, t):
    u = t - c['a'] + .75
    
    if u < .75: return fr
    for k, (who, x) in enumerate(trio(c['sp'])):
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
