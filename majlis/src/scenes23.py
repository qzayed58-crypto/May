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

def room(d):
    vgrad(d, (34,28,52), (78,52,60))
    d.rectangle([0,930,960,1200], fill=(62,42,36))

def person_(d, x, y, s, col):
    d.ellipse([x-55*s, y-330*s, x+55*s, y-220*s], fill=col)
    d.rounded_rectangle([x-80*s, y-205*s, x+80*s, y], int(60*s), fill=col)

def b_whisper(d, u, D):
    room(d)
    q = ease((u - D*.3)/(D*.6))
    person_(d, 700, 930, 1.3, (120,140,175))
    for i in range(14):
        a = ease((u - D*.3 - i*.18)/1.6)
        if a <= 0: continue
        x0, y0 = 650 + (i*47)%110, 560 + (i*71)%330
        d.rectangle([x0-22, y0-22, x0+22, y0+22], fill=(62,42,62, 255))
        d.rectangle([x0-22-190*a, y0-22+a*a*330, x0+22-190*a, y0+22+a*a*330], fill=(120,140,175, int(230*(1-a*.7))))
    for x, c in ((140,(190,120,80)), (330,(90,140,110))):
        person_(d, x + 10*math.sin(u*3+x), 930, 1.0, c)
    for i, t in enumerate(('فُلَانٌ..', 'هَلْ سَمِعْتَ؟', 'وَاللَّهِ إِنَّهُ..')):
        p = ease((u - D*.18*i - .3)*2.5)
        if p > 0: lab(d, 250 + (i%2)*60, 200 + i*120, t, W_, int(54*p)+2)

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.85*i/len(L): T(d, (480, top + i*step), l, 54, c)

def b_v1(d, u, D):
    verse_(d, u, D, [('﴿يَا أَيُّهَا الَّذِينَ آمَنُوا', W_), ('اجْتَنِبُوا كَثِيرًا مِّنَ الظَّنِّ', G_), ('إِنَّ بَعْضَ الظَّنِّ إِثْمٌ', R_), ('وَلَا تَجَسَّسُوا', G_), ('وَلَا يَغْتَب بَّعْضُكُم بَعْضًا', R_)], 240, 170)
def b_v2(d, u, D):
    verse_(d, u, D, [('أَيُحِبُّ أَحَدُكُمْ', W_), ('أَن يَأْكُلَ لَحْمَ أَخِيهِ مَيْتًا', R_), ('فَكَرِهْتُمُوهُ', B_), ('وَاتَّقُوا اللَّهَ', G_), ('إِنَّ اللَّهَ تَوَّابٌ رَّحِيمٌ﴾', G_)], 240, 170)

def b_zann(d, u, D):
    vgrad(d, (30,30,60), (70,70,100))
    person_(d, 480, 1000, 1.25, (120,140,175))
    for x, y, r in ((370,330,110),(480,290,140),(600,340,110),(480,390,120)):
        d.ellipse([x-r,y-r,x+r,y+r], fill=(225,225,240))
    d.ellipse([500,500,545,545], fill=(225,225,240)); d.ellipse([520,560,545,585], fill=(225,225,240))
    T(d, (480,330), '؟', int(150+20*math.sin(u*4)), (90,70,130))
    lab(d, 480, 130, 'ظَنٌّ بِلَا دَلِيلٍ', G_, 62)
    if u > D*.55: lab(d, 480, 1045, 'اِلْتَمِسْ لِأَخِيكَ عُذْرًا', (170,240,170), 54)

def b_spy(d, u, D):
    vgrad(d, (16,12,20), (40,26,26))
    d.rectangle([150,200,810,1000], fill=(120,80,50), outline=(80,50,30), width=20)
    glow(d, 480, 600, 230, (255,220,120), 26)
    d.ellipse([420,500,540,620], fill=(255,230,150)); d.polygon([(450,580),(510,580),(545,740),(415,740)], fill=(255,230,150))
    x = 480 + 26*math.sin(u*2.2)
    d.ellipse([x-34,540,x+34,580], fill=(255,255,255)); d.ellipse([x-14,546,x+14,574], fill=(30,20,15))
    lab(d, 480, 130, 'وَلَا تَجَسَّسُوا', R_, 66)
    if u > D*.5: lab(d, 480, 1045, 'لَا تَبْحَثْ عَنِ الْعَوْرَاتِ', W_, 52)

def b_define(d, u, D):
    vgrad(d, (10,30,35), (25,60,60)); stars(d, u, 20, 250)
    lab(d, 480, 130, 'مَا الْغِيبَةُ؟', G_, 68)
    T(d, (480,420), '«ذِكْرُكَ أَخَاكَ', 72, W_)
    if u > D*.3: T(d, (480,570), 'بِمَا يَكْرَهُ»', 72, R_)
    if u > D*.6:
        lab(d, 480, 820, 'وَإِنْ كَانَ فِيهِ مَا تَقُولُ', B_, 54)
        lab(d, 480, 960, 'وَإِنْ لَمْ يَكُنْ: فَهُوَ بُهْتَانٌ', R_, 54)

def b_absent(d, u, D):
    room(d)
    q = ease(u/(D*.8))
    person_(d, 480, 930, 1.5, (120,140,175, int(235 - 170*q)))
    lab(d, 480, 130, 'غَائِبٌ لَا يَسْمَعُ', W_, 62)
    if u > D*.35: lab(d, 480, 260, 'وَلَا يَدْفَعُ عَنْ نَفْسِهِ', R_, 56)
    if u > D*.65: lab(d, 480, 1045, 'كَالْمَيِّتِ', G_, 62)

def b_shield(d, u, D):
    room(d)
    person_(d, 730, 930, 1.15, (120,140,175))
    p = ease(u/(D*.4))
    cx = 440
    d.polygon([(cx-140,480),(cx+140,480),(cx+125,720),(cx,880),(cx-125,720)], fill=(60,130,100), outline=(255,215,90))
    T(d, (cx,640), 'دِفَاعٌ', 66, W_)
    for i, t in enumerate(('فُلَانٌ..', 'يَقُولُونَ..', 'سَمِعْتُ..')):
        s = (u*.45 + i/3) % 1
        x = -60 + 340*min(s*1.5,1) ; y = 480 + i*150 - 180*max(0, s-.67)*3
        lab(d, x, y, t, R_, 42)
    lab(d, 480, 130, 'رُدَّ عَنْ عِرْضِ أَخِيكَ', (170,240,170), 56)

def b_repent(d, u, D):
    g = ease(u/(D*.7))
    mix = lambda a, b: tuple(int(p+(q-p)*g) for p, q in zip(a, b))
    vgrad(d, mix((8,10,26), (90,140,210)), mix((25,22,45), (255,220,165)))
    glow(d, 480, 900 - 200*g, 260, (255,240,180), 30); d.ellipse([350, 770 - 200*g, 610, 1030 - 200*g], fill=(255,230,130))
    d.rectangle([0, 960, 960, 1200], fill=(40,60,70))
    man(d, 480, 1030, 1.3, (25,20,30))
    for i, (t, c) in enumerate((('تُبْ إِلَى اللَّهِ', W_), ('وَادْعُ لَهُ', G_), ('وَاذْكُرْهُ بِخَيْرٍ', (170,240,170)))):
        if u > D*.22*i: lab(d, 480, 150 + i*125, t, c, 56)

SC = dict(blank=b_blank, whisper=b_whisper, v1=b_v1, zann=b_zann, spy=b_spy, define=b_define, v2=b_v2, absent=b_absent, shield=b_shield, repent=b_repent)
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
    if key in ('whisper', 'shield'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'repent':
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
