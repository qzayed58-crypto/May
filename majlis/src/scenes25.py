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

W_, G_, B_, R_ = (255,255,255), (255,215,90), (170,215,255), (255,170,140)

def land(d, sky1, sky2, ground):
    vgrad(d, sky1, sky2); d.rectangle([0,640,960,1200], fill=ground)

def palm(d, x, y, s=1.0, col=(50,130,60)):
    d.line([(x,y),(x+8*s,y-260*s)], fill=(130,90,50), width=int(18*s))
    for k in range(6):
        a=-math.pi/2+(k-2.5)*.55
        d.line([(x+8*s,y-260*s),(x+8*s+80*s*math.cos(a), y-260*s+80*s*math.sin(a)+40*s)], fill=col, width=int(16*s))

def vine(d, x, y, g=1.0, dead=False):
    d.line([(x,y),(x,y-60)], fill=(110,75,45), width=9)
    d.ellipse([x-42,y-105,x+42,y-45], fill=(120,95,60) if dead else (70,150,65))
    if not dead and g>.5:
        for i,(dx,dy) in enumerate(((-12,0),(4,0),(-4,13),(12,-12),(-20,-12))):
            d.ellipse([x+dx-8,y-68+dy,x+dx+8,y-52+dy], fill=(130,70,160))

def river(d, u, col=(70,160,220)):
    d.rectangle([430,640,530,1200], fill=col)
    for i in range(9):
        y=660+((u*90+i*65)%520); d.line([(450,y),(510,y)], fill=(210,240,255), width=5)

def gardens(d, u, dead=False):
    for x in (20,330,630,940): palm(d, x, 660, 1.0, (120,100,60) if dead else (50,130,60))
    for r,y in enumerate((760,890,1020,1150)):
        for x in (80,190,300,660,770,880):
            vine(d, x+(r%2)*25, y, 1, dead)

def b_garden(d, u, D):
    land(d, (110,185,240), (240,230,185), (120,165,80))
    glow(d, 800, 190, 130, (255,240,170), 28); d.ellipse([755,145,845,235], fill=(255,230,110))
    river(d, u); gardens(d, u)
    lab(d, 480, 130, 'جَنَّتَانِ', G_, 76)
    if u > D*.5: lab(d, 480, 270, 'أَعْنَابٌ وَنَخْلٌ وَزَرْعٌ وَنَهَرٌ', W_, 46)

def b_boast(d, u, D):
    land(d, (150,180,220), (245,210,160), (130,160,80))
    palm(d, 80, 700); palm(d, 880, 700)
    for x in (110,220,320): vine(d, x, 1140)
    man(d, 300, 940, 1.9, (150,40,50)); man(d, 700, 980, 1.3, (60,80,110))
    for i in range(12):
        p=(u*.4+i/12)%1; x=150+(i*97)%320; y=480+300*p
        d.ellipse([x-18,y-18,x+18,y+18], fill=(255,205,60), outline=(150,110,20), width=4)
    lab(d, 480, 130, '﴿أَنَا أَكْثَرُ مِنكَ مَالًا﴾', R_, 58)
    if u > D*.5: lab(d, 480, 270, '﴿وَأَعَزُّ نَفَرًا﴾', R_, 58)

def b_forever(d, u, D):
    land(d, (170,140,180), (250,180,120), (110,150,70))
    river(d, u); gardens(d, u)
    k = 480 - 90 + 90*ease(u/(D*.7))
    man(d, k, 1010, 1.6, (150,40,50))
    lab(d, 480, 130, '﴿مَا أَظُنُّ أَن تَبِيدَ هَٰذِهِ أَبَدًا﴾', R_, 52)
    if u > D*.55: lab(d, 480, 270, 'غُرُورٌ.. وَنِسْيَانٌ لِلْآخِرَةِ', W_, 46)

def b_advice(d, u, D):
    night(d, u)
    man(d, 480, 1060, 1.9, (60,100,140))
    for i,(t,c) in enumerate((('﴿أَكَفَرْتَ بِالَّذِي خَلَقَكَ', W_), ('مِن تُرَابٍ ثُمَّ مِن نُّطْفَةٍ', G_), ('ثُمَّ سَوَّاكَ رَجُلًا﴾', G_))):
        if u > D*.2*i: T(d, (480, 190+i*130), t, 54, c, stroke_width=3, stroke_fill=(15,18,35))

def b_masha(d, u, D):
    land(d, (30,90,100), (170,200,130), (90,140,70))
    glow(d, 480, 520, 380, (255,235,150), 28)
    for x in (110,850): palm(d, x, 700)
    for x in (110,260,700,850): vine(d, x, 1100)
    man(d, 480, 1030, 1.4, (240,240,230))
    T(d, (480,190), '«مَا شَاءَ اللَّهُ', 72, W_, stroke_width=4, stroke_fill=(20,50,40))
    T(d, (480,340), 'لَا قُوَّةَ إِلَّا بِاللَّهِ»', 68, G_, stroke_width=4, stroke_fill=(20,50,40))

def b_storm(d, u, D):
    land(d, (10,10,22), (60,45,60), (70,55,45))
    gardens(d, u, dead=u > D*.35)
    for i in range(7):
        x=i*160+30*math.sin(u*2+i); d.ellipse([x-130,40+(i%2)*60,x+130,190+(i%2)*60], fill=(40,40,55))
    if int(u*3)%3==0 and u<D*.75:
        x=300+(int(u*3)*137)%360
        d.line([(x,230),(x-50,420),(x+20,430),(x-60,660)], fill=(255,250,180), width=14)
    if u > D*.45: lab(d, 480, 330, '﴿وَأُحِيطَ بِثَمَرِهِ﴾', G_, 62)

def b_regret(d, u, D):
    land(d, (60,55,75), (140,110,100), (90,70,55))
    gardens(d, u, dead=True)
    k=int(34*math.sin(u*4))
    man(d, 480, 1060, 2.0, (110,70,70))
    for s in (-1,1): d.ellipse([480+s*(95+k)-28, 830, 480+s*(95+k)+28, 886], fill=(255,200,60))
    lab(d, 480, 130, '﴿يُقَلِّبُ كَفَّيْهِ﴾', W_, 62)
    if u > D*.45: lab(d, 480, 270, '﴿يَا لَيْتَنِي لَمْ أُشْرِكْ بِرَبِّي أَحَدًا﴾', R_, 46)

def b_end(d, u, D):
    vgrad(d, (25,40,80), (240,190,130))
    glow(d, 480, 860, 260, (255,235,170), 30); d.ellipse([370,750,590,970], fill=(255,225,130))
    d.rectangle([0,900,960,1200], fill=(50,70,55))
    for i,(t,c) in enumerate((('﴿هُنَالِكَ الْوَلَايَةُ لِلَّهِ الْحَقِّ', W_), ('هُوَ خَيْرٌ ثَوَابًا', G_), ('وَخَيْرٌ عُقْبًا﴾', G_))):
        T(d, (480, 190+i*135), t, 56, c, stroke_width=3, stroke_fill=(20,20,40))

SC = dict(blank=b_blank, garden=b_garden, boast=b_boast, forever=b_forever, advice=b_advice, masha=b_masha, storm=b_storm, regret=b_regret, end=b_end)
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
    if key in ('garden', 'end'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'masha':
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
