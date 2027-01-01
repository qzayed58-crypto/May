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

def desert(d, u, hot=1.0):
    vgrad(d, (255,190,110), (255,235,190))
    glow(d, 760, 190, 170, (255,245,200), 36); d.ellipse([680, 110, 840, 270], fill=(255,250,220))
    d.rectangle([0, 620, 960, 1200], fill=(222,170,100))
    for i in range(7):
        y = 660 + i*85; d.line([(x, y + 9*math.sin(x/90+i)) for x in range(0, 961, 40)], fill=(200,145,80), width=5)

def mirage(d, u, a=1.0, y=650, s=1.0):
    if a <= 0: return
    for i in range(7):
        w = (300 - i*28)*s*(.9 + .1*math.sin(u*5+i)); yy = y + i*13*s; x = 480 + 24*math.sin(u*3+i*1.4)
        d.ellipse([x-w, yy-9*s, x+w, yy+9*s], fill=(90,185,240,int((230-i*20)*a)))
    for i in range(6):
        x = 250 + i*90 + 10*math.sin(u*6+i)
        d.line([(x, y+10), (x+40, y+10)], fill=(235,250,255,int(230*a)), width=5)

def b_mir(d, u, D):
    desert(d, u); mirage(d, u)
    q = ease(u/(D*.9))
    man(d, 480, 1140 - 200*q, 1.5 - .35*q, (80,45,30), walk=u)
    if u > D*.55: lab(d, 480, 420, 'مَاءٌ! مَاءٌ!', (170,230,255), 68)

def b_gone(d, u, D):
    desert(d, u)
    q = ease(u/(D*.55))
    mirage(d, u, 1 - ease((u - D*.3)/(D*.3)), 650 + 120*q, 1 - .3*q)
    y = 940 - 150*q
    man(d, 480, y, 1.15 - .1*q, (80,45,30), walk=u if q < 1 else 0, ears=u > D*.65)
    if u > D*.65: lab(d, 480, 420, 'لَا شَيْءَ!', (255,140,110), 76)

def b_verse(d, u, D):
    vgrad(d, (45,22,30), (110,70,50)); stars(d, u, 20, 200)
    L = [('﴿وَالَّذِينَ كَفَرُوا أَعْمَالُهُمْ', (255,255,255), 0), ('كَسَرَابٍ بِقِيعَةٍ', (170,220,255), .14),
         ('يَحْسَبُهُ الظَّمْآنُ مَاءً', (255,255,255), .28), ('حَتَّىٰ إِذَا جَاءَهُ لَمْ يَجِدْهُ شَيْئًا', (255,170,140), .42),
         ('وَوَجَدَ اللَّهَ عِندَهُ', (255,215,90), .6), ('فَوَفَّاهُ حِسَابَهُ', (255,255,255), .72), ('وَاللَّهُ سَرِيعُ الْحِسَابِ﴾', (255,215,90), .84)]
    for i, (l, c, f) in enumerate(L):
        if u > D*f: T(d, (480, 150 + i*132), l, 54, c)

def b_words(d, u, D):
    desert(d, u); mirage(d, u, 1, 760)
    for i, (w, m, y) in enumerate((('سَرَابٌ', 'مَا يُرَى كَالْمَاءِ فِي الْحَرِّ', 150), ('قِيعَةٍ', 'أَرْضٌ مُسْتَوِيَةٌ', 440))):
        if u > D*.35*i:
            lab(d, 480, y, w, (255,215,90), 70); lab(d, 480, y+120, m, size=44)

def cards(d, u, D, title, items, bg):
    vgrad(d, *bg)
    lab(d, 480, 130, title, (255,215,90), 56)
    for i, (t, col) in enumerate(items):
        p = ease((u - D*(.1 + .22*i))*1.8)
        if p > 0: lab(d, 480 - (1-p)*900, 350 + i*200, t, col, 52)

def b_deeds(d, u, D):
    cards(d, u, D, 'أَعْمَالٌ حَسَنَةٌ', (('صِلَةُ الرَّحِمِ', (255,255,255)), ('إِطْعَامُ الْجَائِعِ', (255,255,255)), ('فَكُّ الْأَسِيرِ', (255,255,255))), ((30,40,70), (70,90,130)))
    if u > D*.75: lab(d, 480, 1045, 'وَلَكِنْ .. بِلَا إِيمَانٍ', (255,170,140), 54)

def b_justice(d, u, D):
    vgrad(d, (20,40,45), (60,95,95))
    tilt = 0
    d.polygon([(440, 900), (520, 900), (492, 380), (468, 380)], fill=(200,160,60)); d.ellipse([350, 870, 610, 940], fill=(170,130,45))
    s = 30*math.sin(u*2)*(1 - ease(u/D))
    d.line([(190, 390-s), (770, 390+s)], fill=(235,195,80), width=20)
    for x, y in ((190, 390-s), (770, 390+s)):
        for dx in (-110, 110): d.line([(x, y), (x+dx, y+230)], fill=(235,195,80), width=6)
        d.pieslice([x-125, y+175, x+125, y+285], 0, 180, fill=(235,195,80))
    lab(d, 480, 160, 'اللَّهُ لَا يَظْلِمُ أَحَدًا', (255,215,90), 62)
    if u > D*.45: lab(d, 480, 1045, 'يُجَازَى عَلَى حَسَنَاتِهِ فِي الدُّنْيَا', (170,240,170), 48)

def b_haba(d, u, D):
    vgrad(d, (18,16,30), (60,50,70))
    T(d, (480, 200), '﴿وَقَدِمْنَا إِلَىٰ مَا عَمِلُوا مِنْ عَمَلٍ', 52, (255,255,255))
    if u > D*.45: T(d, (480, 320), 'فَجَعَلْنَاهُ هَبَاءً مَّنثُورًا﴾', 58, (255,215,90))
    blow = ease((u - D*.55)/(D*.4))
    for i in range(220):
        x = 360 + (i*67) % 240 + blow*(((i*131) % 900) - 250) ; y = 620 + (i*43) % 300 - blow*((i*89) % 250) + 4*math.sin(u*6+i)
        r = 9 - 6*blow
        d.ellipse([x-r, y-r, x+r, y+r], fill=(230,195,130,int(255 - 150*blow)))

def b_three(d, u, D):
    vgrad(d, (12,30,55), (45,80,110))
    lab(d, 480, 130, 'لِيُقْبَلَ الْعَمَلُ', (255,215,90), 62)
    for i, (t, s) in enumerate((('الْإِيمَانُ', 'أَسَاسُهُ'), ('الْإِخْلَاصُ', 'لِلَّهِ وَحْدَهُ'), ('الِاتِّبَاعُ', 'عَلَى هَدْيِ النَّبِيِّ ﷺ'))):
        p = ease((u - D*.25*i)*1.8)
        if p <= 0: continue
        y = 300 + i*260
        d.rounded_rectangle([140, y - (1-p)*60, 820, y+200 - (1-p)*60], 36, fill=(255,207,58,int(255*p)))
        T(d, (480, y+65 - (1-p)*60), t, 66, (40,25,20)); T(d, (480, y+150 - (1-p)*60), s, 46, (80,50,30))

def b_self(d, u, D):
    vgrad(d, (35,18,48), (95,60,90))
    d.ellipse([230, 320, 730, 940], fill=(200,220,240), outline=(228,176,52), width=22)
    man(d, 480, 870, 1.35, (60,70,100))
    for sd in (-1, 1): sparkle(d, 480+sd*170, 450 + 14*math.sin(u*3), 34, (255,215,70))
    T(d, (480, 130), '﴿وَهُمْ يَحْسَبُونَ', 58, (255,255,255)); T(d, (480, 240), 'أَنَّهُمْ يُحْسِنُونَ صُنْعًا﴾', 54, (255,215,90))
    if u > D*.55: lab(d, 480, 1045, 'رَاجِعْ نَفْسَكَ', (170,240,170), 58)

def b_radd(d, u, D):
    night(d, u)
    T(d, (480, 250), '«مَنْ عَمِلَ عَمَلًا لَيْسَ عَلَيْهِ', 54, (255,255,255))
    T(d, (480, 380), 'أَمْرُنَا فَهُوَ رَدٌّ»', 62, (255,215,90))
    T(d, (480, 500), 'رَوَاهُ مُسْلِمٌ', 40, (190,205,240))

def b_water(d, u, D):
    vgrad(d, (130,200,245), (220,245,230))
    d.rectangle([0, 760, 960, 1200], fill=(110,160,80))
    d.ellipse([110, 780, 850, 1120], fill=(55,140,220))
    for i in range(4):
        p = (u*.35 + i/4) % 1
        d.ellipse([480-330*p, 950-140*p, 480+330*p, 950+140*p], outline=(215,240,255,int(220*(1-p))), width=6)
    man(d, 190, 820, 1.2, (60,35,30))
    for x in (800, 880):
        d.line([(x, 800), (x, 640)], fill=(120,80,50), width=20); d.ellipse([x-75, 520, x+75, 680], fill=(55,135,60))
    lab(d, 480, 150, 'مَاءٌ حَقِيقِيٌّ', (170,230,255), 62)
    if u > D*.45: lab(d, 480, 290, 'إِيمَانٌ وَإِخْلَاصٌ وَاتِّبَاعٌ', (255,230,150), 50)

SC = dict(blank=b_blank, mir=b_mir, gone=b_gone, verse=b_verse, words=b_words, deeds=b_deeds, justice=b_justice, haba=b_haba, three=b_three, self=b_self, radd=b_radd, ask=b_water)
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
    if key in ('mir', 'gone', 'haba'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'radd':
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
