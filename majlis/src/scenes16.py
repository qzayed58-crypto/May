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

def field(d, u, sun=True):
    vgrad(d, (110,180,235), (250,230,180))
    if sun:
        glow(d, 800, 170, 140, (255,235,140), 30); d.ellipse([735, 105, 865, 235], fill=(255,215,70))
    d.rectangle([0, 920, 960, 1200], fill=(125,85,52))
    for i in range(60):
        x = (i*137) % 960; y = 940 + (i*59) % 240
        d.ellipse([x-7, y-4, x+7, y+4], fill=(100,66,40))

def grain(d, x, y, s):
    d.ellipse([x-13*s, y-21*s, x+13*s, y+21*s], fill=(240,190,60), outline=(160,110,25), width=max(1, int(3*s)))

def ear(d, x, y, g, u, ph):
    if g <= 0: return
    h = 520*g*(1 - .12*abs(x-480)/360); sway = 14*math.sin(u*2+ph)*g
    tx = x + sway
    d.line([(480, 930), ((480+x)/2, 930-h*.55), (tx, 930-h)], fill=(120,150,50), width=13, joint='curve')
    if g > .6:
        k = (g-.6)/.4
        for i in range(int(8*k)+1):
            yy = 930-h - i*24
            for sd in (-1, 1):
                grain(d, tx+sd*14, yy, .8)
                d.line([(tx+sd*16, yy-12), (tx+sd*34, yy-48)], fill=(200,160,60), width=3)
        grain(d, tx, 930-h-int(8*k)*24-28, .9)

XS = (120, 240, 360, 480, 600, 720, 840)

def b_seed(d, u, D):
    field(d, u)
    q = ease(u/(D*.55))
    d.line([(960, 330), (660 - 120*q, 500)], fill=(150,95,30), width=92)
    d.line([(960, 330), (660 - 120*q, 500)], fill=(255,200,45), width=78)
    hx, hy = 640 - 120*q, 510
    d.ellipse([hx-70, hy-55, hx+55, hy+55], fill=(255,200,45), outline=(150,95,30), width=6)
    for i, (dx, l) in enumerate(((-52, 70), (-18, 84), (18, 76))):
        d.line([(hx+dx, hy+20), (hx+dx-14, hy+20+l*(1 - .25*q))], fill=(150,95,30), width=36)
        d.line([(hx+dx, hy+20), (hx+dx-14, hy+20+l*(1 - .25*q))], fill=(255,200,45), width=26)
    f = ease((u - D*.55)/(D*.3))
    grain(d, 500, 570 + 365*f, 1.9)
    if f >= 1:
        d.ellipse([440, 915, 560, 960], fill=(95,62,38))
    if u > D*.2 and f < 1: lab(d, 480, 130, 'حَبَّةٌ وَاحِدَةٌ', (255,230,150), 60)

def b_grow(d, u, D):
    field(d, u)
    for i, x in enumerate(XS):
        ear(d, x, 930, ease((u - D*(.04 + .07*abs(i-3)))/(D*.45)), u, i)
    n = int(700*ease((u - D*.25)/(D*.6)))
    if n > 0: lab(d, 480, 1045, ''.join('٠١٢٣٤٥٦٧٨٩'[int(c)] for c in str(n)) + ' حَبَّةٍ', (255,215,90), 72)

def b_verse(d, u, D):
    vgrad(d, (10,30,25), (40,75,55)); stars(d, u, 20, 250)
    L = [('﴿مَثَلُ الَّذِينَ يُنفِقُونَ أَمْوَالَهُمْ', (255,255,255), 0), ('فِي سَبِيلِ اللَّهِ', (170,240,170), .14),
         ('كَمَثَلِ حَبَّةٍ أَنبَتَتْ سَبْعَ سَنَابِلَ', (255,255,255), .28), ('فِي كُلِّ سُنبُلَةٍ مِّائَةُ حَبَّةٍ', (255,215,90), .46),
         ('وَاللَّهُ يُضَاعِفُ لِمَن يَشَاءُ', (255,255,255), .64), ('وَاللَّهُ وَاسِعٌ عَلِيمٌ﴾', (255,215,90), .82)]
    for i, (l, c, f) in enumerate(L):
        if u > D*f: T(d, (480, 160 + i*140), l, 54, c)
    for i, x in enumerate(XS): grain(d, x, 1080 + 12*math.sin(u*3+i), 1.6)

def cards(d, u, D, title, items, bg, tc=(255,215,90)):
    vgrad(d, *bg)
    lab(d, 480, 130, title, tc, 58)
    for i, t in enumerate(items):
        p = ease((u - D*(.1 + .22*i))*1.8)
        if p <= 0: continue
        lab(d, 480 - (1-p)*900, 350 + i*200, t, (255,255,255), 54)
    for i in range(9):
        q = (u*.18 + i/9) % 1
        grain(d, 80 + i*100, 1150 - 120*q, 1.2)

def b_sabil(d, u, D):
    cards(d, u, D, 'فِي سَبِيلِ اللَّهِ', ('إِطْعَامُ جَائِعٍ', 'كَفَالَةُ يَتِيمٍ', 'نَشْرُ الْعِلْمِ', 'وَالنَّفَقَةُ عَلَى الْأَهْلِ'), ((15,45,60), (45,90,80)))

def b_ikhlas(d, u, D):
    vgrad(d, (40,18,45), (105,55,55))
    glow(d, 480, 470, 280, (255,190,120), 22)
    heart(d, 480, 440, 180 + 10*math.sin(u*3), (225,70,80))
    T(d, (480, 450), 'الْإِخْلَاصُ', 66, (255,255,255))
    lab(d, 480, 130, '﴿وَاللَّهُ يُضَاعِفُ لِمَن يَشَاءُ﴾', (255,230,150), 50)
    if u > D*.5: lab(d, 480, 850, 'عَلَى قَدْرِ مَا فِي الْقَلْبِ', (255,230,150), 52)
    for i in range(12):
        p = (u*.25 + i/12) % 1
        sparkle(d, 480 + (((i*137) % 500) - 250), 800 - 600*p, 15*(1-p)+4, (255,230,140))

def camel(d, x, y, s, col=(190,135,75)):
    for dx in (-55, -25, 30, 60):
        d.line([(x+dx*s, y), (x+dx*s, y+80*s)], fill=col, width=max(2, int(13*s)))
    d.ellipse([x-80*s, y-45*s, x+80*s, y+30*s], fill=col)
    d.ellipse([x-45*s, y-85*s, x+25*s, y-10*s], fill=col)
    d.line([(x+65*s, y-5*s), (x+105*s, y-75*s)], fill=col, width=max(3, int(24*s)))
    d.ellipse([x+88*s, y-100*s, x+140*s, y-64*s], fill=col)
    d.line([(x+135*s, y-75*s), (x+120*s, y-25*s), (x+80*s, y-20*s)], fill=(200,45,45), width=max(2, int(5*s)), joint='curve')

def b_camel(d, u, D):
    vgrad(d, (255,150,80), (250,220,160))
    d.ellipse([-300, 700, 1260, 1600], fill=(200,140,80))
    camel(d, 480, 420, 1.35)
    p = ease((u - D*.4)/(D*.45))
    n = int(35*p)
    for i in range(n):
        camel(d, 90 + (i % 7)*128, 700 + (i//7)*85, .48, (160,105,55))
    lab(d, 480, 130, 'نَاقَةٌ وَاحِدَةٌ', (255,230,150), 56)
    if u > D*.5: lab(d, 480, 1100 - 55, 'بِسَبْعِمِائَةِ نَاقَةٍ!', (255,215,90), 62)

def date_(d, x, y, s):
    d.ellipse([x-42*s, y-66*s, x+42*s, y+66*s], fill=(110,55,20), outline=(70,32,10), width=5)
    d.ellipse([x-20*s, y-48*s, x-2*s, y-8*s], fill=(165,95,45))

def b_date(d, u, D):
    vgrad(d, (20,25,60), (80,90,130)); stars(d, u, 40, 500)
    g = ease((u - D*.25)/(D*.6))
    d.polygon([(480-440*g, 930), (480, 930-620*g), (480+440*g, 930)], fill=(150,100,60))
    d.polygon([(480-440*g, 930), (480, 930-620*g), (480, 930)], fill=(125,80,48))
    d.rectangle([0, 930, 960, 1200], fill=(45,55,45))
    if g < .5: date_(d, 480, 850 - 180*g, 1 + g)
    lab(d, 480, 130, 'تَمْرَةٌ مِنْ كَسْبٍ طَيِّبٍ', (255,230,150), 54)
    if u > D*.7: lab(d, 480, 1045, 'حَتَّى تَكُونَ مِثْلَ الْجَبَلِ', (255,215,90), 56)

def b_halal(d, u, D):
    vgrad(d, (12,40,35), (40,85,65))
    for i, (x, t, col, ok) in enumerate(((720, 'حَلَالٌ', (90,200,110), True), (240, 'حَرَامٌ', (220,80,60), False))):
        if u < D*.3*i: continue
        d.ellipse([x-150, 330, x+150, 630], fill=col)
        T(d, (x, 480), t, 76, (255,255,255))
        if ok: d.line([(x-70, 760), (x-15, 820), (x+90, 690)], fill=(150,255,170), width=34, joint='curve')
        else:
            d.line([(x-70, 690), (x+70, 830)], fill=(255,120,100), width=34); d.line([(x+70, 690), (x-70, 830)], fill=(255,120,100), width=34)
    lab(d, 480, 130, 'لَا يَقْبَلُ إِلَّا الطَّيِّبَ', (255,215,90), 60)

def b_mal(d, u, D):
    vgrad(d, (45,28,15), (120,85,40))
    for k in range(3):
        x = 240 + k*240
        for j in range(5 + k):
            y = 900 - j*46
            d.ellipse([x-85, y-22, x+85, y+30], fill=(235,190,60), outline=(150,110,30), width=5)
    for i in range(14):
        p = (u*.35 + i/14) % 1
        sparkle(d, 130 + (i*173) % 700, 880 - 480*p, 18*(1-p)+4, (255,235,150))
    T(d, (480, 200), '«مَا نَقَصَتْ صَدَقَةٌ', 68, (255,255,255))
    T(d, (480, 330), 'مِنْ مَالٍ»', 68, (255,215,90))
    T(d, (480, 440), 'رَوَاهُ مُسْلِمٌ', 40, (235,220,190))

def b_small(d, u, D):
    vgrad(d, (20,45,70), (80,120,140))
    lab(d, 480, 130, '«اتَّقُوا النَّارَ وَلَوْ بِشِقِّ تَمْرَةٍ»', (255,230,150), 50)
    d.line([(480, 330), (480, 620)], fill=(0,0,0,0), width=1)
    d.pieslice([360, 320, 560, 660], 90, 270, fill=(110,55,20))
    d.ellipse([430, 430, 480, 540], fill=(200,160,110))
    for i, t in enumerate(('ابْتِسَامَةٌ', 'كَلِمَةٌ طَيِّبَةٌ', 'دِرْهَمٌ')):
        if u > D*(.25 + .2*i): lab(d, 480, 760 + i*140, t, (255,255,255), 52)

def b_ask_(d, u, D):
    night(d, u)
    for i, (l, c) in enumerate((('أَخْلِصْ نِيَّتَكَ', (255,180,170)), ('أَنْفِقْ مِنَ الْحَلَالِ', (170,240,170)), ('لَا تَسْتَصْغِرِ الْقَلِيلَ', (170,220,255)), ('ابْدَأِ الْيَوْمَ', (255,230,150)))):
        p = ease((u - D*.12*i)*1.6)
        if p <= 0: continue
        y = 270 + i*205
        glow(d, 480, y, 130, c, 8); lab(d, 480 - (1-p)*900, y, l, c, 58)
    for i, x in enumerate(XS): grain(d, x, 1100 + 10*math.sin(u*3+i), 1.3)

SC = dict(blank=b_blank, seed=b_seed, grow=b_grow, verse=b_verse, sabil=b_sabil, ikhlas=b_ikhlas, camel=b_camel, date=b_date, halal=b_halal, mal=b_mal, small=b_small, ask=b_ask_)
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
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key in ('grow', 'date', 'mal'):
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
