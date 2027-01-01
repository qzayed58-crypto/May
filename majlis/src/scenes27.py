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

def verse_(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u > D*.85*i/len(L): T(d, (480, top + i*step), l, 52, c)

def b_well(d, u, D):
    night(d, u)
    d.rectangle([0,820,960,1200], fill=(75,58,40))
    d.ellipse([250,760,710,940], fill=(150,125,100)); d.ellipse([300,790,660,910], fill=(6,6,10))
    for x in (270,690): d.line([(x,850),(x,460)], fill=(110,75,45), width=26)
    d.line([(250,470),(710,470)], fill=(110,75,45), width=26)
    y=520+300*ease(u/(D*.8))
    d.line([(480,470),(480,y)], fill=(200,170,110), width=8); d.polygon([(445,y),(515,y),(502,y+60),(458,y+60)], fill=(150,95,50))
    lab(d, 480, 130, 'الْبِئْرُ', B_, 84)

def b_sold(d, u, D):
    land(d, (210,150,110), (245,200,140), (190,150,95))
    for x,y in ((180,760),(720,720)): d.polygon([(x-230,900),(x,y-160),(x+230,900)], fill=(170,125,75))
    for i in range(10):
        p=ease((u-i*.2)*1.5); x=300+(i%4)*120; y=300+(1000-300)*p - (i//4)*45
        if p>0: d.ellipse([x-34,y-22,x+34,y+22], fill=(215,215,225), outline=(110,110,125), width=5)
    lab(d, 480, 130, '﴿بِثَمَنٍ بَخْسٍ﴾', W_, 70)

def b_door(d, u, D):
    vgrad(d, (50,25,45), (120,60,50))
    for k,x in enumerate((110,380,650)):
        d.rounded_rectangle([x,360,x+200,940], 20, fill=(95,55,35), outline=(230,190,90), width=8)
        d.ellipse([x+150,640,x+175,665], fill=(255,215,90))
    glow(d, 480, 1000, 200, (255,235,160), 25)
    lab(d, 480, 130, '﴿مَعَاذَ اللَّهِ﴾', G_, 92)
    if u > D*.45: lab(d, 480, 260, 'تَقْوَى.. وَلَوْ أُغْلِقَتِ الْأَبْوَابُ', W_, 48)

def b_jail(d, u, D):
    vgrad(d, (20,20,28), (60,55,55))
    d.rounded_rectangle([330,330,630,620], 130, fill=(120,160,200))
    glow(d, 480, 470, 130, (255,240,190), 30)
    for x in range(370,630,65): d.line([(x,320),(x,630)], fill=(35,35,40), width=20)
    d.polygon([(380,620),(580,620),(760,1200),(200,1200)], fill=(255,230,160,45))
    for i in range(7):
        x=130+i*42; d.ellipse([x,900+(i%2)*14,x+55,940+(i%2)*14], outline=(150,150,160), width=11)
    lab(d, 480, 130, 'السِّجْنُ', W_, 84)
    if u > D*.45: lab(d, 480, 1045, 'صَبْرٌ.. بِضْعَ سِنِينَ', G_, 54)

def b_palace(d, u, D):
    land(d, (120,190,240), (250,230,180), (170,140,80))
    for x in (130,300,660,830):
        d.rectangle([x-35,330,x+35,700], fill=(235,210,160)); d.rectangle([x-52,300,x+52,345], fill=(200,160,80))
    d.polygon([(80,300),(480,150),(880,300)], fill=(215,180,110))
    d.rounded_rectangle([390,480,570,700], 30, fill=(160,40,60), outline=(255,210,90), width=10)
    for i in range(22):
        x=40+i*42; h=(150+40*(i%3))*ease((u-i*.08)*.8)
        d.line([(x,1100),(x+6*math.sin(u*2+i),1100-h)], fill=(190,150,50), width=7)
        d.ellipse([x-13,1100-h-42,x+13,1100-h+6], fill=(255,210,80))
    if u > D*.4: lab(d, 480, 800, 'عَلَى خَزَائِنِ مِصْرَ', W_, 58)

def b_forgive(d, u, D):
    vgrad(d, (30,60,100), (240,190,140))
    glow(d, 480, 760, 340, (255,235,170), 30)
    heart(d, 480, 760, 140+8*math.sin(u*3), (235,80,100))
    for i in range(14):
        p=(u*.25+i/14)%1; sparkle(d, 160+(i*173)%640, 1100-600*p, 16*(1-p)+5, (255,240,180))
    T(d, (480,190), '﴿لَا تَثْرِيبَ', 76, W_, stroke_width=4, stroke_fill=(20,30,60))
    T(d, (480,340), 'عَلَيْكُمُ الْيَوْمَ﴾', 72, G_, stroke_width=4, stroke_fill=(20,30,60))

def b_v(d, u, D):
    verse_(d, u, D, [('﴿قَالَ أَنَا يُوسُفُ وَهَٰذَا أَخِي', W_), ('قَدْ مَنَّ اللَّهُ عَلَيْنَا', W_), ('إِنَّهُ مَن يَتَّقِ وَيَصْبِرْ', G_), ('فَإِنَّ اللَّهَ لَا يُضِيعُ', B_), ('أَجْرَ الْمُحْسِنِينَ﴾', B_)], 260, 165)

def b_two(d, u, D):
    night(d, u)
    for i,(t,c) in enumerate((('التَّقْوَى: تَتْرُكُ الْحَرَامَ', (170,240,170)), ('الصَّبْرُ: تَثْبُتُ عِنْدَ الْبَلَاءِ', B_), ('وَالنَّتِيجَةُ: لَا يَضِيعُ أَجْرُكَ', G_))):
        p=ease((u-D*.22*i)*2)
        if p<=0: continue
        y=300+i*250; x=480-(1-p)*900
        d.rounded_rectangle([x-390,y-85,x+390,y+85], 30, fill=(20,30,60,230), outline=(255,207,58), width=6)
        T(d, (x,y), t, 54, c)

SC = dict(blank=b_blank, well=b_well, sold=b_sold, door=b_door, jail=b_jail, palace=b_palace, v=b_v, forgive=b_forgive, two=b_two)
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
    if key in ('palace', 'forgive'):
        for i in range(34):
            x = (i*173 + t*120) % 1100; y = 1500 - (t*60 + i*97) % 1250
            d.ellipse([x-4, y-4, x+4, y+4], fill=(240,200,130,150))
    if key == 'ask':
        for i in range(22):
            p = (t*.22 + i/22) % 1
            sparkle(d, (i*263) % 1080, 1500 - 1400*p, 18*(1-p)+4, (255,225,120))
    if key == 'two':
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
