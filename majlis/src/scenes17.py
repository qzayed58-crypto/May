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

def sky_(d, u, dark):
    mix = lambda a, b: tuple(int(p+(q-p)*dark) for p, q in zip(a, b))
    vgrad(d, mix((120,190,240), (28,34,52)), mix((250,232,190), (85,92,115)))
    d.rectangle([0, 960, 960, 1200], fill=mix((135,150,80), (48,55,45)))

ROCK = [(70,980), (120,800), (260,660), (470,610), (690,640), (840,770), (900,980)]
def rock(d):
    d.polygon(ROCK, fill=(120,122,132), outline=(70,72,82), width=8)
    d.line([(250,720), (420,650), (600,655)], fill=(190,195,205), width=14)

def soil(d, u, gone, green=1.0):
    k = 1 - gone
    if k > .02:
        top = [(95,900), (130,795), (262,652), (470,600), (690,630), (838,762), (875,880)]
        d.polygon([(95,900)] + top + [(875,880), (700,900-150*k), (480,930-200*k), (260,900-150*k)], fill=(130,88,52, int(255*min(1, k*1.6))))
    for i in range(13):
        x = 160 + i*54; y = 760 - 150*math.sin(math.pi*(x-100)/780) + 10
        fall = ease((gone - (i % 5)*.1)*1.8)
        X = x + (110 if x > 480 else -110)*fall; Y = y + 420*fall
        if fall > .8: continue
        h = 62*green*(1 - .5*fall)
        d.line([(X, Y), (X + 8*math.sin(u*3+i), Y-h)], fill=(70,160,60), width=9)
        for sd in (-1, 1): d.ellipse([X+sd*22-18, Y-h-12, X+sd*22+18, Y-h+10], fill=(95,190,70))

def rain_(d, u, n, col=(150,200,255,220)):
    for i in range(n):
        x = (i*83) % 1000; y = (u*1100 + i*131) % 1000
        d.line([(x, y), (x-18, y+62)], fill=col, width=7)

def clouds_(d, u, col=(60,66,90)):
    for x0, y0 in ((180,150), (500,110), (810,170)):
        for dx, dy, r in ((-110,20,85), (0,-20,115), (110,20,80)):
            d.ellipse([x0+dx-r+14*math.sin(u), y0+dy-r, x0+dx+r+14*math.sin(u), y0+dy+r], fill=col)

def b_rock(d, u, D):
    sky_(d, u, 0)
    glow(d, 800, 170, 130, (255,235,140), 30); d.ellipse([740, 110, 860, 230], fill=(255,215,70))
    rock(d); soil(d, u, 0, ease((u - D*.2)/(D*.55)))
    if u > D*.65: lab(d, 480, 1085 - 45, 'مَا أَجْمَلَ زَرْعِي!', (255,230,150), 58)

def b_rain(d, u, D):
    dark = ease(u/(D*.2))
    sky_(d, u, dark); rock(d)
    gone = ease((u - D*.25)/(D*.55))
    soil(d, u, gone)
    if u > D*.1:
        clouds_(d, u); rain_(d, u, 110)
        for i in range(24):
            p = (u*.9 + i/24) % 1
            if .05 < gone < .98:
                x = 480 + (i % 2*2-1)*(220 + 260*p); y = 760 + 300*p*p
                d.ellipse([x-20, y-9, x+20, y+9], fill=(120,80,48,230))
    if u > D*.82: lab(d, 480, 1045, 'لَمْ يَبْقَ شَيْءٌ!', (255,160,130), 66)

def b_verse(d, u, D):
    vgrad(d, (20,22,45), (55,55,80)); stars(d, u, 20, 250)
    L = [('﴿يَا أَيُّهَا الَّذِينَ آمَنُوا', (255,255,255), 0), ('لَا تُبْطِلُوا صَدَقَاتِكُم', (255,170,140), .1),
         ('بِالْمَنِّ وَالْأَذَىٰ﴾', (255,215,90), .2), ('﴿فَمَثَلُهُ كَمَثَلِ صَفْوَانٍ عَلَيْهِ تُرَابٌ', (255,255,255), .42),
         ('فَأَصَابَهُ وَابِلٌ', (170,215,255), .62), ('فَتَرَكَهُ صَلْدًا﴾', (255,215,90), .8)]
    for i, (l, c, f) in enumerate(L):
        if u > D*f: T(d, (480, 160 + i*140), l, 52, c)
    d.polygon([(250,1185), (320,1040), (480,990), (650,1045), (720,1185)], fill=(120,122,132))

def b_words(d, u, D):
    vgrad(d, (25,45,70), (70,100,120))
    for i, (w, m) in enumerate((('صَفْوَانٌ', 'حَجَرٌ أَمْلَسُ'), ('وَابِلٌ', 'مَطَرٌ شَدِيدٌ'), ('صَلْدًا', 'أَمْلَسَ لَا شَيْءَ عَلَيْهِ'))):
        p = ease((u - D*.2*i)*2)
        if p <= 0: continue
        y = 280 + i*300
        d.rounded_rectangle([270 - (1-p)*800, y-80, 690 - (1-p)*800, y+60], 40, fill=(255,207,58))
        T(d, (480 - (1-p)*800, y-12), w, 72, (40,25,20))
        lab(d, 480 + (1-p)*800, y+125, m, size=48)

def two(d, u, D, title, left_fill, a, b, c):
    vgrad(d, *left_fill)
    lab(d, 480, 130, title, (255,215,90), 60)
    man(d, 720, 900, 1.45, (25,18,28)); man(d, 240, 900, 1.3, (85,75,100))
    d.ellipse([445, 700, 515, 770], fill=(235,190,60), outline=(150,110,30), width=6)
    arrow(d, (650, 735), (540, 735), ease((u - D*.1)*1.5), (255,215,90), 12)
    if u > D*.3: lab(d, 700, 440, a, (255,230,150), 46)
    if u > D*.55: lab(d, 260, 560, b, (255,170,150), 46)
    if u > D*.75: lab(d, 480, 1045, c, (255,255,255), 50)

def b_mann(d, u, D):
    two(d, u, D, 'الْمَنُّ', ((50,25,50), (110,65,70)), 'أَنَا أَعْطَيْتُكَ!', 'يَنْكَسِرُ قَلْبُهُ', 'تَذْكِيرُهُ بِعَطَائِكَ')

def b_adha(d, u, D):
    two(d, u, D, 'الْأَذَى', ((55,25,25), (120,70,55)), 'كَلَامٌ جَارِحٌ', 'إِهَانَةٌ', 'أَوْ إِخْبَارُ النَّاسِ بِحَاجَتِهِ')

def b_maroof(d, u, D):
    night(d, u)
    heart(d, 480, 620, 120 + 10*math.sin(u*3), (225,90,100))
    T(d, (480, 230), '﴿قَوْلٌ مَّعْرُوفٌ وَمَغْفِرَةٌ', 58, (255,255,255))
    T(d, (480, 350), 'خَيْرٌ مِّن صَدَقَةٍ يَتْبَعُهَا أَذًى﴾', 54, (255,215,90))
    if u > D*.55: lab(d, 480, 900, 'كَلِمَةٌ طَيِّبَةٌ تَجْبُرُ الْخَاطِرَ', (170,240,170), 50)

def b_riya(d, u, D):
    vgrad(d, (20,12,30), (80,45,70))
    d.polygon([(380, 0), (580, 0), (760, 920), (200, 920)], fill=(255,240,190,60))
    man(d, 480, 920, 1.5, (25,18,28))
    d.ellipse([560, 640, 630, 710], fill=(235,190,60), outline=(150,110,30), width=6)
    for i, x in enumerate((110, 250, 710, 850)):
        man(d, x, 1090, .95, (10,8,14))
        d.ellipse([x-22, 850, x+22, 876], fill=(245,245,245)); d.ellipse([x-8, 854, x+8, 872], fill=(30,20,20))
    lab(d, 480, 130, 'الرِّيَاءُ', (255,160,130), 68)
    if u > D*.45: lab(d, 480, 300, 'يُعْطِي لِيُقَالَ: كَرِيمٌ!', (255,230,150), 52)

def b_mannan(d, u, D):
    vgrad(d, (30,10,20), (85,35,35))
    T(d, (480, 210), '«ثَلَاثَةٌ لَا يُكَلِّمُهُمُ اللَّهُ', 58, (255,255,255))
    T(d, (480, 330), 'يَوْمَ الْقِيَامَةِ»', 58, (255,255,255))
    for i, t in enumerate(('الْمُسْبِلُ إِزَارَهُ', 'الْمَنَّانُ بِمَا أَعْطَى', 'الْمُنْفِقُ سِلْعَتَهُ بِالْكَذِبِ')):
        p = ease((u - D*.15*(i+1))*1.8)
        if p > 0: lab(d, 480 - (1-p)*900, 520 + i*170, t, (255,215,90) if i == 1 else (255,255,255), 56 if i == 1 else 46)
    T(d, (480, 1040), 'رَوَاهُ مُسْلِمٌ', 40, (235,220,190))

def b_garden(d, u, D):
    sky_(d, u, .3*ease(u/(D*.3)))
    d.polygon([(0,1200), (0,1000), (480,560), (960,1000), (960,1200)], fill=(95,150,70))
    g = ease(u/(D*.6))
    for i, (x, y) in enumerate(((480,590), (340,720), (620,720), (210,860), (480,850), (750,860))):
        h = 60 + 70*g
        d.line([(x, y), (x, y-h)], fill=(110,75,45), width=18)
        d.ellipse([x-70*(.5+.5*g), y-h-90*(.5+.5*g), x+70*(.5+.5*g), y-h+30], fill=(50,125,55))
        if g > .7:
            for dx, dy in ((-28,-30), (20,-50), (30,-5)): d.ellipse([x+dx-12, y-h+dy-12, x+dx+12, y-h+dy+12], fill=(230,80,60))
    clouds_(d, u, (150,160,185)); rain_(d, u*.8, 55)
    lab(d, 480, 1045, 'نَفْسُ الْمَطَرِ .. فَأَثْمَرَتْ!', (170,240,170), 54)

def b_show(d, u, D):
    vgrad(d, (12,40,45), (40,90,85))
    T(d, (480, 220), '﴿إِن تُبْدُوا الصَّدَقَاتِ', 62, (255,255,255))
    T(d, (480, 340), 'فَنِعِمَّا هِيَ﴾', 66, (255,215,90))
    if u > D*.35: lab(d, 480, 600, 'إِظْهَارُهَا لِيَقْتَدِيَ النَّاسُ: خَيْرٌ', (170,240,170), 46)
    if u > D*.6: lab(d, 480, 800, 'إِظْهَارُهَا لِيَمْدَحَكَ النَّاسُ: رِيَاءٌ', (255,170,150), 46)
    if u > D*.8: lab(d, 480, 1000, 'الْفَرْقُ فِي النِّيَّةِ', (255,230,150), 56)

def b_hide(d, u, D):
    night(d, u)
    man(d, 480, 1000, 1.5, (18,16,28))
    d.ellipse([555, 795, 625, 865], fill=(235,190,60), outline=(150,110,30), width=6)
    T(d, (480, 230), '«حَتَّى لَا تَعْلَمَ شِمَالُهُ', 60, (255,255,255))
    T(d, (480, 350), 'مَا تُنْفِقُ يَمِينُهُ»', 60, (255,215,90))
    if u > D*.55: lab(d, 480, 500, 'فِي ظِلِّ اللَّهِ يَوْمَ الْقِيَامَةِ', (170,220,255), 46)

def b_ask_(d, u, D):
    night(d, u)
    for i, (l, c) in enumerate((('أَعْطِ .. ثُمَّ انْسَ', (255,230,150)), ('لَا تَمُنَّ وَلَا تُؤْذِ', (255,180,170)), ('أَخْفِ مَا اسْتَطَعْتَ', (170,220,255)), ('وَاجْعَلْهَا لِلَّهِ وَحْدَهُ', (170,240,170)))):
        p = ease((u - D*.12*i)*1.6)
        if p <= 0: continue
        y = 270 + i*205
        glow(d, 480, y, 130, c, 8); lab(d, 480 - (1-p)*900, y, l, c, 58)

SC = dict(blank=b_blank, rock=b_rock, rain=b_rain, verse=b_verse, words=b_words, mann=b_mann, adha=b_adha, maroof=b_maroof, riya=b_riya, mannan=b_mannan, garden=b_garden, show=b_show, hide=b_hide, ask=b_ask_)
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
    if (key == 'rain' and u > 1.0) or key == 'garden':
        for i in range(34):
            x = (i*149) % 1080; y = (t*900 + i*211) % 1620
            d.line([(x, y), (x-9, y+46)], fill=(130,190,255,170), width=5)
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key in ('hide', 'maroof'):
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
