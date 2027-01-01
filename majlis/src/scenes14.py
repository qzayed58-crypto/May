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

def b_idol(d, u, D):
    temple(d, u); idol(d, u); plate(d); crowd(d, u)
    k = 1 - ease(u/(D*.45))
    if k > 0: d.rectangle([0, 0, 960, 1200], fill=(0,0,0,int(255*k)))

def b_fly(d, u, D):
    temple(d, u); idol(d, u); crowd(d, u)
    p = u/max(D, .1)
    plate(d, p > .66)
    path = [(0, (-120, 260)), (.22, (480, 335)), (.42, (480, 335)), (.56, (690, 885)), (.68, (690, 885)), (1.0, (800, 250))]
    for (t0, a), (t1, b) in zip(path, path[1:]):
        if t0 <= p <= t1 or (t1 == 1.0 and p > 1):
            q = ease((p-t0)/(t1-t0)); x = a[0]+(b[0]-a[0])*q; y = a[1]+(b[1]-a[1])*q
            break
    moving = not (.22 < p < .42 or .56 < p < .68)
    if moving: y += 25*math.sin(u*11)
    if p > .68:
        d.ellipse([x+25, y+55, x+85, y+105], fill=(200,60,50))
    fly_(d, x, y, 1.45, u if moving else 0)
    if p > .72: lab(d, 340, 1060, 'سَلَبَهُ .. وَطَارَ!', (255,215,90), 60)

def b_verse14(d, u, D):
    vgrad(d, (10,18,40), (45,40,70)); stars(d, u, 30, 250)
    L = [('﴿يَا أَيُّهَا النَّاسُ ضُرِبَ مَثَلٌ', (255,255,255), 0), ('فَاسْتَمِعُوا لَهُ', (255,215,90), .1),
         ('لَن يَخْلُقُوا ذُبَابًا', (255,170,140), .24), ('وَلَوِ اجْتَمَعُوا لَهُ', (255,255,255), .34),
         ('وَإِن يَسْلُبْهُمُ الذُّبَابُ شَيْئًا', (255,255,255), .55), ('لَّا يَسْتَنقِذُوهُ مِنْهُ', (255,170,140), .66),
         ('ضَعُفَ الطَّالِبُ وَالْمَطْلُوبُ﴾', (255,215,90), .82)]
    for i, (l, c, f) in enumerate(L):
        if u > D*f: T(d, (480, 130 + i*125), l, 58, c)
    fly_(d, 480 + 280*math.sin(u*1.2), 1060 + 40*math.sin(u*2.6), .9, u)

def b_create(d, u, D):
    vgrad(d, (20,40,60), (60,95,110))
    d.rectangle([0, 900, 960, 1200], fill=(70,75,85))
    for i, x in enumerate((110, 850)):
        man(d, x, 1000, 1.25, (240,240,245))
        d.line([(x, 790), (480 + (x-480)*.45, 700 + 20*math.sin(u*4+i))], fill=(180,190,200), width=14)
    for x, y, r, sp in ((200,260,80,1), (330,340,55,-1.6), (740,270,70,1.3)):
        for k in range(10):
            a = k*math.pi/5 + u*sp
            d.line([(x, y), (x+(r+22)*math.cos(a), y+(r+22)*math.sin(a))], fill=(170,180,195), width=24)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(170,180,195)); d.ellipse([x-r*.35, y-r*.35, x+r*.35, y+r*.35], fill=(40,60,80))
    fly_(d, 480, 640, 1.6, 0)
    if (u % 1.6) > .8:
        d.line([(400, 560), (560, 720)], fill=(235,70,60), width=26); d.line([(560, 560), (400, 720)], fill=(235,70,60), width=26)
    lab(d, 480, 1110, 'جَمَادٌ لَا حَيَاةَ فِيهِ!', (255,215,90), 58)

def b_atom(d, u, D):
    vgrad(d, (8,6,30), (35,20,65)); stars(d, u, 50, 1100)
    for k in range(3):
        a0 = k*math.pi/3
        pts = [(480+260*math.cos(t)*math.cos(a0)-85*math.sin(t)*math.sin(a0), 430+260*math.cos(t)*math.sin(a0)+85*math.sin(t)*math.cos(a0)) for t in [i*math.pi/30 for i in range(61)]]
        d.line(pts, fill=(120,190,255,200), width=5)
        x, y = pts[int((u*22 + k*20) % 60)]
        glow(d, x, y, 40, (150,220,255), 30); d.ellipse([x-13, y-13, x+13, y+13], fill=(220,245,255))
    glow(d, 480, 430, 100, (255,200,90), 30); d.ellipse([440, 390, 520, 470], fill=(255,205,70))
    lab(d, 480, 850, '«فَلْيَخْلُقُوا ذَرَّةً', (255,255,255), 62)
    if u > D*.45: lab(d, 480, 990, 'أَوْ لِيَخْلُقُوا حَبَّةً»', (255,215,90), 62)

def b_suck(d, u, D):
    vgrad(d, (150,200,215), (230,240,230))
    d.ellipse([120, 850, 840, 1080], fill=(225,225,232), outline=(130,130,145), width=8)
    q = ease((u - D*.55)/(D*.35))
    r = 150*(1 - .75*q)
    d.ellipse([480-r*1.3, 930-r*.7, 480+r*1.3, 930+r*.6], fill=(235,165,40))
    fly_(d, 330, 640, 3.0, u*.3)
    d.line([(520, 650), (545, 760), (520, 900)], fill=(45,45,55), width=30, joint='curve')
    for i in range(6):
        p = (u*.8 + i/6) % 1
        if u < D*.55: y = 700 + 210*p; x = 520 + 8*math.sin(i)
        else: y = 910 - 260*p; x = 530 + 8*math.sin(i)
        d.ellipse([x-11, y-14, x+11, y+14], fill=(120,190,80) if u < D*.55 else (245,180,50))
    lab(d, 480, 150, 'يُذِيبُهُ' if u < D*.55 else 'ثُمَّ يَمْتَصُّهُ', (255,230,150), 66)

def b_seek(d, u, D):
    vgrad(d, (45,20,45), (100,60,60))
    s = .55
    for k, (t, y) in enumerate((('الصَّنَمُ', 330), ('الْعَابِدُ', 800))):
        if k and u < D*.45: continue
        if k == 0:
            d.rounded_rectangle([640, 260, 820, 450], 40, fill=GD, outline=ED, width=8); d.rounded_rectangle([665, 150, 795, 280], 50, fill=GD, outline=ED, width=8)
            for sd in (-1, 1): d.ellipse([730+sd*30-12, 195, 730+sd*30+12, 215], fill=(40,25,20))
        else:
            man(d, 730, 920, 1.2, (20,15,25))
        fly_(d, 230 + 20*math.sin(u*3+k), y + 15*math.sin(u*5), 1.1, u)
        arrow(d, (590, y), (350, y), ease((u - D*.45*k)*1.5), (255,215,90), 14)
        lab(d, 730, y+180, 'الطَّالِبُ', (255,230,150), 46); lab(d, 230, y+180, 'الْمَطْلُوبُ', (170,220,255), 46)
    if u > D*.9: lab(d, 480, 100, 'كِلَاهُمَا ضَعِيفٌ', (255,170,140), 60)

def b_qadr(d, u, D):
    vgrad(d, (6,10,40), (60,80,140)); stars(d, u, 70, 800)
    for x, h in ((150, 420), (480, 560), (820, 380)):
        d.polygon([(x-300, 1200), (x, 1200-h), (x+300, 1200)], fill=(40,45,70)); d.polygon([(x-60, 1200-h+84), (x, 1200-h), (x+60, 1200-h+84)], fill=(230,235,245))
    for i in range(14):
        a = i*math.pi/7 + u*.12
        d.line([(480+110*math.cos(a), 420+110*math.sin(a)), (480+420*math.cos(a), 420+420*math.sin(a))], fill=(255,230,150,60), width=16)
    T(d, (480, 260), '﴿مَا قَدَرُوا اللَّهَ حَقَّ قَدْرِهِ', 58, (255,255,255))
    if u > D*.45: T(d, (480, 420), 'إِنَّ اللَّهَ لَقَوِيٌّ عَزِيزٌ﴾', 66, (255,215,90))

def b_ask_(d, u, D):
    night(d, u)
    d.ellipse([360, 960, 600, 1060], fill=(20,30,30))
    man(d, 480, 1020, 1.5, (20,18,30))
    for i in range(18):
        p = (u*.28 + i/18) % 1
        sparkle(d, 480 + 110*math.sin(i*2.1 + u)*(1-p), 640 - 450*p, 14*(1-p)+4, (255,230,140))
    T(d, (480, 260), '«إِذَا سَأَلْتَ فَاسْأَلِ اللَّهَ،', 60, (255,255,255))
    if u > D*.45: T(d, (480, 390), 'وَإِذَا اسْتَعَنْتَ فَاسْتَعِنْ بِاللَّهِ»', 54, (255,215,90))

SC = dict(blank=b_blank, idol=b_idol, fly=b_fly, verse=b_verse14, create=b_create, atom=b_atom, suck=b_suck, seek=b_seek, qadr=b_qadr, ask=b_ask_)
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
    if key in ('qadr', 'ask'):
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'verse':
        fly_(d, 540 + 440*math.sin(t*.9), 390 + 60*math.sin(t*2.3), .6, t)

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
