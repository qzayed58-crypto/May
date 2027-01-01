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

def wave(d, u, y, amp, col, spd, ph=0):
    pts = [(x, y + amp*math.sin(x/95 + u*spd + ph) + amp*.35*math.sin(x/37 - u*spd*1.7)) for x in range(0, 981, 20)]
    d.polygon([(0, 1200)] + pts + [(960, 1200)], fill=col)

def cloudsD(d, u, a=1.0, y=170):
    for x0 in (60, 330, 620, 890):
        for dx, dy, r in ((-110,20,100), (0,-30,135), (115,25,95)):
            X = x0+dx+22*math.sin(u*.6+x0); d.ellipse([X-r, y+dy-r, X+r, y+dy+r], fill=(34,36,52, int(255*a)))

def boatman(d, x, y, col=(235,190,60)):
    man(d, x, y, .8, col)
    d.polygon([(x-90, y-10), (x+90, y-10), (x+55, y+45), (x-55, y+45)], fill=(120,75,40))

def b_sea(d, u, D):
    dk = ease(u/(D*.8))
    mix = lambda a, b: tuple(int(p+(q-p)*dk) for p, q in zip(a, b))
    vgrad(d, mix((110,180,235), (8,10,22)), mix((230,235,240), (30,35,55)))
    cloudsD(d, u, ease((u - D*.45)/(D*.35)))
    y = 640 + 60*math.sin(u*2)*dk
    wave(d, u, 690, 25+75*dk, mix((40,130,190), (14,40,70)), 2.2)
    boatman(d, 480, y + 30*math.sin(u*3))
    wave(d, u, 800, 30+90*dk, mix((30,105,165), (8,26,50)), 2.8, 2)
    if u > D*.7: lab(d, 480, 1045, 'مَوْجٌ فَوْقَ مَوْجٍ!', (170,215,255), 62)

def b_sink(d, u, D):
    q = ease(u/(D*.7))
    dark = ease(u/(D*.8))
    vgrad(d, tuple(int(a*(1-dark)) for a in (20,70,110)), tuple(int(a*(1-.9*dark)) for a in (8,30,55)))
    wave(d, u, 170 - 90*q, 30, (25,85,135, 150), 2.5)
    y = 380 + 420*q
    c = int(235 - 215*dark)
    man(d, 480 + 25*math.sin(u*1.5), y + 200, 1.2, (c, int(c*.8), int(c*.3)))
    for i in range(12):
        p = (u*.3 + i/12) % 1
        x = 430 + (i*37) % 110; by = y - 100 - 500*p
        if by > 40: d.ellipse([x-9, by-9, x+9, by+9], outline=(190,225,255, int(200*(1-dark*.6))), width=3)
    if u > D*.55: lab(d, 480, 130, 'أَيْنَ يَدِي؟!', (200,215,235), 68)

def b_verse(d, u, D):
    vgrad(d, (6,12,30), (10,35,60)); stars(d, u, 12, 150)
    wave(d, u, 1100, 30, (8,26,50), 2)
    L = [('﴿أَوْ كَظُلُمَاتٍ فِي بَحْرٍ لُّجِّيٍّ', (255,255,255), 0), ('يَغْشَاهُ مَوْجٌ مِّن فَوْقِهِ مَوْجٌ', (170,215,255), .16),
         ('مِّن فَوْقِهِ سَحَابٌ', (255,255,255), .3), ('ظُلُمَاتٌ بَعْضُهَا فَوْقَ بَعْضٍ', (255,170,140), .42),
         ('إِذَا أَخْرَجَ يَدَهُ لَمْ يَكَدْ يَرَاهَا', (255,255,255), .56), ('وَمَن لَّمْ يَجْعَلِ اللَّهُ لَهُ نُورًا', (255,215,90), .74), ('فَمَا لَهُ مِن نُّورٍ﴾', (255,215,90), .86)]
    for i, (l, c, f) in enumerate(L):
        if u > D*f: T(d, (480, 140 + i*130), l, 52, c)

def b_layers(d, u, D):
    vgrad(d, (20,25,45), (2,3,10))
    for i, (t, col, y) in enumerate((('سَحَابٌ', (70,74,100), 260), ('مَوْجٌ', (30,85,130), 500), ('مِنْ تَحْتِهِ مَوْجٌ', (18,55,95), 740), ('بَحْرٌ عَمِيقٌ', (6,20,42), 980))):
        p = ease((u - D*.18*i)*2)
        if p <= 0: continue
        d.rounded_rectangle([60 - (1-p)*1000, y-105, 900 - (1-p)*1000, y+105], 40, fill=col)
        T(d, (480 - (1-p)*1000, y), t, 62, (255,255,255))
    lab(d, 480, 100, 'لُجِّيٌّ: عَمِيقٌ', (170,215,255), 50)

def b_heart(d, u, D):
    vgrad(d, (30,15,40), (70,35,60))
    heart(d, 480, 620, 270, (175,60,70))
    for i, (t, y) in enumerate((('الشِّرْكُ', 330), ('الْجَهْلُ', 540), ('الضَّلَالُ', 750))):
        p = ease((u - D*(.15+.22*i))*1.8)
        if p <= 0: continue
        d.ellipse([140, y-10, 820, y+230], fill=(8,6,16, int(110*p)))
        lab(d, 480, y+100 - (1-p)*60, t, (255,190,170), 58)
    lab(d, 480, 110, 'ظُلُمَاتُ الْقَلْبِ', (255,215,90), 58)

def b_five(d, u, D):
    vgrad(d, (10,18,35), (30,45,70))
    lab(d, 480, 110, 'خَمْسٌ مِنَ الظُّلَمِ', (255,215,90), 58)
    for i, t in enumerate(('كَلَامُهُ', 'عَمَلُهُ', 'مَدْخَلُهُ', 'مَخْرَجُهُ', 'مَصِيرُهُ')):
        p = ease((u - D*.14*i)*2)
        if p > 0: lab(d, 480 - (1-p)*900, 290 + i*168, t + ' ظُلْمَةٌ', (220,230,250), 54)

def b_hand(d, u, D):
    vgrad(d, (3,4,8), (10,12,22))
    a = int(150*(1 - ease(u/(D*.6))) + 14)
    col = (200,160,60, a)
    d.rounded_rectangle([390, 640, 590, 900], 80, fill=col)
    for i in range(4): d.rounded_rectangle([393 + i*50, 440 + abs(i-1)*25, 437 + i*50, 700], 22, fill=col)
    d.line([(400, 740), (310, 620)], fill=col, width=54)
    d.line([(490, 880), (490, 1200)], fill=col, width=140)
    lab(d, 480, 160, '﴿لَمْ يَكَدْ يَرَاهَا﴾', (255,230,150), 62)
    if u > D*.5: lab(d, 480, 320, 'لَا يَقْرُبُ مِنْ رُؤْيَتِهَا', (170,215,255), 54)

def lantern(d, x, y, s):
    glow(d, x, y, 180*s, (255,210,100), 34)
    d.rounded_rectangle([x-50*s, y-70*s, x+50*s, y+70*s], int(30*s), fill=(255,230,150), outline=(150,100,30), width=8)
    d.arc([x-40*s, y-130*s, x+40*s, y-55*s], 180, 360, fill=(150,100,30), width=10)

def b_quran(d, u, D):
    night(d, u)
    lantern(d, 480, 650, 1.4 + .05*math.sin(u*4))
    T(d, (480, 190), '﴿قَدْ جَاءَكُم مِّنَ اللَّهِ نُورٌ', 58, (255,255,255))
    T(d, (480, 310), 'وَكِتَابٌ مُّبِينٌ﴾', 62, (255,215,90))
    if u > D*.55: lab(d, 480, 990, 'اقْرَأْ وَتَدَبَّرْ', (170,240,170), 56)

def b_salah(d, u, D):
    vgrad(d, (8,12,35), (40,45,80)); stars(d, u, 40, 500)
    d.rectangle([0, 960, 960, 1200], fill=(30,35,48))
    mosq(d, 270, 960, 1.0, u) if False else None
    d.rectangle([90, 660, 400, 960], fill=(200,180,145))
    d.pieslice([130, 540, 360, 780], 180, 360, fill=(60,140,120))
    d.rectangle([420, 430, 480, 960], fill=(200,180,145)); d.polygon([(410, 430), (450, 340), (490, 430)], fill=(60,140,120))
    d.pieslice([200, 780, 290, 880], 180, 360, fill=(255,220,120)); d.rectangle([200, 830, 290, 960], fill=(255,220,120))
    q = ease(u/(D*.9))
    lantern(d, 830 - 420*q, 760, .35)
    man(d, 860 - 420*q, 1030, 1.1, (20,18,30), walk=u if q < 1 else 0)
    lab(d, 480, 130, '«وَالصَّلَاةُ نُورٌ»', (255,230,150), 62)
    if u > D*.5: lab(d, 480, 260, 'رَوَاهُ مُسْلِمٌ', (200,215,240), 40)

def b_ask_(d, u, D):
    g = ease(u/(D*.7))
    mix = lambda a, b: tuple(int(p+(q-p)*g) for p, q in zip(a, b))
    vgrad(d, mix((6,8,22), (110,160,220)), mix((20,18,40), (255,225,170)))
    glow(d, 480, 900 - 200*g, 260, (255,240,180), 30); d.ellipse([350, 770 - 200*g, 610, 1030 - 200*g], fill=(255,230,130))
    d.rectangle([0, 960, 960, 1200], fill=(40,60,70))
    man(d, 480, 1030, 1.3, (25,20,30))
    T(d, (480, 200), '«اللَّهُمَّ اجْعَلْ فِي قَلْبِي نُورًا»', 56, (255,255,255), stroke_width=3, stroke_fill=(20,20,40))
    if u > D*.5: lab(d, 480, 340, 'مُتَّفَقٌ عَلَيْهِ', (255,230,150), 40)

SC = dict(blank=b_blank, sea=b_sea, sink=b_sink, verse=b_verse, layers=b_layers, heart=b_heart, five=b_five, hand=b_hand, quran=b_quran, salah=b_salah, ask=b_ask_)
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
    if key in ('sea', 'layers'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.line([(x, y), (x-7, y+36)], fill=(130,185,245,150), width=4)
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'quran':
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
