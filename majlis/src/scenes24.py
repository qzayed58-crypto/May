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

W_, G_, B_, R_ = (255,255,255), (255,215,90), (170,215,255), (255,170,140)

def city(d, sky1, sky2, ground, house, lit, palm, leaves=1.0):
    vgrad(d, sky1, sky2)
    d.rectangle([0,860,960,1200], fill=ground)
    for i, (x, w, h) in enumerate(((90,150,230),(250,130,300),(390,180,250),(580,140,330),(730,150,220))):
        d.rectangle([x, 860-h, x+w, 860], fill=house, outline=(90,60,45), width=5)
        for k in range(x+25, x+w-35, 55):
            d.pieslice([k, 885-h, k+32, 925-h], 180, 360, fill=lit); d.rectangle([k, 905-h, k+32, 950-h], fill=lit)
    for x in (50, 910):
        d.line([(x, 870), (x+10, 520)], fill=(120,85,50), width=22)
        for k in range(6):
            a = -math.pi/2 + (k-2.5)*.55
            if k/6 < leaves: d.line([(x+10, 520), (x+10+95*math.cos(a), 520+95*math.sin(a)+45)], fill=palm, width=20)

def sack(d, x, y, col):
    d.ellipse([x-34, y-30, x+34, y+38], fill=col); d.polygon([(x-14,y-22),(x+14,y-22),(x+22,y-52),(x-22,y-52)], fill=col)

def b_rich(d, u, D):
    city(d, (110,185,240), (250,225,170), (190,150,95), (225,195,145), (255,225,120), (60,130,60))
    glow(d, 800, 200, 140, (255,240,170), 30); d.ellipse([750,150,850,250], fill=(255,230,110))
    for i in range(10):
        s = (u*.3 + i/10) % 1
        x = (-60 + 500*s) if i % 2 else (1020 - 500*s)
        y = 940 + (i*37) % 150
        sack(d, x, y, [(200,150,70),(160,90,60),(90,140,70)][i % 3])
        d.ellipse([x-30,y+30,x-4,y+56], fill=(70,45,30)); d.ellipse([x+4,y+30,x+30,y+56], fill=(70,45,30))
    lab(d, 480, 130, 'آمِنَةٌ مُطْمَئِنَّةٌ', G_, 66)
    if u > D*.55: lab(d, 480, 270, 'رِزْقٌ مِنْ كُلِّ مَكَانٍ', W_, 54)

def b_kufr(d, u, D):
    city(d, (170,140,160), (240,170,120), (160,125,90), (205,170,130), (255,200,100), (80,120,60))
    for i in range(14):
        s = (u*.55 + i/14) % 1
        x = 130 + (i*173) % 700; y = 470 + 620*s*s
        d.ellipse([x-30,y-18,x+30,y+18], fill=(215,160,80), outline=(120,75,35), width=4)
    lab(d, 480, 130, 'كَفَرَتْ بِأَنْعُمِ اللَّهِ', R_, 64)
    if u > D*.55: lab(d, 480, 270, 'أَشَرٌ.. وَإِسْرَافٌ.. وَنِسْيَانٌ', W_, 48)

def b_hunger(d, u, D):
    q = ease(u/(D*.6))
    city(d, (150,135,120), (190,160,125), (150,120,90), (165,140,110), (70,55,45), (130,100,55), leaves=1-q*.85)
    for i in range(16):
        x = 40 + (i*61) % 900; y = 900 + (i*53) % 250
        d.line([(x,y),(x+38,y+22),(x+22,y+55)], fill=(90,65,45), width=5)
    d.pieslice([360,930,600,1080], 0, 180, fill=(120,85,60)); d.ellipse([360,985,600,1025], fill=(60,45,35))
    lab(d, 480, 130, 'الْجُوعُ', G_, 80)

def b_fear(d, u, D):
    city(d, (8,8,18), (35,20,35), (25,18,22), (48,36,48), (30,22,30), (30,35,30), leaves=.3)
    for i in range(7):
        x = 90 + (i*137) % 780; y = 340 + (i*89) % 280
        if math.sin(u*2.2 + i*1.7) > -.3:
            for dx in (-22, 22): d.ellipse([x+dx-12,y-8,x+dx+12,y+8], fill=(255,80,60))
    k = int(3*math.sin(u*25))
    man(d, 480+k, 1060, 1.2, (150,130,120))
    lab(d, 480, 130, 'وَالْخَوْفُ', R_, 80)

def b_cloak(d, u, D):
    city(d, (60,60,80), (100,80,90), (90,70,60), (140,115,95), (80,65,50), (90,90,55), leaves=.4)
    q = ease(u/(D*.65))
    edge = -100 + 1150*q
    pts = [(-20,-20), (980,-20)] + [(980-i*100, edge + 40*math.sin(i*1.3+u*2)) for i in range(11)]
    d.polygon(pts, fill=(20,8,28, 215))
    lab(d, 480, 130, 'لِبَاسَ الْجُوعِ وَالْخَوْفِ', G_, 58)
    if u > D*.6: lab(d, 480, 1045, 'أَحَاطَ بِهِمْ كَالثَّوْبِ', W_, 54)

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.85*i/len(L): T(d, (480, top + i*step), l, 52, c)

def b_v(d, u, D):
    verse_(d, u, D, [('﴿وَضَرَبَ اللَّهُ مَثَلًا قَرْيَةً', W_), ('كَانَتْ آمِنَةً مُّطْمَئِنَّةً', G_), ('يَأْتِيهَا رِزْقُهَا رَغَدًا مِّن كُلِّ مَكَانٍ', G_), ('فَكَفَرَتْ بِأَنْعُمِ اللَّهِ', R_),
        ('فَأَذَاقَهَا اللَّهُ لِبَاسَ الْجُوعِ وَالْخَوْفِ', R_), ('بِمَا كَانُوا يَصْنَعُونَ﴾', W_)], 230, 150)

def b_shukr(d, u, D):
    vgrad(d, (20,70,60), (120,150,90))
    glow(d, 480, 700, 350, (255,230,140), 28)
    for i in range(7):
        h = (90 + 55*i) * ease((u - i*.35)/1.4)
        x = 170 + i*105
        d.line([(x,980),(x,980-h)], fill=(70,140,60), width=14)
        for s in (-1,1): d.ellipse([x+s*4-28+s*24, 980-h-20, x+s*4+28+s*24, 980-h+14], fill=(110,180,75))
        d.ellipse([x-18,980-h-52,x+18,980-h-16], fill=(255,215,90))
    T(d, (480,170), '﴿لَئِن شَكَرْتُمْ', 64, W_, stroke_width=3, stroke_fill=(20,30,30))
    T(d, (480,300), 'لَأَزِيدَنَّكُمْ﴾', 68, G_, stroke_width=3, stroke_fill=(20,30,30))

def b_how(d, u, D):
    night(d, u)
    for i, (t, c) in enumerate((('بِالْقَلْبِ: اعْتِرَافٌ', R_), ('بِاللِّسَانِ: حَمْدٌ', G_), ('بِالْعَمَلِ: طَاعَةٌ', (170,240,170)))):
        p = ease((u - D*.25*i)*2)
        if p <= 0: continue
        y = 300 + i*250
        d.rounded_rectangle([110 - (1-p)*900, y-85, 850 - (1-p)*900, y+85], 30, fill=(20,30,60,230), outline=(255,207,58), width=6)
        T(d, (480 - (1-p)*900, y), t, 58, c)

def b_dua(d, u, D):
    g = ease(u/(D*.7))
    mix = lambda a, b: tuple(int(p+(q-p)*g) for p, q in zip(a, b))
    vgrad(d, mix((8,10,26), (90,140,210)), mix((25,22,45), (255,220,165)))
    glow(d, 480, 900 - 200*g, 260, (255,240,180), 30); d.ellipse([350, 770 - 200*g, 610, 1030 - 200*g], fill=(255,230,130))
    d.rectangle([0, 960, 960, 1200], fill=(40,60,70))
    man(d, 480, 1030, 1.3, (25,20,30))
    for i, (t, c) in enumerate((('«اللَّهُمَّ إِنِّي أَعُوذُ بِكَ', W_), ('مِنْ زَوَالِ نِعْمَتِكَ،', G_), ('وَتَحَوُّلِ عَافِيَتِكَ»', G_))):
        T(d, (480, 160 + i*120), t, 56, c, stroke_width=3, stroke_fill=(20,20,40))

SC = dict(blank=b_blank, rich=b_rich, v=b_v, kufr=b_kufr, hunger=b_hunger, fear=b_fear, cloak=b_cloak, shukr=b_shukr, how=b_how, dua=b_dua)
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
    if key in ('rich', 'shukr'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'how':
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
