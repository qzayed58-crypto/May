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

def hot(d, u):
    vgrad(d, (240,170,90), (255,225,160))
    glow(d, 760, 230, 190, (255,245,200), 32); d.ellipse([695,165,825,295], fill=(255,240,170))
    d.ellipse([-200,790,620,1180], fill=(200,140,80)); d.rectangle([0,920,960,1200], fill=(170,115,70))

def dog(d, x, y, u, run=False, s=1.0, col=(150,100,55)):
    dk = (100,65,38)
    pant = math.sin(u*13)
    bob = 9*math.sin(u*14) if run else 3*pant
    P = lambda a, b: (x+a*s, y+b*s)
    for i, lx in enumerate((-120,-70,60,110)):
        if run:
            sw = 55*math.sin(u*14 + (i%2)*math.pi)
            d.line([P(lx, 20+bob), P(lx+sw, 150)], fill=dk, width=int(30*s))
        else:
            d.line([P(lx, 20), P(lx+(30 if i>1 else -10), 150)], fill=dk, width=int(30*s))
    d.ellipse([*P(-165,-65+bob), *P(145,70+bob)], fill=col)
    d.line([P(-150,-20+bob), P(-230,-90+bob+12*math.sin(u*7))], fill=dk, width=int(22*s))
    d.line([P(100,-10+bob), P(160,-90+bob)], fill=col, width=int(80*s))
    d.ellipse([*P(105,-170+bob), *P(235,-55+bob)], fill=col)
    d.ellipse([*P(190,-125+bob), *P(290,-60+bob)], fill=(195,150,100))
    d.ellipse([*P(268,-118+bob), *P(296,-92+bob)], fill=(40,25,20))
    d.polygon([P(120,-150+bob), P(95,-60+bob), P(160,-125+bob)], fill=dk)
    d.ellipse([*P(175,-140+bob), *P(197,-118+bob)], fill=(30,20,15))
    L = 62 + 26*pant
    d.rounded_rectangle([*P(225,-68+bob), *P(262,-68+bob+L)], int(17*s), fill=(225,90,105))
    d.line([P(244,-55+bob), P(244,-75+bob+L)], fill=(180,60,75), width=int(4*s))
    for i in range(4):
        p = (u*1.3 + i/4) % 1
        xx, yy = P(244 + 14*math.sin(i*2), -40+bob+L + 100*p)
        d.ellipse([xx-6, yy-9, xx+6, yy+9], fill=(170,215,255, int(230*(1-p))))

def b_dog(d, u, D):
    hot(d, u)
    dog(d, 420, 800, u, run=u < D*.5 if D else False, s=1.25)
    lab(d, 480, 140, 'يَلْهَثُ.. وَيَلْهَثُ!', (255,230,150), 66)

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.85*i/len(L): T(d, (480, top + i*step), l, 54, c)

W_, G_, B_, R_ = (255,255,255), (255,215,90), (170,215,255), (255,170,140)
def b_v1(d, u, D):
    verse_(d, u, D, [('﴿وَاتْلُ عَلَيْهِمْ نَبَأَ الَّذِي', W_), ('آتَيْنَاهُ آيَاتِنَا', G_), ('فَانسَلَخَ مِنْهَا', R_), ('فَأَتْبَعَهُ الشَّيْطَانُ', B_), ('فَكَانَ مِنَ الْغَاوِينَ﴾', W_)], 260, 165)
def b_v2(d, u, D):
    verse_(d, u, D, [('﴿وَلَوْ شِئْنَا لَرَفَعْنَاهُ بِهَا', G_), ('وَلَٰكِنَّهُ أَخْلَدَ إِلَى الْأَرْضِ', R_), ('وَاتَّبَعَ هَوَاهُ﴾', R_)], 360, 190)
def b_v3(d, u, D):
    verse_(d, u, D, [('﴿فَمَثَلُهُ كَمَثَلِ الْكَلْبِ', G_), ('إِن تَحْمِلْ عَلَيْهِ يَلْهَثْ', W_), ('أَوْ تَتْرُكْهُ يَلْهَث﴾', B_)], 360, 190)

def b_salakh(d, u, D):
    vgrad(d, (14,12,32), (48,34,52))
    q = ease((u - D*.2)/(D*.55))
    glow(d, 480, 620, 330*(1-q)+20, (255,225,130), 28)
    man(d, 480, 930, 2.0, (int(235-140*q), int(190-110*q), int(60+20*q)))
    cx, cy = 480 - 300*q, 500 + 400*q
    d.polygon([(cx-60,cy), (cx+60,cy), (cx+130,cy+330-200*q), (cx-130,cy+330-200*q)], fill=(255,230,140, int(190*(1-.6*q))))
    lab(d, 480, 130, 'اِنْسَلَخَ مِنْهَا', G_, 66)
    if u > D*.6: lab(d, 480, 1040, 'خَرَجَ مِنَ الْعَمَلِ بِهَا', B_, 54)

def b_earth(d, u, D):
    vgrad(d, (60,120,200), (210,225,235))
    q = ease(u/(D*.8))
    for x in (640, 770): d.line([(x,200), (x,900)], fill=(230,190,90), width=14)
    for y in range(240, 900, 90): d.line([(640,y), (770,y)], fill=(230,190,90), width=12)
    glow(d, 705, 190, 120, (255,245,190), 34)
    d.rectangle([0,900,960,1200], fill=(110,80,55))
    man(d, 420 - 140*q, 900 + 45*q, 1.6, (120,90,60))
    for i in range(14):
        cx, cy = 120 + (i*97)%430, 940 + (i*41)%140
        d.ellipse([cx-26,cy-16,cx+26,cy+16], fill=(235,190,60) if i%2 else (190,190,200))
    lab(d, 480, 130, 'أَخْلَدَ إِلَى الْأَرْضِ', W_, 62)
    if u > D*.55: lab(d, 330, 420, 'آثَرَ الدُّنْيَا', (255,230,150), 56)

def b_both(d, u, D):
    hot(d, u)
    d.rectangle([0,590,960,615], fill=(90,60,45))
    dog(d, 380, 390, u, run=True, s=.85)
    dog(d, 420, 850, u + .5, run=False, s=.85)
    lab(d, 480, 130, 'إِنْ طَرَدْتَهُ: يَلْهَثُ', W_, 56)
    if u > D*.45: lab(d, 480, 1045, 'وَإِنْ تَرَكْتَهُ: يَلْهَثُ', (255,230,150), 56)

def b_thirst(d, u, D):
    vgrad(d, (30,16,30), (90,45,45))
    heart(d, 480, 640, 280, (150,55,70))
    d.ellipse([370,520,590,740], fill=(20,10,18))
    for i, t in enumerate(('الْمَالُ', 'الشُّهْرَةُ', 'الشَّهْوَةُ')):
        p = (u*.28 + i/3) % 1
        a = i*2.1 + u*.9
        r = 420*(1-p) + 20
        lab(d, 480 + r*math.cos(a)*.75, 630 + r*math.sin(a)*.6, t, (255,230,150), int(58 - 22*p))
    lab(d, 480, 130, 'هَوًى لَا يَشْبَعُ', R_, 66)

def b_guard(d, u, D):
    night(d, u)
    for i, (t, c) in enumerate((('اعْمَلْ بِمَا تَعْلَمُ', W_), ('اصْحَبِ الصَّالِحِينَ', G_), ('اسْأَلِ اللَّهَ الثَّبَاتَ', B_))):
        p = ease((u - D*.2*i)*2)
        if p <= 0: continue
        y = 300 + i*240
        d.rounded_rectangle([110 - (1-p)*900, y-80, 850 - (1-p)*900, y+80], 30, fill=(20,30,60,230), outline=(255,207,58), width=6)
        T(d, (480 - (1-p)*900, y), t, 58, c)

def b_dua(d, u, D):
    g = ease(u/(D*.7))
    mix = lambda a, b: tuple(int(p+(q-p)*g) for p, q in zip(a, b))
    vgrad(d, mix((8,10,26), (90,140,210)), mix((25,22,45), (255,220,165)))
    glow(d, 480, 900 - 200*g, 260, (255,240,180), 30); d.ellipse([350, 770 - 200*g, 610, 1030 - 200*g], fill=(255,230,130))
    d.rectangle([0, 960, 960, 1200], fill=(40,60,70))
    man(d, 480, 1030, 1.3, (25,20,30))
    T(d, (480, 180), '«يَا مُقَلِّبَ الْقُلُوبِ', 62, (255,255,255), stroke_width=3, stroke_fill=(20,20,40))
    T(d, (480, 310), 'ثَبِّتْ قَلْبِي عَلَى دِينِكَ»', 58, (255,230,150), stroke_width=3, stroke_fill=(20,20,40))

SC = dict(blank=b_blank, dog=b_dog, v1=b_v1, salakh=b_salakh, v2=b_v2, earth=b_earth, v3=b_v3, both=b_both, thirst=b_thirst, guard=b_guard, dua=b_dua)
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
    if key in ('dog', 'both'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'guard':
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
