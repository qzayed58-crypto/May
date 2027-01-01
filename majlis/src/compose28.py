import sys, math, json, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
meta = json.load(open('ym/meta.json'))
NAMES = ['قصي', 'أبو ثابت', 'سالم', 'الشيخ حكيم', 'بدر', 'مازن', 'نايف']
FB = lru = functools.lru_cache(None)(lambda s: ImageFont.truetype('Amiri-Bold.ttf', s))
FR = functools.lru_cache(None)(lambda s: ImageFont.truetype('Amiri-Regular.ttf', s))
INK, RED, GREEN, BLUE, GOLD = (45, 32, 22), (170, 40, 30), (25, 120, 65), (30, 75, 150), (196, 140, 30)
ease = lambda x: max(0.0, min(1.0, x)) ** 2 * (3 - 2 * max(0.0, min(1.0, x)))

def T(d, xy, t, size, fill=INK, font=FB, anchor='mm', **k):
    d.text(xy, t, font=font(size), fill=fill, anchor=anchor, direction='rtl', language='ar', **k)

# ---------------------------------------------------------------- drawn emoji people
def fig(d, x, y, s=1.0, walk=None, face='smile', arms='down', t=0.0, side=1):
    """little emoji person; (x,y) = feet"""
    yel, ed = (255, 200, 45), (150, 95, 10)
    lw = max(2, int(4 * s))
    ph = math.sin(walk * 7) if walk is not None else 0
    for sd in (-1, 1):
        hx, fx = x + sd * 13 * s, x + sd * 16 * s + sd * ph * 22 * s
        d.line([(hx, y - 62 * s), (fx, y - 8 * s)], fill=ed, width=int(21 * s))
        d.line([(hx, y - 62 * s), (fx, y - 8 * s)], fill=yel, width=int(14 * s))
        d.ellipse([fx - 15 * s, y - 14 * s, fx + 15 * s, y + 4 * s], fill=yel, outline=ed, width=lw)
    d.rounded_rectangle([x - 33 * s, y - 145 * s, x + 33 * s, y - 55 * s], int(28 * s), fill=yel, outline=ed, width=lw)
    for sd in (-1, 1):
        sh = (x + sd * 30 * s, y - 128 * s)
        a = dict(down=(sd * 52, -68 - sd * ph * 14), up=(sd * 70, -185), wide=(sd * 82, -100),
                 hug=(-sd * 6, -92), reach=(side * 85 if sd == side else sd * 50, -125 if sd == side else -68))[arms]
        h = (x + a[0] * s, y + a[1] * s)
        d.line([sh, h], fill=ed, width=int(19 * s)); d.line([sh, h], fill=yel, width=int(12 * s))
        d.ellipse([h[0] - 12 * s, h[1] - 12 * s, h[0] + 12 * s, h[1] + 12 * s], fill=yel, outline=ed, width=lw)
    r = 55 * s; cy = y - 195 * s
    d.ellipse([x - r, cy - r, x + r, cy + r], fill=yel, outline=ed, width=lw)
    for sd in (-1, 1):
        ex = x + sd * 19 * s
        d.ellipse([ex - 7 * s, cy - 18 * s, ex + 7 * s, cy + 2 * s], fill=(60, 30, 10))
        d.ellipse([ex, cy - 15 * s, ex + 5 * s, cy - 9 * s], fill='white')
    if face == 'smile': d.arc([x - 26 * s, cy - 8 * s, x + 26 * s, cy + 32 * s], 30, 150, fill=(60, 30, 10), width=lw + 1)
    elif face == 'sad': d.arc([x - 22 * s, cy + 18 * s, x + 22 * s, cy + 48 * s], 210, 330, fill=(60, 30, 10), width=lw + 1)
    else: d.ellipse([x - 10 * s, cy + 12 * s, x + 10 * s, cy + 34 * s], fill=(60, 30, 10))

def sparkle(d, x, y, r, col=GOLD):
    d.polygon([(x, y - r), (x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)], fill=col)

def heart(d, x, y, s, col=RED):
    d.ellipse([x - s, y - s * .8, x, y + s * .2], fill=col); d.ellipse([x, y - s * .8, x + s, y + s * .2], fill=col)
    d.polygon([(x - s * .96, y - s * .1), (x + s * .96, y - s * .1), (x, y + s)], fill=col)

def arrow(d, a, b, p, col=INK, w=8):
    if p <= 0: return
    e = (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
    d.line([a, e], fill=col, width=w)
    an = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (-1, 1): d.line([e, (e[0] - 28 * math.cos(an + s * .5), e[1] - 28 * math.sin(an + s * .5))], fill=col, width=w)

def title(d, t, col=RED, y=75, size=62):
    T(d, (480, y), t, size, col)
    d.line([(250, y + 58), (710, y + 58)], fill=GOLD, width=5)

# ---------------------------------------------------------------- board scenes (960 x 1200)
def b_blank(d, u, D): pass

def b_verse(d, u, D):
    title(d, 'سُورَةُ الْمَائِدَةِ - ١٠٥', size=54)
    lines = ['﴿يَا أَيُّهَا الَّذِينَ آمَنُوا', 'عَلَيْكُمْ أَنفُسَكُمْ', 'لَا يَضُرُّكُم مَّن ضَلَّ', 'إِذَا اهْتَدَيْتُمْ', 'إِلَى اللَّهِ مَرْجِعُكُمْ جَمِيعًا', 'فَيُنَبِّئُكُم بِمَا كُنتُمْ تَعْمَلُونَ﴾']
    for i, l in enumerate(lines):
        if u > i * D / 8.0: T(d, (480, 260 + i * 158), l, 70, GREEN if i in (1, 2, 3) else INK)

def b_self(d, u, D):
    T(d, (680, 90), '«الْزَمُوا أَنْفُسَكُمْ»', 58, GREEN)
    d.polygon([(560, 720), (860, 720), (760, 420), (660, 420)], fill=(235, 200, 110))
    fig(d, 710, 640, 1.4, face='smile', arms='hug', t=u)
    for i in range(6):
        a = u * 1.6 + i * math.pi / 3
        sparkle(d, 710 + 165 * math.cos(a), 370 + 150 * math.sin(a), 18 + 8 * math.sin(u * 5 + i))
    T(d, (710, 780), 'أَصْلِحْ نَفْسَكَ', 52)
    p = ease((u - D * .45) / (D * .4))
    if u > D * .42:
        T(d, (250, 90), '«مَنْ ضَلَّ»', 58, RED)
        x = 330 - 190 * p
        for i in range(9): d.line([(330 - i * 26, 660 + i * 30), (320 - i * 26, 675 + i * 30)], fill=RED, width=7)
        for bx, by in ((90, 830), (170, 900), (70, 960)): d.ellipse([bx - 70, by - 45, bx + 70, by + 45], fill=(70, 80, 75))
        fig(d, x, 650 + 260 * p, 1.1, walk=u if p < 1 else None, face='sad')
    if u > D * .8:
        T(d, (480, 1090), 'لَا تُؤَاخَذُ بِضَلَالِ غَيْرِكَ', 60, BLUE)
        arrow(d, (710, 870), (710, 1020), ease((u - D * .8) * 1.5), GREEN)

def b_hadith(d, u, D):
    title(d, 'حَدِيثُ أَبِي بَكْرٍ رَضِيَ اللَّهُ عَنْهُ', size=50)
    for i, l in enumerate(['«إِنَّ النَّاسَ إِذَا رَأَوُا الْمُنْكَرَ', 'وَلَا يُغَيِّرُونَهُ، أَوْشَكَ اللَّهُ', 'عَزَّ وَجَلَّ أَنْ يَعُمَّهُمْ بِعِقَابِهِ»']):
        if u > D * (.2 + .15 * i): T(d, (480, 220 + i * 100), l, 54, RED if i == 2 else INK)
    for i in range(4): fig(d, 110 + i * 150, 1100, .95, face='smile' if u < D * .65 else 'o', arms='down')
    sw = math.sin(u * 8)
    fig(d, 790, 1100, 1.05, face='o', arms='up' if sw > 0 else 'wide')
    hy = 860 if sw > 0 else 960
    d.line([(865, hy + 40), (880, hy - 20)], fill=(110, 70, 35), width=14); d.rectangle([845, hy - 50, 915, hy - 10], fill=(90, 90, 100))
    d.polygon([(850, 1100), (870, 1040), (905, 1052), (930, 1100)], fill=(160, 90, 60))
    T(d, (790, 1150), 'مُنْكَرٌ', 44, RED); T(d, (335, 1150), 'سَاكِتُونَ', 44, BLUE)
    g = ease((u - D * .55) / (D * .3))
    if g > 0:
        cx = 480
        for dx, dy, r in ((-200, 15, 75), (-90, -20, 100), (50, -30, 110), (180, 0, 90), (280, 25, 60), (-290, 35, 55)):
            d.ellipse([cx + dx * g - r * g, 620 + dy - r * g * .7, cx + dx * g + r * g, 620 + dy + r * g * .7], fill=(72, 76, 92))
        if g > .7:
            for i in range(26):
                x = 160 + i * 26; y = 690 + (u * 420 + i * 67) % 150
                d.line([(x, y), (x - 9, y + 30)], fill=BLUE, width=5)

def b_key(d, u, D):
    T(d, (480, 120), '﴿إِذَا اهْتَدَيْتُمْ﴾', 92, GREEN)
    kx = 480 + 40 * math.sin(u * 2.5)
    d.ellipse([kx + 80, 230, kx + 170, 320], outline=GOLD, width=18); d.line([(kx + 85, 275), (kx - 130, 275)], fill=GOLD, width=18)
    for o in (-125, -85): d.line([(kx + o, 275), (kx + o, 315)], fill=GOLD, width=16)
    T(d, (480, 375), 'مِنْ تَمَامِ الْهِدَايَةِ', 56)
    for i, (x, l, a) in enumerate(((720, 'الْأَمْرُ بِالْمَعْرُوفِ', 'reach'), (240, 'النَّهْيُ عَنِ الْمُنْكَرِ', 'wide'))):
        p = ease((u - D * (.25 + .2 * i)) * 1.4)
        arrow(d, (480, 430), (x, 560), p, GREEN)
        if p > .9:
            fig(d, x, 900, 1.15, arms=a, side=-1, face='smile'); T(d, (x, 960), l, 50, GREEN if i == 0 else RED)
    if u > D * .72:
        d.rounded_rectangle([200, 1040, 760, 1150], 40, outline=BLUE, width=7); T(d, (480, 1093), 'بِحَسَبِ اسْتِطَاعَتِكَ', 56, BLUE)

def b_names(d, u, D):
    title(d, 'هَكَذَا فَسَّرَهَا')
    for i, (n, col) in enumerate((('حُذَيْفَةُ رَضِيَ اللَّهُ عَنْهُ', GREEN), ('سَعِيدُ بْنُ الْمُسَيِّبِ', BLUE), ('وَرَجَّحَهُ الْإِمَامُ الطَّبَرِيُّ', RED))):
        p = ease((u - D * .25 * i) * 1.5)
        if p <= 0: continue
        y = 330 + i * 290; dx = (1 - p) * 900
        d.rounded_rectangle([90 + dx, y - 100, 870 + dx, y + 100], 26, outline=col, width=8)
        bx = 800 + dx
        d.polygon([(bx - 45, y - 35), (bx, y - 15), (bx + 45, y - 35), (bx + 45, y + 35), (bx, y + 55), (bx - 45, y + 35)], fill=col)
        d.line([(bx, y - 15), (bx, y + 55)], fill='white', width=5)
        T(d, (430 + dx, y), n, 52, col)

def b_advice(d, u, D):
    title(d, 'نَصَحْتَهُ فَلَمْ يَقْبَلْ؟')
    p = ease((u - D * .35) / (D * .45))
    fig(d, 720, 820, 1.35, arms='reach', side=-1, face='smile')
    if u < D * .5:
        d.rounded_rectangle([390, 280, 640, 420], 50, outline=INK, width=6); d.polygon([(590, 418), (650, 470), (540, 418)], fill=INK)
        heart(d, 515, 345, 38 + 5 * math.sin(u * 7))
    fig(d, 320 - 190 * p, 820, 1.35, walk=u if 0 < p < 1 else None, face='sad')
    d.line([(60, 830), (900, 830)], fill=INK, width=5)
    if u > D * .6:
        q = ease((u - D * .6) * 2)
        d.ellipse([640, 880, 800, 1040], fill=GREEN)
        d.line([(675, 962), (710, 997)] , fill='white', width=20); d.line([(705, 997), (705 + 62 * q, 997 - 72 * q)], fill='white', width=20)
        T(d, (360, 940), 'أَدَّيْتَ مَا عَلَيْكَ', 62, GREEN); T(d, (360, 1040), 'وَلَا يَضُرُّكَ ضَلَالُهُ', 56, BLUE)

def b_thalaba(d, u, D):
    T(d, (480, 55), 'حَدِيثُ أَبِي ثَعْلَبَةَ الْخُشَنِيِّ', 50, RED)
    d.line([(480, 120), (480, 800)], fill=GOLD, width=5); d.line([(60, 460), (900, 460)], fill=GOLD, width=5)
    if u > D * .12:
        fig(d, 700, 385, .85, arms='hug')
        d.ellipse([660, 262, 740, 350], fill=(170, 125, 60)); d.polygon([(680, 268), (720, 268), (735, 235), (665, 235)], fill=(170, 125, 60)); T(d, (700, 307), '$', 50, 'white')
        T(d, (700, 425), 'شُحٌّ مُطَاعٌ', 48)
    if u > D * .27:
        x = 180 + 50 * math.sin(u * 2)
        fig(d, x, 385, .85, walk=u, arms='reach', side=1)
        heart(d, x + 160 + 12 * math.sin(u * 4), 215 + 14 * math.cos(u * 5), 36)
        T(d, (240, 425), 'وَهَوًى مُتَّبَعٌ', 48)
    if u > D * .42:
        d.rectangle([610, 600, 800, 720], fill=(225, 185, 90), outline=INK, width=5)
        for x in (610, 705, 800): d.ellipse([x - 32, 560, x + 32, 625], fill=(225, 185, 90), outline=INK, width=5)
        d.rectangle([685, 655, 725, 720], fill=INK)
        for i in range(4): d.ellipse([830 - i * 4, 700 - i * 22, 890 - i * 4, 722 - i * 22], fill=GOLD, outline=INK, width=3)
        T(d, (700, 770), 'وَدُنْيَا مُؤْثَرَةٌ', 48)
    if u > D * .57:
        fig(d, 180, 725, .8, arms='up')
        d.ellipse([270, 555, 380, 690], fill=(200, 225, 240), outline=(120, 80, 40), width=10); d.line([(325, 690), (325, 730)], fill=(120, 80, 40), width=14)
        d.ellipse([300, 590, 350, 640], fill=(255, 200, 45)); d.arc([310, 605, 340, 632], 30, 150, fill=INK, width=4)
        T(d, (240, 770), 'وَإِعْجَابُ كُلٍّ بِرَأْيِهِ', 46)
    if u > D * .74:
        d.polygon([(90, 940), (240, 850), (390, 940)], fill=RED); d.rectangle([115, 940, 365, 1110], outline=INK, width=7); d.rectangle([205, 1000, 275, 1110], fill=(120, 80, 40))
        p = ease((u - D * .74) / (D * .2))
        fig(d, 560 - 300 * p, 1110, .7, walk=u if p < 1 else None)
        T(d, (680, 940), '«فَعَلَيْكَ بِخَاصَّةِ', 52, BLUE); T(d, (680, 1020), 'نَفْسِكَ»', 52, BLUE)
    T(d, (480, 1165), 'رَوَاهُ أَبُو دَاوُدَ وَالتِّرْمِذِيُّ وَحَسَّنَهُ، وَفِي إِسْنَادِهِ كَلَامٌ', 32, (110, 90, 70))

def b_steps(d, u, D):
    title(d, '«مَنْ رَأَى مِنْكُمْ مُنْكَرًا»', size=54)
    st = ((620, 420, 'بِيَدِهِ', 'لِمَنْ لَهُ سُلْطَةٌ', GREEN), (340, 660, 'فَبِلِسَانِهِ', 'بِالنُّصْحِ', BLUE), (60, 900, 'فَبِقَلْبِهِ', 'أَضْعَفُ الْإِيمَانِ', RED))
    for i, (x, y, l, s, col) in enumerate(st):
        if u > D * .17 * i:
            d.rectangle([x, y, x + 280, 1040], fill=col); T(d, (x + 140, y + 55), l, 56, 'white'); T(d, (x + 140, y + 130), s, 36, 'white')
    k = min(2, int(max(0, u - D * .05) / (D * .17)))
    fig(d, st[k][0] + 140, st[k][1], .85, arms='reach', side=-1)
    if u > D * .65: T(d, (480, 1120), 'وَيَكُونُ ذَلِكَ بِعِلْمٍ وَرِفْقٍ', 56, GOLD); T(d, (170, 230), 'رَوَاهُ مُسْلِمٌ', 36, (110, 90, 70))

def b_sum(d, u, D):
    title(d, 'خُلَاصَةُ الْآيَةِ')
    d.line([(480, 190), (480, 1100)], fill=GOLD, width=6)
    fig(d, 720, 760, 1.3, arms='down', face='sad')
    d.line([(640, 850), (800, 1010)], fill=RED, width=26); d.line([(800, 850), (640, 1010)], fill=RED, width=26)
    T(d, (720, 250), 'لَا تَعْذِرُ', 62, RED); T(d, (720, 340), 'السَّاكِتَ الْقَادِرَ', 54)
    if u > D * .45:
        fig(d, 240, 760, 1.3, arms='wide')
        heart(d, 380, 470, 34 + 5 * math.sin(u * 6))
        d.ellipse([160, 850, 320, 1010], fill=GREEN); d.line([(195, 932), (228, 967), (288, 895)], fill='white', width=20)
        T(d, (240, 250), 'وَتُطَمْئِنُ', 62, GREEN); T(d, (240, 340), 'النَّاصِحَ', 54)

def b_friend(d, u, D):
    title(d, 'سَأَعُودُ إِلَى صَاحِبِي', GREEN)
    p = ease(u / (D * .7))
    fig(d, 820 - 260 * p, 850, 1.45, walk=u if p < 1 else None, arms='reach' if p >= 1 else 'down', side=-1)
    fig(d, 260, 850, 1.45, arms='down', face='smile' if p >= 1 else 'sad')
    d.line([(60, 862), (900, 862)], fill=INK, width=6)
    if p >= 1:
        for i in range(3): heart(d, 420 + i * 30 * math.sin(u * 2 + i), 420 - ((u * 90 + i * 100) % 240), 26)
        T(d, (480, 1000), 'بِعِلْمٍ وَرِفْقٍ', 70, GOLD)

def crown(d, x, y, s=1.0):
    d.polygon([(x-45*s,y),(x-50*s,y-45*s),(x-22*s,y-22*s),(x,y-58*s),(x+22*s,y-22*s),(x+50*s,y-45*s),(x+45*s,y)], fill=GOLD, outline=INK)

def chest(d, x, y, s=1.0):
    d.rectangle([x-70*s,y-60*s,x+70*s,y+20*s], fill=(130,80,35), outline=INK, width=4)
    d.pieslice([x-70*s,y-110*s,x+70*s,y-10*s], 180, 360, fill=(160,100,45), outline=INK, width=4)
    for k in (-1,0,1): d.ellipse([x+k*35*s-16,y-72*s-16,x+k*35*s+16,y-72*s+16], fill=GOLD, outline=INK, width=2)
    d.rectangle([x-12*s,y-55*s,x+12*s,y-28*s], fill=GOLD)

def keyd(d, x, y, s=1.0):
    d.ellipse([x,y-18*s,x+36*s,y+18*s], outline=GOLD, width=int(9*s)); d.line([(x,y),(x-70*s,y)], fill=GOLD, width=int(9*s))
    for o in (-66,-46): d.line([(x+o*s,y),(x+o*s,y+20*s)], fill=GOLD, width=int(8*s))

def b_verse(d, u, D):
    title(d, 'سُورَةُ الْقَصَصِ - ٧٧', size=54)
    L = [('﴿وَابْتَغِ فِيمَا آتَاكَ اللَّهُ', INK), ('الدَّارَ الْآخِرَةَ', INK), ('وَلَا تَنسَ نَصِيبَكَ مِنَ الدُّنْيَا', GREEN), ('وَأَحْسِن كَمَا أَحْسَنَ اللَّهُ إِلَيْكَ', INK), ('وَلَا تَبْغِ الْفَسَادَ فِي الْأَرْضِ﴾', INK)]
    for i, (l, c) in enumerate(L):
        if u > i * D / 6.0: T(d, (480, 280 + i * 185), l, 68, c)

def b_keys(d, u, D):
    title(d, 'قَارُونُ')
    fig(d, 760, 620, 1.4, arms='wide'); crown(d, 760, 620 - 250 * 1.4 + 6, 1.3)
    for i, (x, y) in enumerate(((160, 560), (340, 560), (520, 560), (250, 430), (430, 430), (340, 305))):
        if u > i * D * .06: chest(d, x, y)
    T(d, (340, 650), 'كُنُوزٌ', 56, GOLD)
    if u > D * .42:
        p = ease((u - D * .42) / (D * .5))
        dx = 120 - 120 * p
        for i in range(4):
            x = 190 + i * 170 + dx; y = 1100 + 6 * math.sin(u * 9 + i)
            fig(d, x, y, .85, walk=u * .5, arms='up', face='o')
        yb = y - 225
        d.rounded_rectangle([120 + dx, 870, 790 + dx, 905], 14, fill=(120, 80, 40))
        for i in range(8): keyd(d, 215 + i * 80 + dx, 848 - 18 * (i % 2), .85)
        T(d, (480, 745), 'مَفَاتِيحُ يَثْقُلُ حَمْلُهَا', 56, RED)

def b_naseha(d, u, D):
    title(d, 'نَصِيحَةُ قَوْمِهِ', GREEN)
    fig(d, 760, 1100, 1.25, arms='wide', face='smile'); crown(d, 760, 1100 - 312, 1.15)
    for i in range(3): fig(d, 130 + i * 140, 1100, .9, arms='reach' if i == 2 else 'down', side=1)
    items = (('لَا تَفْرَحْ فَرَحَ الْبَطَرِ', RED), ('ابْتَغِ الدَّارَ الْآخِرَةَ', GREEN), ('وَأَحْسِنْ', BLUE), ('وَلَا تَبْغِ الْفَسَادَ', RED))
    for i, (l, c) in enumerate(items):
        p = ease((u - D * (.04 + .19 * i)) * 1.6)
        if p <= 0: continue
        y = 250 + i * 135; x = 480 - (1 - p) * 900
        d.rounded_rectangle([x - 330, y - 55, x + 330, y + 55], 50, outline=c, width=7); T(d, (x, y), l, 52, c)

def b_kibr(d, u, D):
    T(d, (480, 100), '﴿إِنَّمَا أُوتِيتُهُ', 74, RED); T(d, (480, 210), 'عَلَىٰ عِلْمٍ عِندِي﴾', 74, RED)
    s = 1.8 + .25 * ease(u / D)
    fig(d, 480, 1100, s, arms='up'); crown(d, 480, 1100 - 250 * s + 8, 1.6)
    for i in range(7):
        a = u * 1.2 + i * .9
        sparkle(d, 480 + 330 * math.cos(a), 700 + 250 * math.sin(a), 22)
    if u > D * .55: T(d, (480, 1155), 'نَسِيَ الْمُنْعِمَ سُبْحَانَهُ', 52, BLUE)

def b_zeena(d, u, D):
    title(d, 'خَرَجَ فِي زِينَتِهِ', GOLD)
    x = 120 + 620 * ease(u / (D * .55))
    d.rectangle([x - 140, 540, x + 140, 560], fill=RED)
    fig(d, x, 540, 1.1, arms='wide'); crown(d, x, 540 - 275, 1.0)
    for wx in (x - 100, x + 100):
        d.ellipse([wx - 45, 555, wx + 45, 645], outline=INK, width=9)
        for k in range(4):
            a = u * 5 + k * math.pi / 4
            d.line([(wx - 40 * math.cos(a), 600 - 40 * math.sin(a)), (wx + 40 * math.cos(a), 600 + 40 * math.sin(a))], fill=INK, width=4)
    d.line([(40, 650), (920, 650)], fill=INK, width=5)
    if u > D * .35:
        for i in range(2): fig(d, 620 + i * 160, 1040, .9, arms='reach', side=-1 if i == 0 else 1, face='o')
        T(d, (700, 1100), '«يَا لَيْتَ لَنَا مِثْلَهُ!»', 48, RED)
    if u > D * .68:
        for i in range(2): fig(d, 180 + i * 160, 1040, .9, arms='down')
        T(d, (260, 1100), '«ثَوَابُ اللَّهِ خَيْرٌ»', 48, GREEN)

def b_khasf(d, u, D):
    T(d, (480, 110), '﴿فَخَسَفْنَا بِهِ وَبِدَارِهِ الْأَرْضَ﴾', 58, RED)
    G0 = 800
    p = ease((u - D * .12) / (D * .55))
    sink = 520 * p; shake = 9 * math.sin(u * 40) * (1 if 0 < p < 1 else 0)
    d.rectangle([140 + shake, 450 + sink, 460 + shake, G0 + sink], fill=(235, 200, 110), outline=INK, width=6)
    d.polygon([(120 + shake, 450 + sink), (300 + shake, 300 + sink), (480 + shake, 450 + sink)], fill=GOLD, outline=INK)
    d.rectangle([260 + shake, 640 + sink, 340 + shake, G0 + sink], fill=INK)
    fig(d, 660 + shake, G0 + sink, 1.2, arms='up', face='o'); crown(d, 660 + shake, G0 + sink - 300, 1.1)
    d.rectangle([18, G0, 942, 1198], fill=(130, 90, 55))
    d.ellipse([90, G0 - 25, 800, G0 + 35], fill=(60, 40, 25))
    if 0 < p < 1:
        for i in range(14):
            d.ellipse([110 + i * 50 - 14, G0 - 40 - (u * 90 + i * 37) % 70, 110 + i * 50 + 14, G0 - 12 - (u * 90 + i * 37) % 70], fill=(170, 130, 90))
    if u > D * .62: T(d, (480, 1000), 'لَمْ تَنْفَعْهُ كُنُوزُهُ', 66, 'white')

def b_two(d, u, D):
    title(d, '«نَصِيبَكَ مِنَ الدُّنْيَا»', GREEN)
    d.line([(480, 200), (480, 1090)], fill=GOLD, width=6)
    if u > D * .08:
        T(d, (720, 240), 'الْقَوْلُ الْأَوَّلُ', 50, BLUE); T(d, (720, 330), 'اعْمَلْ لِآخِرَتِكَ', 48)
        fig(d, 720, 800, 1.2, arms='up')
        for i in range(5): sparkle(d, 580 + i * 70, 420 + 14 * math.sin(u * 3 + i), 18)
    if u > D * .28:
        T(d, (720, 880), 'ابْنُ عَبَّاسٍ', 44, BLUE); T(d, (720, 950), 'وَمُجَاهِدٌ', 44, BLUE); T(d, (720, 1020), 'وَاخْتَارَهُ الطَّبَرِيُّ', 40, BLUE)
    if u > D * .46:
        T(d, (240, 240), 'الْقَوْلُ الثَّانِي', 50, RED); T(d, (240, 330), 'تَمَتَّعْ بِالْحَلَالِ', 48)
        fig(d, 330, 800, 1.0)
    if u > D * .6:
        d.ellipse([80, 500, 190, 560], fill=(235, 235, 235), outline=INK, width=4); d.ellipse([105, 490, 165, 530], fill=(180, 100, 40))
        d.polygon([(100, 690), (160, 640), (220, 690)], fill=RED); d.rectangle([115, 690, 205, 780], outline=INK, width=5)
        d.polygon([(110, 420), (140, 390), (170, 390), (200, 420), (180, 440), (175, 425), (175, 480), (135, 480), (135, 425), (130, 440)], fill=BLUE)
    if u > D * .8:
        T(d, (240, 880), 'الْحَسَنُ الْبَصْرِيُّ', 42, RED); T(d, (240, 950), 'وَقَتَادَةُ', 42, RED); T(d, (240, 1020), 'وَذَكَرَهُ ابْنُ كَثِيرٍ', 40, RED)

def b_mizan(d, u, D):
    title(d, 'الْجَمْعُ بَيْنَهُمَا')
    tilt = 90 * ease((u - D * .25) / (D * .35))
    d.polygon([(480, 520), (390, 900), (570, 900)], fill=(120, 80, 40))
    a, b = (170, 500 - tilt), (790, 500 + tilt)
    d.line([a, b], fill=INK, width=16); d.ellipse([455, 475, 505, 525], fill=GOLD)
    for (x, y), label, col in ((b, 'الْآخِرَةُ', GREEN), (a, 'الدُّنْيَا', BLUE)):
        for dx in (-110, 110): d.line([(x, y), (x + dx, y + 200)], fill=INK, width=4)
        d.pieslice([x - 130, y + 140, x + 130, y + 260], 0, 180, fill=col)
        T(d, (x, y + 310), label, 58, col)
    for i in range(6): sparkle(d, b[0] - 70 + i * 28, b[1] + 175 - 25 * (i % 2), 24)
    chest(d, a[0], a[1] + 200, .6)
    if u > D * .1: T(d, (480, 980), 'حَلَالٌ بِلَا إِسْرَافٍ', 54, BLUE)
    if u > D * .42: T(d, (480, 1080), 'وَأَكْبَرُ هَمِّكَ الْآخِرَةُ', 58, GREEN)

def b_final(d, u, D):
    L = ['﴿تِلْكَ الدَّارُ الْآخِرَةُ', 'نَجْعَلُهَا لِلَّذِينَ', 'لَا يُرِيدُونَ عُلُوًّا فِي الْأَرْضِ', 'وَلَا فَسَادًا', 'وَالْعَاقِبَةُ لِلْمُتَّقِينَ﴾']
    for i, l in enumerate(L):
        if u > i * 2.1: T(d, (480, 130 + i * 135), l, 64, GREEN if i == 4 else INK)
    d.polygon([(330, 1150), (630, 1150), (520, 830), (440, 830)], fill=(235, 200, 110))
    d.pieslice([360, 740, 600, 920], 180, 360, fill=GOLD)
    for k in range(7):
        a = math.pi * (1 + (k + .5) / 7)
        d.line([(480 + 140 * math.cos(a), 830 + 110 * math.sin(a)), (480 + (180 + 15 * math.sin(u * 4 + k)) * math.cos(a), 830 + (145 + 15 * math.sin(u * 4 + k)) * math.sin(a))], fill=GOLD, width=8)
    p = ease(u / D)
    fig(d, 420 + 40 * p, 1150 - 200 * p, 1.0 - .4 * p, walk=u)

SC = dict(blank=b_blank, verse=b_verse, keys=b_keys, naseha=b_naseha, kibr=b_kibr, zeena=b_zeena, khasf=b_khasf, two=b_two, mizan=b_mizan, final=b_final)
PTR = dict(keys=[(.05, 760, 420), (.25, 340, 500), (.65, 600, 870)], naseha=[(.08, 800, 260), (.45, 780, 395), (.8, 600, 700)],
           kibr=[(.1, 780, 210), (.6, 620, 800)], zeena=[(.1, 560, 420), (.45, 850, 1150), (.75, 400, 1150)], khasf=[(.15, 520, 600), (.65, 700, 1010)],
           two=[(.1, 800, 330), (.3, 880, 1080), (.5, 330, 340), (.65, 190, 600), (.85, 330, 960)], mizan=[(.1, 260, 950), (.45, 800, 700), (.75, 620, 1090)])

def clock(d, x, y, r, a):
    d.ellipse([x-r, y-r, x+r, y+r], fill=(255,255,255), outline=INK, width=8)
    d.line([(x, y), (x + r*.75*math.sin(a), y - r*.75*math.cos(a))], fill=RED, width=8)
    d.line([(x, y), (x + r*.5*math.sin(a/12), y - r*.5*math.cos(a/12))], fill=INK, width=10)

def mat(d, x, y, s=1.0):
    d.polygon([(x-90*s, y+18*s), (x+90*s, y+18*s), (x+70*s, y-14*s), (x-70*s, y-14*s)], fill=(150,50,55), outline=GOLD)

def b_verse(d, u, D):
    title(d, 'سُورَةُ الْمَاعُونِ', size=58)
    L = [('﴿فَوَيْلٌ لِّلْمُصَلِّينَ', RED), ('الَّذِينَ هُمْ عَن صَلَاتِهِمْ سَاهُونَ', GREEN), ('الَّذِينَ هُمْ يُرَاءُونَ', GREEN), ('وَيَمْنَعُونَ الْمَاعُونَ﴾', GREEN)]
    for i, (l, c) in enumerate(L):
        if u > .3 + i * D / 4.4: T(d, (480, 330 + i * 220), l, 68, c)

def b_stop(d, u, D):
    T(d, (480, 150), '﴿فَوَيْلٌ لِّلْمُصَلِّينَ﴾', 80, RED)
    d.regular_polygon((480, 430, 150), 8, rotation=22, fill=RED, outline=INK)
    T(d, (480, 430), 'لَا تَقِفْ', 62, 'white')
    arrow(d, (480, 610), (480, 790), ease((u - D*.2) / (D*.25)), GREEN, 18)
    if u > D * .45:
        for i, l in enumerate(('سَاهُونَ', 'يُرَاءُونَ', 'يَمْنَعُونَ الْمَاعُونَ')):
            p = ease((u - D*(.45 + .13*i)) * 2)
            if p > 0:
                y = 870 + i * 115
                d.rounded_rectangle([480-260*p, y-50, 480+260*p, y+50], 45, outline=GREEN, width=7)
                if p > .9: T(d, (480, y), l, 58, GREEN)

def b_sahu(d, u, D):
    title(d, '﴿سَاهُونَ﴾', GREEN, size=80)
    if u > D * .05:
        clock(d, 730, 380, 130, u * 2.6); T(d, (330, 380), 'تَأْخِيرُ الْوَقْتِ', 58, RED)
    if u > D * .32:
        for i in range(3):
            h = 190 if i != 1 else 100
            d.rectangle([640 + i*70, 720 - h, 690 + i*70, 720], fill=(200,170,110), outline=INK, width=4)
        T(d, (330, 640), 'نَقْصُ الْأَرْكَانِ وَالشُّرُوطِ', 50, RED)
    if u > D * .55:
        mat(d, 730, 1000); fig(d, 730, 1000, .9, arms='hug', face='o')
        for i, l in enumerate(('$', '?', '!')):
            a = u * 1.8 + i * 2.1
            x, y = 730 + 125 * math.cos(a), 800 + 45 * math.sin(a)
            d.ellipse([x-28, y-28, x+28, y+28], fill=BLUE); T(d, (x, y), l, 40, 'white')
        T(d, (330, 920), 'تَرْكُ الْخُشُوعِ', 58, RED)

def b_anfi(d, u, D):
    title(d, '«عَنْ» لَا «فِي»', size=74)
    d.line([(480, 200), (480, 1060)], fill=GOLD, width=6)
    T(d, (720, 260), '﴿عَن صَلَاتِهِمْ﴾', 56, RED); T(d, (720, 350), 'تَفْرِيطٌ فِيهَا', 52, RED)
    p = ease(u / (D * .8))
    mat(d, 800, 760)
    fig(d, 800 - 190 * p, 760, 1.0, walk=u if p < 1 else None, face='sad')
    if u > D * .3:
        T(d, (240, 260), 'السَّهْوُ فِيهَا', 56, GREEN); T(d, (240, 350), 'يَقَعُ لِلْمُصَلِّي', 52, GREEN)
        mat(d, 240, 760); fig(d, 240, 760, 1.0, arms='hug', face='smile')
    if u > D * .6:
        d.rounded_rectangle([70, 870, 410, 990], 50, fill=GREEN); T(d, (240, 928), 'سُجُودُ السَّهْوِ', 50, 'white')

def b_nifaq(d, u, D):
    T(d, (480, 80), '«تِلْكَ صَلَاةُ الْمُنَافِقِ»', 62, RED)
    s = ease((u - D*.05) / (D*.5))
    sy = 330 + 390 * s
    d.ellipse([160, sy-90, 340, sy+90], fill=(245, 150 - int(60*s), 40))
    d.rectangle([30, 730, 930, 745], fill=(130, 90, 55))
    d.rectangle([30, 746, 930, 860], fill=(215, 190, 150))
    mat(d, 660, 1080, 1.3)
    if u < D * .58:
        fig(d, 660, 1080 + 35, 1.15, arms='down', face='smile')
        d.rectangle([590, 1045, 730, 1090], fill=(120, 80, 40))
        T(d, (270, 950), 'يَرْقُبُ الشَّمْسَ', 56, BLUE)
    else:
        v = u - D * .58
        bob = abs(math.sin(v * 9)) * 70
        fig(d, 660, 1080 + bob * .55, 1.15 - bob / 500, arms='hug', face='o')
        n = min(4, 1 + int(v / max(.4, D * .07)))
        T(d, (270, 950), 'يَنْقُرُهَا: ' + '١٢٣٤'[n-1], 64, RED)
        if u > D * .82: T(d, (270, 1060), 'لَا يَذْكُرُ اللَّهَ إِلَّا قَلِيلًا', 44, INK)

def b_riya(d, u, D):
    title(d, '﴿يُرَاءُونَ﴾', size=80)
    d.polygon([(400, 190), (560, 190), (700, 800), (260, 800)], fill=(248, 232, 170))
    mat(d, 480, 790, 1.4); fig(d, 480, 790, 1.35, arms='hug', face='smile')
    for i, x in enumerate((110, 230, 730, 850)):
        fig(d, x, 1000, .8, arms='up' if math.sin(u*5 + i) > 0 else 'wide', face='o')
    if u > D * .3:
        for i in range(3):
            y = 560 - ((u * 80 + i * 130) % 360)
            heart(d, 180 + i * 20, y + 60, 24); sparkle(d, 790 - i * 15, y + 40, 24)
    if u > D * .55: T(d, (480, 1100), 'لَيْسَ لِوَجْهِ اللَّهِ', 68, RED)

def b_maun(d, u, D):
    title(d, '﴿الْمَاعُونَ﴾', size=80)
    if u > D * .03:
        for k in range(4): d.ellipse([650, 350 - k*30, 790, 390 - k*30], fill=GOLD, outline=INK, width=4)
        T(d, (340, 300), 'الزَّكَاةُ', 70, GREEN)
    if u > D * .32:
        d.line([(120, 640), (200, 500)], fill=(120, 80, 40), width=18); d.polygon([(175, 480), (260, 500), (250, 570), (200, 520)], fill=(110, 115, 130), outline=INK)
        T(d, (175, 700), 'الْفَأْسُ', 52, BLUE)
        d.pieslice([390, 430, 570, 640], 0, 180, fill=(90, 90, 100)); d.rectangle([390, 525, 570, 545], fill=INK)
        for i in range(3): d.arc([420 + i*45, 440 - 10*math.sin(u*4+i), 450 + i*45, 510], 90, 270, fill=(150,150,160), width=6)
        T(d, (480, 700), 'الْقِدْرُ', 52, BLUE)
        d.arc([720, 450, 840, 570], 180, 360, fill=INK, width=7)
        d.polygon([(720, 510), (840, 510), (820, 640), (740, 640)], fill=(150, 100, 55), outline=INK)
        T(d, (780, 700), 'الدَّلْوُ', 52, BLUE)
    if u > D * .66:
        p = .5 + .5 * math.sin(u * 2.5)
        fig(d, 720, 1070, .95, arms='reach', side=-1); fig(d, 240, 1070, .95, arms='reach', side=1)
        x = 570 - 180 * p
        d.pieslice([x-45, 910, x+45, 1000], 0, 180, fill=(90, 90, 100))
        T(d, (480, 1135), 'أَعِنْ وَلَا تَمْنَعْ', 54, GREEN)

def b_link(d, u, D):
    title(d, 'سُورَةٌ وَاحِدَةٌ تَجْمَعُ')
    if u > D * .05:
        fig(d, 790, 560, .7, face='sad'); T(d, (790, 610), 'الْيَتِيمُ', 52, BLUE)
    if u > D * .25:
        fig(d, 170, 560, .9, face='sad', arms='reach', side=1); T(d, (170, 610), 'الْمِسْكِينُ', 52, BLUE)
        d.pieslice([350, 420, 470, 520], 0, 180, fill=(180, 100, 40))
        d.ellipse([360, 450, 460, 485], fill=(225, 180, 100))
    if u > D * .55:
        arrow(d, (480, 680), (720, 800), ease((u - D*.55)*2), GREEN); arrow(d, (480, 680), (240, 800), ease((u - D*.55)*2), GREEN)
        T(d, (720, 870), 'صِلَةٌ بِاللَّهِ', 58, GREEN); T(d, (240, 870), 'إِحْسَانٌ إِلَى الْخَلْقِ', 52, GREEN)
        mat(d, 720, 1100); fig(d, 720, 1100, .65, arms='hug')
        fig(d, 180, 1100, .65, arms='reach', side=1); fig(d, 320, 1100, .55)
        heart(d, 250, 990, 26)

def b_vow(d, u, D):
    title(d, 'عَهْدُ بَدْرٍ', GREEN)
    for i, l in enumerate(('صَلَاتِي فِي وَقْتِهَا', 'وَأُعِينُ جِيرَانِي')):
        p = ease((u - 1.2 - i * 1.6) * 1.5)
        y = 320 + i * 180
        d.rectangle([740, y-45, 830, y+45], outline=INK, width=8)
        if p > 0: d.line([(755, y), (778, y+25)], fill=GREEN, width=18); d.line([(775, y+25), (775+55*p, y+25-70*p)], fill=GREEN, width=18)
        T(d, (400, y), l, 62)
    mat(d, 700, 990, 1.2); fig(d, 700, 990, 1.2, arms='hug')
    fig(d, 330, 1000, 1.0, arms='reach', side=-1); fig(d, 120, 1000, 1.0)
    d.pieslice([190, 850, 280, 930], 0, 180, fill=(90, 90, 100))

SC = dict(blank=b_blank, verse=b_verse, stop=b_stop, sahu=b_sahu, anfi=b_anfi, nifaq=b_nifaq, riya=b_riya, maun=b_maun, link=b_link, vow=b_vow)
PTR = dict(stop=[(.05, 660, 500), (.45, 760, 890), (.6, 760, 1005), (.75, 760, 1120)], sahu=[(.08, 560, 440), (.35, 560, 720), (.6, 520, 980)],
           anfi=[(.05, 880, 390), (.35, 400, 390), (.65, 400, 1000)], nifaq=[(.05, 380, 420), (.4, 500, 990), (.65, 450, 1020)],
           riya=[(.1, 640, 700), (.55, 760, 1140)], maun=[(.05, 500, 370), (.33, 260, 750), (.5, 560, 750), (.68, 760, 1150)],
           link=[(.08, 900, 660), (.28, 300, 660), (.6, 860, 920), (.8, 420, 920)])

def signpost(d, x, y, s=1.0):
    d.rectangle([x-9*s, y-200*s, x+9*s, y], fill=(120,80,40))
    d.polygon([(x+90*s, y-210*s), (x-60*s, y-210*s), (x-100*s, y-175*s), (x-60*s, y-140*s), (x+90*s, y-140*s)], fill=GREEN, outline=INK)
    T(d, (x-2*s, y-177*s), 'الْحَقُّ', int(44*s), 'white')

def heartlock(d, x, y, s, open_):
    heart(d, x, y, s)
    lift = 30 * open_
    d.arc([x-32, y-s*.35-55-lift, x+32, y-s*.35+15-lift], 180, 360, fill=INK, width=14)
    d.rounded_rectangle([x-48, y-s*.35-20, x+48, y+s*.3], 12, fill=GOLD, outline=INK, width=4)
    d.ellipse([x-10, y-10, x+10, y+10], fill=INK)

def b_verse(d, u, D):
    T(d, (480, 80), 'الْقَصَصُ - ٥٦', 44, GOLD)
    L = [('﴿إِنَّكَ لَا تَهْدِي مَنْ أَحْبَبْتَ', RED), ('وَلَٰكِنَّ اللَّهَ يَهْدِي مَن يَشَاءُ', INK), ('وَهُوَ أَعْلَمُ بِالْمُهْتَدِينَ﴾', INK)]
    for i, (l, c) in enumerate(L):
        if u > .3 + i * D * .2: T(d, (480, 230 + i * 150), l, 64, c)
    if u > D * .68:
        d.line([(120, 690), (840, 690)], fill=GOLD, width=6)
        T(d, (480, 770), 'الشُّورَى - ٥٢', 44, GOLD)
        T(d, (480, 900), '﴿وَإِنَّكَ لَتَهْدِي', 70, GREEN); T(d, (480, 1040), 'إِلَىٰ صِرَاطٍ مُّسْتَقِيمٍ﴾', 70, GREEN)

def b_bayan(d, u, D):
    title(d, 'هِدَايَةُ الْبَيَانِ وَالْإِرْشَادِ', GREEN, size=60)
    d.polygon([(250, 1100), (710, 1100), (540, 420), (420, 420)], fill=(235, 200, 110))
    d.pieslice([390, 330, 570, 510], 180, 360, fill=GOLD)
    signpost(d, 760, 760, 1.25)
    for i in range(3):
        p = ease((u - D * (.1 + .18 * i)) / (D * .4))
        fig(d, 280 + i * 160 + (480 - (280 + i * 160)) * p * .55, 1090 - 420 * p, .85 - .35 * p, walk=u if 0 < p < 1 else None)
    if u > D * .6: T(d, (200, 330), 'دَلَالَةٌ', 70, BLUE); T(d, (200, 440), 'وَتَبْيِينٌ', 70, BLUE)

def b_tawfiq(d, u, D):
    title(d, 'هِدَايَةُ التَّوْفِيقِ', BLUE, size=70)
    o = ease((u - D * .45) / (D * .25))
    if u > D * .3:
        d.polygon([(380, 200), (580, 200), (720, 700), (240, 700)], fill=(250, 236, 180))
    heartlock(d, 480, 640, 200, o)
    if o > .9:
        for i in range(9):
            a = u + i * .7; sparkle(d, 480 + 300 * math.cos(a), 640 + 240 * math.sin(a), 22)
    if u > D * .7: T(d, (480, 1000), 'بِيَدِ اللَّهِ وَحْدَهُ', 90, GREEN)

def b_sabab(d, u, D):
    title(d, 'سَبَبُ النُّزُولِ', size=66)
    L = ['«يَا عَمِّ، قُلْ:', 'لَا إِلَٰهَ إِلَّا اللَّهُ،', 'كَلِمَةً أَشْهَدُ لَكَ', 'بِهَا عِنْدَ اللَّهِ»']
    for i, l in enumerate(L):
        if u > D * (.08 + .1 * i): T(d, (480, 260 + i * 140), l, 74, GREEN if i == 1 else INK)
    d.rectangle([445, 900, 515, 1080], fill=(245, 225, 180), outline=INK, width=4); d.line([(480, 900), (480, 870)], fill=INK, width=5)
    k = 1 - .8 * ease((u - D * .55) / (D * .3))
    h = (60 + 8 * math.sin(u * 11)) * k
    d.ellipse([480 - 22 * k, 870 - h, 480 + 22 * k, 872], fill=(245, 140, 30))
    T(d, (480, 1140), 'مُتَّفَقٌ عَلَيْهِ', 40, (110, 90, 70))

def b_ard(d, u, D):
    title(d, '﴿أَعْلَمُ بِالْمُهْتَدِينَ﴾', GREEN, size=68)
    for x in (260, 700):
        d.ellipse([x - 120, 260, x + 30, 370], fill=(150, 165, 190)); d.ellipse([x - 40, 230, x + 120, 370], fill=(150, 165, 190))
        for i in range(8):
            y = 390 + (u * 300 + i * 83) % 380
            d.line([(x - 100 + i * 28, y), (x - 108 + i * 28, y + 30)], fill=BLUE, width=6)
    d.rectangle([480, 860, 920, 960], fill=(120, 80, 45))
    for i in range(7): d.ellipse([55 + i * 55, 850 + (i % 2) * 25, 135 + i * 55, 950], fill=(140, 140, 145), outline=INK, width=4)
    g = ease((u - D * .2) / (D * .6))
    for x in (570, 700, 830):
        d.line([(x, 862), (x, 862 - 190 * g)], fill=GREEN, width=12)
        for sd in (-1, 1): d.ellipse([x + (0 if sd > 0 else -60 * g), 862 - 160 * g, x + (60 * g if sd > 0 else 0), 862 - 120 * g], fill=GREEN)
    if u > D * .55: T(d, (480, 1070), 'بِعِلْمٍ وَحِكْمَةٍ', 76, GOLD)

def b_you(d, u, D):
    title(d, 'مَا الَّذِي عَلَيْكَ؟', size=68)
    for i, (l, c) in enumerate((('بَيِّنْ بِالْحِكْمَةِ وَالرِّفْقِ', BLUE), ('وَادْعُ اللَّهَ لَهُ', GREEN), ('وَلَا تَيْأَسْ', RED))):
        p = ease((u - D * .28 * i) * 1.6)
        if p <= 0: continue
        x = 480 - (1 - p) * 900; y = 270 + i * 160
        d.rounded_rectangle([x - 350, y - 60, x + 350, y + 60], 55, outline=c, width=7); T(d, (x, y), l, 58, c)
    fig(d, 700, 1100, 1.25, arms='up' if u > D * .3 else 'reach', side=-1)
    fig(d, 260, 1100, 1.25, face='smile' if u > D * .65 else 'sad')
    if u > D * .3:
        for i in range(3): sparkle(d, 700 + (i - 1) * 90, 740 - ((u * 70 + i * 60) % 130), 20)

def b_sum(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    T(d, (720, 280), 'الْبَيَانُ', 70, BLUE); T(d, (240, 280), 'التَّوْفِيقُ', 70, GREEN)
    d.line([(480, 220), (480, 1080)], fill=GOLD, width=6)
    signpost(d, 720, 760, 1.5)
    if u > 1.2: heartlock(d, 240, 640, 140, ease((u - 2) / 1.5))
    if u > .5: T(d, (720, 890), 'نَدُلُّ', 68, BLUE)
    if u > 2: T(d, (240, 890), 'اللَّهُ يُوَفِّقُ', 62, GREEN)

SC = dict(blank=b_blank, verse=b_verse, bayan=b_bayan, tawfiq=b_tawfiq, sabab=b_sabab, ard=b_ard, you=b_you, sum=b_sum)
PTR = dict(bayan=[(.1, 800, 640), (.4, 640, 1100), (.75, 260, 560)], tawfiq=[(.1, 800, 200), (.4, 580, 700), (.75, 800, 1050)],
           sabab=[(.1, 780, 450), (.45, 800, 700), (.75, 600, 1000)], ard=[(.1, 420, 920), (.4, 860, 800), (.7, 760, 1100)],
           you=[(.05, 850, 340), (.35, 800, 500), (.65, 750, 660)])

def house(d, x, y, s=1.0, col=(214,160,90)):
    d.rectangle([x-50*s, y-70*s, x+50*s, y], fill=col, outline=INK, width=4)
    d.polygon([(x-64*s, y-70*s), (x, y-130*s), (x+64*s, y-70*s)], fill=(150,60,45), outline=INK)
    d.rectangle([x-14*s, y-40*s, x+14*s, y], fill=(90,55,35))

def cross(d, x, y, r, p):
    if p <= 0: return
    arrow_w = 20
    d.line([(x-r, y-r), (x-r+2*r*min(1,p*2), y-r+2*r*min(1,p*2))], fill=RED, width=arrow_w)
    if p > .5: d.line([(x+r, y-r), (x+r-2*r*(p-.5)*2, y-r+2*r*(p-.5)*2)], fill=RED, width=arrow_w)

def b_verse5(d, u, D):
    T(d, (480, 90), 'الْإِسْرَاءُ - ١٦', 46, GOLD)
    L = [('﴿وَإِذَا أَرَدْنَا أَن نُّهْلِكَ قَرْيَةً', INK), ('أَمَرْنَا مُتْرَفِيهَا', RED), ('فَفَسَقُوا فِيهَا', RED), ('فَحَقَّ عَلَيْهَا الْقَوْلُ', INK), ('فَدَمَّرْنَاهَا تَدْمِيرًا﴾', INK)]
    for i, (l, c) in enumerate(L):
        if u > .2 + i * D * .15: T(d, (480, 270 + i * 180), l, 76, c)

def b_fahsha(d, u, D):
    title(d, 'هَلْ أَمَرَهُمْ بِالْفِسْقِ؟', RED, size=64)
    T(d, (480, 330), 'أَمَرَهُمْ بِالْفِسْقِ', 80, (110,90,70))
    cross(d, 480, 340, 130, ease((u - D*.12) / (D*.18)))
    if u > D*.35:
        T(d, (480, 640), '﴿إِنَّ اللَّهَ', 100, GREEN)
        T(d, (480, 800), 'لَا يَأْمُرُ بِالْفَحْشَاءِ﴾', 90, GREEN)
        d.rounded_rectangle([70, 540, 890, 900], 40, outline=GOLD, width=8)
        T(d, (480, 970), 'الْأَعْرَافُ - ٢٨', 42, GOLD)
        for i in range(6): sparkle(d, 120 + i*145, 1070 + 20*math.sin(u*4+i), 22)

def b_taah(d, u, D):
    title(d, 'أَمَرْنَاهُمْ بِالطَّاعَةِ', GREEN, size=68)
    T(d, (480, 230), '«أَمَرْتُهُ فَعَصَانِي»', 66, BLUE)
    d.polygon([(560, 1100), (920, 1100), (800, 520), (700, 520)], fill=(190,225,170))
    T(d, (750, 460), 'الطَّاعَةُ', 60, GREEN)
    d.polygon([(40, 1100), (400, 1100), (260, 520), (160, 520)], fill=(225,185,175))
    T(d, (210, 460), 'الْفِسْقُ', 60, RED)
    arrow(d, (500, 800), (700, 700), ease((u-D*.15)/(D*.2)), GREEN, 14)
    p = ease((u - D*.45) / (D*.4))
    fig(d, 480 - 270*p, 1090 - 120*p, 1.35, walk=u if 0 < p < 1 else None, face='smile' if p < 1 else 'sad')

def b_qadar(d, u, D):
    title(d, 'قَوْلَانِ آخَرَانِ', BLUE, size=68)
    T(d, (480, 250), 'أَمْرٌ قَدَرِيٌّ لَا شَرْعِيٌّ', 68, INK)
    T(d, (480, 350), 'قَدَّرَهُ عَلَيْهِمْ بِمَا اسْتَحَقُّوهُ', 46, (110,90,70))
    d.line([(120, 440), (840, 440)], fill=GOLD, width=6)
    if u > D*.45:
        T(d, (480, 540), '﴿أَمَرْنَا﴾: أَكْثَرْنَا', 70, RED)
        T(d, (480, 650), 'قِرَاءَةُ يَعْقُوبَ: ﴿آمَرْنَا﴾', 50, GREEN)
        n = int(min(12, (u - D*.45) / (D*.04)))
        for i in range(n): fig(d, 120 + (i % 6)*145, 870 + (i//6)*250, .72, face='smile')

def b_mutraf(d, u, D):
    title(d, '﴿مُتْرَفِيهَا﴾', RED, size=72)
    T(d, (480, 230), 'أَهْلُ النَّعْمَةِ الَّذِينَ أَبْطَرَتْهُمْ', 56)
    d.rectangle([560, 390, 900, 700], fill=(235,205,140), outline=INK, width=5)
    for x in range(590, 900, 90): d.rounded_rectangle([x, 450, x+50, 540], 24, fill=(90,140,190), outline=INK, width=3)
    d.polygon([(540, 390), (730, 290), (920, 390)], fill=GOLD, outline=INK)
    fig(d, 640, 1010, 1.5, face='smile', arms='wide')
    crown(d, 640, 1010 - 1.5*255, 1.0)
    chest(d, 840, 990, 1.0)
    for i in range(3):
        p = ease((u - D*(.35 + .1*i)) / (D*.3))
        if p > 0: fig(d, -80 + (460 - i*150 + 80)*p, 1100, .9, walk=u if p < 1 else None)
    if u > D*.7: T(d, (270, 560), 'وَالنَّاسُ', 60, BLUE); T(d, (270, 660), 'يَتْبَعُونَهُمْ', 60, BLUE)

def b_haqq(d, u, D):
    title(d, 'لَا هَلَاكَ قَبْلَ الْبَلَاغِ', GREEN, size=62)
    T(d, (480, 230), '﴿وَمَا كُنَّا مُعَذِّبِينَ', 64, BLUE)
    T(d, (480, 340), 'حَتَّىٰ نَبْعَثَ رَسُولًا﴾', 64, BLUE)
    for i, (l, c) in enumerate((('بَلَاغٌ', GREEN), ('إِصْرَارٌ', (200,110,20)), ('هَلَاكٌ', RED))):
        x = 760 - i*280
        if u > D*(.2 + .2*i):
            d.rounded_rectangle([x-110, 480, x+110, 600], 40, outline=c, width=8); T(d, (x, 540), l, 60, c)
            if i: arrow(d, (x+170, 540), (x+112, 540), 1, INK, 10)
    f = ease((u - D*.68) / (D*.25))
    for i in range(5):
        x = 180 + i*150
        house(d, x, 960 + f*(60 + 25*(i % 3)), 1.1*(1 - .25*f), (214,160,90) if f < .3 else (150,140,135))
    if f > .1:
        for i in range(34):
            x=110+(i*173)%740; y=1020+(i*61)%110; r=12+(i*7)%18
            d.polygon([(x-r,y+r*.6),(x-r*.3,y-r*.7),(x+r,y-r*.2),(x+r*.6,y+r*.7)], fill=(155,140,125), outline=INK)

def b_zaynab(d, u, D):
    title(d, 'إِذَا كَثُرَ الْخَبَثُ', RED, size=70)
    T(d, (480, 260), '«أَنَهْلِكُ وَفِينَا الصَّالِحُونَ؟»', 62, BLUE)
    if u > D*.35: T(d, (480, 390), '«نَعَمْ، إِذَا كَثُرَ الْخَبَثُ»', 66, RED)
    T(d, (480, 490), 'مُتَّفَقٌ عَلَيْهِ', 40, (110,90,70))
    g = ease((u - D*.4) / (D*.5))
    for i in range(14):
        if i / 14 < g:
            x = 100 + (i*197) % 760; y = 660 + (i*131) % 380
            d.ellipse([x-90, y-55, x+90, y+55], fill=(150,135,150))
    for i, x in enumerate((180, 390, 600, 800)):
        fig(d, x, 1100, 1.0, face='smile' if g < .5 else 'sad', arms='down')

def b_muslih(d, u, D):
    title(d, 'الْمُصْلِحُونَ', GREEN, size=76)
    T(d, (480, 250), '﴿وَمَا كَانَ رَبُّكَ لِيُهْلِكَ الْقُرَىٰ', 54)
    T(d, (480, 350), 'بِظُلْمٍ وَأَهْلُهَا مُصْلِحُونَ﴾', 60, GREEN)
    T(d, (480, 440), 'هُودٌ - ١١٧', 40, GOLD)
    for i in range(4): house(d, 180 + i*200, 760, 1.2)
    p = ease((u - D*.4) / (D*.35))
    if p > 0: d.arc([60, 760 - 280*p, 900, 760 + 280*p], 180, 360, fill=GOLD, width=14)
    fig(d, 660, 1100, 1.25, arms='reach', side=-1)
    fig(d, 420, 1100, 1.25, face='smile' if u > D*.5 else 'sad')
    if u > D*.6:
        for i in range(5): sparkle(d, 160 + i*160, 860 - (u*40 + i*30) % 90, 20)

def b_sum5(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('اللَّهُ لَا يَأْمُرُ بِالْفَحْشَاءِ', GREEN), ('أَمَرَهُمْ بِالطَّاعَةِ فَفَسَقُوا', BLUE), ('لَا هَلَاكَ قَبْلَ الْبَلَاغِ', INK), ('وَالْإِصْلَاحُ أَمَانٌ', (200,110,20)))):
        p = ease((u - D*.14*i) * 1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-390, y-75, x+390, y+75], 60, outline=c, width=8); T(d, (x, y), l, 56, c)

SC = dict(blank=b_blank, verse=b_verse5, fahsha=b_fahsha, taah=b_taah, qadar=b_qadar, mutraf=b_mutraf, haqq=b_haqq, zaynab=b_zaynab, muslih=b_muslih, sum=b_sum5)
PTR = dict(fahsha=[(.1, 680, 400), (.45, 800, 720), (.75, 780, 850)], taah=[(.1, 800, 260), (.4, 760, 720), (.75, 300, 900)],
           qadar=[(.1, 860, 270), (.5, 830, 560), (.75, 800, 950)], mutraf=[(.1, 800, 260), (.45, 700, 800), (.75, 420, 1050)],
           haqq=[(.1, 800, 350), (.4, 830, 580), (.7, 700, 930)], muslih=[(.1, 800, 380), (.45, 700, 700), (.75, 720, 960)],
           zaynab=[(.1, 820, 300), (.4, 800, 420), (.75, 600, 900)])
def qmark(d, x, y, s, col=(150,120,90)):
    d.text((x, y), '؟', font=FB(s), fill=col, anchor='mm', direction='rtl', language='ar')

def b_verse6(d, u, D):
    T(d, (480, 90), 'الْأَنْعَامُ - ٨٢', 46, GOLD)
    L = [('﴿الَّذِينَ آمَنُوا', INK), ('وَلَمْ يَلْبِسُوا إِيمَانَهُم بِظُلْمٍ', RED), ('أُولَٰئِكَ لَهُمُ الْأَمْنُ', GREEN), ('وَهُم مُّهْتَدُونَ﴾', GREEN)]
    for i, (l, c) in enumerate(L):
        if u > .2 + i * D * .18: T(d, (480, 300 + i * 210), l, 76, c)

def b_shaqq(d, u, D):
    title(d, 'هَلِ الظُّلْمُ كُلُّ ذَنْبٍ؟', RED, size=64)
    T(d, (480, 300), '«أَيُّنَا لَا يَظْلِمُ نَفْسَهُ؟»', 76, BLUE)
    heart(d, 480, 720, 170)
    w = 10*math.sin(u*3)
    d.line([(480, 600), (440+w, 690), (510, 750), (470, 860)], fill=(250,249,245), width=14)
    for i in range(6):
        if u > D*.1 + i*.5:
            a = i*math.pi/3 + u*.4; qmark(d, 480+320*math.cos(a), 740+270*math.sin(a), 100)

def b_bayan6(d, u, D):
    title(d, 'الْبَيَانُ النَّبَوِيُّ', GREEN, size=68)
    T(d, (480, 260), '«لَيْسَ ذَلِكَ، إِنَّمَا هُوَ الشِّرْكُ»', 66, RED)
    d.line([(120, 370), (840, 370)], fill=GOLD, width=6)
    if u > D*.4:
        T(d, (480, 450), 'أَلَمْ تَسْمَعُوا مَا قَالَ لُقْمَانُ؟', 50, (110,90,70))
        T(d, (480, 600), '﴿يَا بُنَيَّ لَا تُشْرِكْ بِاللَّهِ', 64, BLUE)
    if u > D*.55:
        T(d, (480, 740), 'إِنَّ الشِّرْكَ لَظُلْمٌ عَظِيمٌ﴾', 70, BLUE)
        d.rounded_rectangle([70, 520, 890, 830], 40, outline=GOLD, width=8)
        T(d, (480, 900), 'لُقْمَانُ - ١٣', 42, GOLD)
        T(d, (480, 1050), 'مُتَّفَقٌ عَلَيْهِ', 44, (110,90,70))

def glass(d, x, water, mix):
    d.polygon([(x-130, 480), (x+130, 480), (x+100, 900), (x-100, 900)], fill=(240,246,250))
    col = tuple(int(a+(b-a)*mix) for a, b in zip(water, (90,75,100)))
    d.polygon([(x-119, 580), (x+119, 580), (x+97, 895), (x-97, 895)], fill=col)
    d.line([(x-130, 480), (x-100, 900), (x+100, 900), (x+130, 480)], fill=INK, width=8)

def b_labs(d, u, D):
    title(d, '﴿يَلْبِسُوا﴾: يَخْلِطُوا', RED, size=66)
    m = ease((u - D*.35) / (D*.35))
    glass(d, 700, (120,195,240), 0); glass(d, 260, (120,195,240), m)
    if D*.2 < u < D*.55:
        y = 260 + 340*((u*1.2) % 1)
        d.ellipse([240, y, 280, y+50], fill=(50,30,60))
    T(d, (700, 990), 'تَوْحِيدٌ صَافٍ', 56, GREEN)
    if m > .3: T(d, (260, 990), 'خَلْطٌ بِالشِّرْكِ', 56, RED)
    for i in range(3): sparkle(d, 620+i*80, 420 - 14*math.sin(u*4+i), 20)

def b_siyaq(d, u, D):
    title(d, 'سِيَاقُ الْآيَةِ', BLUE, size=68)
    d.rounded_rectangle([60, 180, 900, 620], 40, fill=(30,40,80))
    for i in range(26):
        x = 100+(i*187)%760; y = 210+(i*97)%370
        sparkle(d, x, y, 7+3*math.sin(u*3+i), (255,240,180))
    d.ellipse([160, 270, 300, 410], fill=(240,240,225)); d.ellipse([205, 250, 345, 390], fill=(30,40,80))
    d.ellipse([620, 390, 780, 550], fill=(250,180,50))
    T(d, (480, 680), 'تَغِيبُ كُلُّهَا.. فَلَيْسَتْ رَبًّا', 56, INK)
    if u > D*.45:
        T(d, (480, 840), '﴿فَأَيُّ الْفَرِيقَيْنِ أَحَقُّ بِالْأَمْنِ', 56, GREEN)
        T(d, (480, 950), 'إِن كُنتُمْ تَعْلَمُونَ﴾', 60, GREEN)
        T(d, (480, 1050), 'الْأَنْعَامُ - ٨١', 40, GOLD)

def b_aman(d, u, D):
    title(d, 'الْأَمْنُ وَالْهِدَايَةُ', GREEN, size=72)
    T(d, (480, 260), 'تَوْحِيدٌ أَكْمَلُ = أَمْنٌ أَتَمُّ', 60, BLUE)
    d.rounded_rectangle([140, 360, 260, 1000], 40, outline=INK, width=6)
    g = .25 + .72*ease((u - D*.2) / (D*.6))
    d.rounded_rectangle([150, 990 - 620*g, 250, 990], 30, fill=(70,170,100))
    T(d, (200, 1070), 'الْأَمْنُ', 56, GREEN)
    d.polygon([(420, 1100), (880, 1100), (700, 520), (600, 520)], fill=(235,200,110))
    d.pieslice([560, 430, 740, 610], 180, 360, fill=GOLD)
    p = ease((u - D*.15) / (D*.7))
    fig(d, 650, 1085 - 360*p, 1.2 - .45*p, walk=u if 0 < p < 1 else None)

def b_tawba(d, u, D):
    title(d, 'وَبَاقِي الذُّنُوبِ؟', BLUE, size=68)
    T(d, (480, 260), '﴿وَمَن يَعْمَلْ سُوءًا أَوْ يَظْلِمْ نَفْسَهُ', 52)
    T(d, (480, 370), 'ثُمَّ يَسْتَغْفِرِ اللَّهَ', 60, GREEN)
    T(d, (480, 480), 'يَجِدِ اللَّهَ غَفُورًا رَّحِيمًا﴾', 60, GREEN)
    T(d, (480, 570), 'النِّسَاءُ - ١١٠', 40, GOLD)
    for i in range(18):
        x = 130+(i*149)%700; y = 620+(u*260+i*71)%300
        d.line([(x, y), (x-5, y+30)], fill=(100,160,220), width=7)
    p = ease((u - D*.55) / (D*.3))
    fig(d, 480, 1120, 1.4, face='smile' if p > .5 else 'sad', arms='up')
    for i in range(int(8*(1-p))):
        x = 420+(i*53)%130; y = 930+(i*67)%160
        d.ellipse([x, y, x+18, y+14], fill=(120,100,90))
    if p > .8:
        for i in range(6): sparkle(d, 480+200*math.cos(i+u), 900+170*math.sin(i+u), 22)

def b_sum6(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('الظُّلْمُ هُنَا: الشِّرْكُ', RED), ('الْقُرْآنُ يُفَسِّرُ بَعْضُهُ بَعْضًا', BLUE), ('وَالسُّنَّةُ تُبَيِّنُ الْقُرْآنَ', INK), ('وَلِكُلِّ ذَنْبٍ تَوْبَةٌ', GREEN))):
        p = ease((u - D*.14*i) * 1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-390, y-75, x+390, y+75], 60, outline=c, width=8); T(d, (x, y), l, 56, c)

SC = dict(blank=b_blank, verse=b_verse6, shaqq=b_shaqq, bayan=b_bayan6, labs=b_labs, siyaq=b_siyaq, aman=b_aman, tawba=b_tawba, sum=b_sum6)
PTR = dict(shaqq=[(.1, 800, 330), (.45, 620, 760), (.75, 800, 1000)], bayan=[(.1, 820, 300), (.45, 820, 640), (.75, 780, 800)],
           labs=[(.1, 800, 600), (.45, 340, 700), (.75, 800, 800)], siyaq=[(.1, 760, 470), (.45, 800, 870), (.75, 700, 990)],
           aman=[(.1, 800, 300), (.45, 270, 600), (.75, 720, 800)], tawba=[(.1, 800, 400), (.45, 780, 500), (.75, 560, 950)])
def b_verse7(d, u, D):
    T(d, (480, 90), 'الْبَقَرَةُ - ١٨٧', 46, GOLD)
    L = [('﴿وَكُلُوا وَاشْرَبُوا', INK), ('حَتَّىٰ يَتَبَيَّنَ لَكُمُ', INK), ('الْخَيْطُ الْأَبْيَضُ', BLUE), ('مِنَ الْخَيْطِ الْأَسْوَدِ', INK), ('مِنَ الْفَجْرِ﴾', RED)]
    for i, (l, c) in enumerate(L):
        if u > .2 + i*D*.15: T(d, (480, 270 + i*180), l, 78, c)

def thread(d, y, col, u, ph, x0=170, x1=790):
    p = [(x, y + 16*math.sin(x/55 + ph + u*1.5)) for x in range(x0, x1, 10)]
    d.line(p, fill=INK, width=20, joint='curve'); d.line(p, fill=col, width=13, joint='curve')

def b_wisada(d, u, D):
    title(d, 'خَيْطَانِ تَحْتَ الْوِسَادَةِ', BLUE, size=62)
    d.rounded_rectangle([60, 180, 900, 560], 40, fill=(30,40,80))
    d.ellipse([700, 220, 800, 320], fill=(240,240,225)); d.ellipse([735, 205, 835, 305], fill=(30,40,80))
    for i in range(16): sparkle(d, 100+(i*187)%560, 210+(i*97)%300, 7+3*math.sin(u*3+i), (255,240,180))
    lift = 130*ease((u - D*.45)/(D*.2))
    thread(d, 910, (245,245,245), u, 0); thread(d, 970, (40,35,35), u, 2)
    d.rounded_rectangle([190, 700-lift, 770, 920-lift], 100, fill=(225,205,240), outline=INK, width=6)
    d.arc([260, 740-lift, 700, 870-lift], 20, 160, fill=(150,120,180), width=8)
    if u > D*.68:
        T(d, (480, 1090), 'لَا يَسْتَبِينُ لَهُ شَيْءٌ!', 58, RED)
        for i, x in enumerate((110, 850)): qmark(d, x, 760 + 20*math.sin(u*3+i), 130)

def b_bayan7(d, u, D):
    title(d, 'الْبَيَانُ النَّبَوِيُّ', GREEN, size=68)
    T(d, (480, 250), '«إِنَّمَا ذَلِكَ سَوَادُ اللَّيْلِ', 66)
    T(d, (480, 360), 'وَبَيَاضُ النَّهَارِ»', 66)
    p = ease((u - D*.15)/(D*.6))
    d.rectangle([60, 450, 900, 960], fill=(25,30,60))
    hy = 800
    d.rectangle([60, hy - 190*p, 900, hy], fill=(255,225,170))
    d.rectangle([60, hy, 900, 960], fill=(30,25,30))
    for i in range(12): sparkle(d, 100+(i*137)%760, 480+(i*61)%110, 8, (255,240,180))
    d.rectangle([60, 450, 900, 960], outline=INK, width=6)
    T(d, (480, 1040), 'مُتَّفَقٌ عَلَيْهِ', 44, (110,90,70))

def b_minfajr(d, u, D):
    title(d, '﴿مِنَ الْفَجْرِ﴾', RED, size=84)
    T(d, (480, 300), 'كَلِمَتَانِ كَشَفَتَا الْمَعْنَى', 58, BLUE)
    thread(d, 500, (245,245,245), u, 0); thread(d, 570, (40,35,35), u, 2)
    cross(d, 480, 535, 110, ease((u - D*.2)/(D*.2)))
    if u > D*.45:
        arrow(d, (480, 680), (480, 800), 1, GOLD, 14)
        d.pieslice([320, 850, 640, 1170], 180, 360, fill=(250,180,50))
        for i in range(9):
            a = math.pi + i*math.pi/8
            d.line([(480+185*math.cos(a), 1010+185*math.sin(a)), (480+(250+15*math.sin(u*5+i))*math.cos(a), 1010+(250+15*math.sin(u*5+i))*.75*math.sin(a))], fill=GOLD, width=10)
        d.line([(100, 1012), (860, 1012)], fill=INK, width=8)
        T(d, (480, 1100), 'النَّهَارُ مِنَ اللَّيْلِ', 58, INK)

def b_fajr(d, u, D):
    title(d, 'الْفَجْرُ فَجْرَانِ', BLUE, size=72)
    for y0, sadiq in ((200, False), (660, True)):
        d.rectangle([60, y0, 900, y0+340], fill=(25,30,60))
        for i in range(10): sparkle(d, 100+(i*137)%760, y0+30+(i*53)%140, 7, (255,240,180))
        p = ease((u - (D*.4 if sadiq else D*.08))/(D*.3))
        if p > 0:
            if sadiq: d.rectangle([480-420*p, y0+250-45*p, 480+420*p, y0+280], fill=(255,215,150))
            else: d.polygon([(440, y0+280), (520, y0+280), (490, y0+280-240*p), (470, y0+280-240*p)], fill=(190,195,215))
        d.rectangle([60, y0+280, 900, y0+340], fill=(30,25,30))
    T(d, (480, 595), 'الْكَاذِبُ: ضَوْءٌ مُسْتَطِيلٌ لِأَعْلَى', 48, (110,90,70))
    T(d, (480, 1060), 'الصَّادِقُ: يَنْتَشِرُ فِي الْأُفُقِ', 52, GREEN)

def minaret(d, x, y, u):
    d.rectangle([x-55, y-420, x+55, y], fill=(225,205,160), outline=INK, width=5)
    d.rectangle([x-80, y-450, x+80, y-415], fill=(180,140,90), outline=INK, width=4)
    d.rectangle([x-38, y-530, x+38, y-450], fill=(225,205,160), outline=INK, width=4)
    d.pieslice([x-48, y-590, x+48, y-490], 180, 360, fill=(25,120,65), outline=INK)
    for i in range(3):
        r = 100 + ((u*90 + i*60) % 180)
        d.arc([x-r, y-500-r, x+r, y-500+r], 140, 220, fill=GOLD, width=8)

def b_adhan(d, u, D):
    title(d, 'أَذَّنَ الْفَجْرُ: أَمْسِكْ', RED, size=68)
    minaret(d, 760, 900, u)
    T(d, (330, 330), '«اللَّهُ أَكْبَرُ»', 92, GREEN)
    d.rectangle([90, 800, 520, 840], fill=(120,80,45))
    for x in (110, 480): d.rectangle([x, 840, x+20, 960], fill=(120,80,45))
    d.ellipse([130, 740, 310, 805], fill=(240,240,235), outline=INK, width=4)
    for i in range(3): d.ellipse([160+i*40, 730, 200+i*40, 775], fill=(120,60,30), outline=INK, width=3)
    glass_x = 420
    d.polygon([(glass_x-45, 650), (glass_x+45, 650), (glass_x+35, 800), (glass_x-35, 800)], fill=(150,205,240), outline=INK)
    cross(d, 300, 720, 160, ease((u - D*.35)/(D*.2)))
    if u > D*.55: T(d, (480, 1060), 'يُمْنَعُ الْأَكْلُ وَالشُّرْبُ', 72, RED)

def b_mouth(d, u, D):
    title(d, 'وَاللُّقْمَةُ الَّتِي فِي الْفَمِ؟', BLUE, size=60)
    T(d, (480, 270), 'أَخْرِجْهَا', 110, GREEN)
    if u > D*.4: T(d, (480, 420), 'وَلَا تَبْتَلِعْهَا', 90, RED)
    fig(d, 620, 1100, 2.1, face='o', arms='down')
    p = ease((u - D*.15)/(D*.3))
    x = 620 - 340*p; y = 1100 - 2.1*172 + 250*p*p
    d.ellipse([x-32, y-24, x+32, y+24], fill=(160,100,50), outline=INK, width=4)
    d.ellipse([200, 960, 370, 1020], fill=(240,240,235), outline=INK, width=4)

def b_iftar(d, u, D):
    title(d, 'وَكَذَلِكَ عِنْدَ الْمَغْرِبِ', GREEN, size=62)
    T(d, (480, 250), '﴿ثُمَّ أَتِمُّوا الصِّيَامَ إِلَى اللَّيْلِ﴾', 58, BLUE)
    d.rectangle([60, 360, 900, 800], fill=(235,140,90))
    s = ease(u/(D*.6))
    y = 480 + 300*s
    d.ellipse([370, y-110, 590, y+110], fill=(255,210,80))
    d.rectangle([60, 780, 900, 860], fill=(60,40,45))
    d.ellipse([300, 940, 660, 1060], fill=(240,240,235), outline=INK, width=5)
    for i in range(5): d.ellipse([330+i*60, 940+(i%2)*14, 385+i*60, 1010+(i%2)*14], fill=(110,55,25), outline=INK, width=3)
    if u > D*.55: T(d, (480, 1120), 'تُفْطِرُ حَالًا', 66, GREEN)

def b_sum7(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('الْخَيْطَانِ: اللَّيْلُ وَالنَّهَارُ', BLUE), ('أَذَانُ الْفَجْرِ: أَمْسِكْ حَالًا', RED), ('مَا فِي الْفَمِ: أَخْرِجْهُ', (200,110,20)), ('أَذَانُ الْمَغْرِبِ: أَفْطِرْ', GREEN))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-390, y-75, x+390, y+75], 60, outline=c, width=8); T(d, (x, y), l, 56, c)

SC = dict(blank=b_blank, verse=b_verse7, wisada=b_wisada, bayan=b_bayan7, minfajr=b_minfajr, fajr=b_fajr, adhan=b_adhan, mouth=b_mouth, iftar=b_iftar, sum=b_sum7)
PTR = dict(wisada=[(.1, 800, 450), (.4, 760, 830), (.75, 640, 1000)], bayan=[(.1, 820, 300), (.45, 800, 720), (.75, 500, 870)],
           minfajr=[(.1, 800, 100), (.35, 680, 560), (.7, 640, 960)], fajr=[(.1, 520, 330), (.45, 860, 900), (.75, 860, 960)],
           adhan=[(.1, 520, 360), (.4, 330, 750), (.75, 820, 1080)], mouth=[(.1, 700, 300), (.45, 750, 430), (.7, 760, 900)],
           iftar=[(.1, 860, 280), (.45, 620, 660), (.75, 700, 1010)])
def phone(d, x, y, s=1.0, col=(245,248,252)):
    d.rounded_rectangle([x-90*s, y-160*s, x+90*s, y+160*s], 30*s, fill=(40,45,60))
    d.rounded_rectangle([x-76*s, y-138*s, x+76*s, y+132*s], 12*s, fill=col)

def bubble(d, x, y, t, col, size=42, w=170):
    d.rounded_rectangle([x-w/2, y-46, x+w/2, y+46], 40, fill=col, outline=INK, width=4)
    T(d, (x, y), t, size)

def b_verse8(d, u, D):
    T(d, (480, 90), 'الْحُجُرَاتُ - ٦', 46, GOLD)
    L = [('﴿يَا أَيُّهَا الَّذِينَ آمَنُوا', INK), ('إِن جَاءَكُمْ فَاسِقٌ بِنَبَإٍ', INK), ('فَتَبَيَّنُوا', RED), ('أَن تُصِيبُوا قَوْمًا بِجَهَالَةٍ', INK), ('فَتُصْبِحُوا عَلَىٰ مَا', INK), ('فَعَلْتُمْ نَادِمِينَ﴾', INK)]
    for i, (l, c) in enumerate(L):
        if u > .2 + i*D*.13: T(d, (480, 240 + i*165), l, 76 if c == RED else 66, c)

def b_naba(d, u, D):
    title(d, 'فَاسِقٌ .. نَبَأٌ', BLUE, size=70)
    d.rounded_rectangle([90, 220, 870, 470], 40, outline=RED, width=8)
    T(d, (480, 300), 'الْفَاسِقُ', 72, RED); T(d, (480, 405), 'مَنْ لَا يُؤْمَنُ كَذِبُهُ لِخُرُوجِهِ عَنِ الطَّاعَةِ', 40)
    if u > D*.4:
        d.rounded_rectangle([90, 540, 870, 790], 40, outline=GREEN, width=8)
        T(d, (480, 620), 'النَّبَأُ', 72, GREEN); T(d, (480, 725), 'الْخَبَرُ الَّذِي لَهُ شَأْنٌ وَأَثَرٌ', 48)
    phone(d, 480, 990, 1.0)
    bubble(d, 480, 950 + 8*math.sin(u*5), 'عَاجِلْ!', (255,215,120), 46, 130)

def b_tabayyan(d, u, D):
    title(d, '﴿فَتَبَيَّنُوا﴾', RED, y=90, size=66)
    T(d, (480, 270), 'اطْلُبُوا الْبَيَانَ قَبْلَ الْحُكْمِ', 56)
    if u > D*.35: T(d, (480, 390), 'وَفِي قِرَاءَةٍ: ﴿فَتَثَبَّتُوا﴾', 58, GREEN)
    phone(d, 480, 800, 1.7)
    bubble(d, 480, 760, 'خَبَرٌ', (255,215,120), 60, 210)
    q = ease((u - D*.25)/(D*.4))
    cx, cy = 180 + 330*q + 30*math.sin(u*2), 1010 - 230*q
    d.line([(cx+75, cy+75), (cx+180, cy+180)], fill=(120,80,40), width=36)
    d.ellipse([cx-110, cy-110, cx+110, cy+110], outline=(120,80,40), width=22)
    if q > .9: qmark(d, cx, cy, 130, RED)

HOUSES = [(180, 380), (720, 340), (240, 700), (740, 680), (180, 1010), (500, 1060), (810, 1000)]
def b_spread(d, u, D):
    title(d, 'خَبَرٌ يَطِيرُ!', RED, size=70)
    n = len(HOUSES)
    for i, (x, y) in enumerate(HOUSES):
        p = ease((u - D*.07*i - .3)/(D*.18))
        if p > 0:
            d.line([(480, 540), (480+(x-480)*p, 540+(y-40-540)*p)], fill=(230,150,60), width=8)
        house(d, x, y, 1.15, (214,160,90) if p < 1 else (175,160,160))
        if p >= 1: heart(d, x, y-170, 28, (110,100,110))
    phone(d, 480, 540, .8)
    bubble(d, 480, 520, 'أَرْسِلْ', (150,210,140), 36, 100)

def b_nadam(d, u, D):
    title(d, '﴿نَادِمِينَ﴾', RED, y=88, size=68)
    T(d, (480, 270), 'ظُلْمٌ لِلْبَرِيءِ .. ثُمَّ نَدَمٌ', 58)
    fig(d, 280, 1000, 1.8, face='sad', arms='hug')
    fig(d, 690, 1000, 1.8, face='sad', arms='down')
    for x in (262, 298):
        y = 1000 - 1.8*190 + (u*90 + x) % 90
        d.ellipse([x-7, y, x+7, y+20], fill=(70,150,230))
    if u > D*.5: T(d, (480, 1100), 'وَالْكَلِمَةُ لَا تَعُودُ', 56, BLUE)

def b_kafa(d, u, D):
    title(d, 'حَدِيثٌ عَظِيمٌ', GREEN, size=68)
    L = ['«كَفَى بِالْمَرْءِ كَذِبًا', 'أَنْ يُحَدِّثَ', 'بِكُلِّ مَا سَمِعَ»']
    for i, l in enumerate(L):
        if u > .3 + D*.12*i: T(d, (480, 300 + i*140), l, 80, RED if i == 2 else INK)
    T(d, (480, 720), 'رَوَاهُ مُسْلِمٌ', 44, (110,90,70))
    for i, t in enumerate(('خَبَرٌ', 'صُورَةٌ', 'مَقْطَعٌ')):
        bubble(d, 200 + i*280, 900 + 22*math.sin(u*3+i*2), t, (255,215,120))
    cross(d, 480, 900, 130, ease((u - D*.6)/(D*.25)))

def b_three(d, u, D):
    title(d, 'قَبْلَ أَنْ تُرْسِلَ', BLUE, size=70)
    for i, (l, c) in enumerate((('١  مَنْ قَالَهُ؟', BLUE), ('٢  هَلْ تَثَبَّتُّ؟', GREEN), ('٣  هَلْ فِي نَشْرِهِ خَيْرٌ؟', (200,110,20)))):
        p = ease((u - D*.25*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 340 + i*230
        d.rounded_rectangle([x-380, y-85, x+380, y+85], 60, outline=c, width=9); T(d, (x, y), l, 62, c)
    if u > D*.75: T(d, (480, 1070), 'وَإِلَّا فَلَا تُرْسِلْ', 72, RED)

def b_fix(d, u, D):
    title(d, 'وَإِنْ نَشَرْتَ خَطَأً؟', RED, size=64)
    for i, (l, c) in enumerate((('احْذِفْهُ', RED), ('صَحِّحْهُ لِمَنْ أَرْسَلْتَهُ', BLUE), ('اسْتَغْفِرْ وَاعْتَذِرْ لِمَنْ ظَلَمْتَ', GREEN))):
        if u > D*.22*i + .3:
            y = 280 + i*170
            d.rounded_rectangle([80, y-65, 880, y+65], 55, outline=c, width=8); T(d, (480, y), l, 52, c)
    fig(d, 330, 1100, 1.3, face='smile', arms='reach', side=1)
    fig(d, 640, 1100, 1.3, face='smile', arms='reach', side=-1)
    if u > D*.65: heart(d, 485, 860 + 10*math.sin(u*4), 55)

def b_sum8(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('تَثَبَّتْ قَبْلَ أَنْ تُصَدِّقَ', BLUE), ('لَا تَنْشُرْ كُلَّ مَا تَسْمَعُ', RED), ('﴿وَلَا تَقْفُ مَا لَيْسَ لَكَ بِهِ عِلْمٌ﴾', INK), ('وَصَحِّحْ إِنْ أَخْطَأْتَ', GREEN))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-400, y-75, x+400, y+75], 60, outline=c, width=8); T(d, (x, y), l, 48 if i == 2 else 56, c)

SC = dict(blank=b_blank, verse=b_verse8, naba=b_naba, tabayyan=b_tabayyan, spread=b_spread, nadam=b_nadam, kafa=b_kafa, three=b_three, fix=b_fix, sum=b_sum8)
PTR = dict(naba=[(.1, 800, 380), (.45, 800, 700), (.75, 600, 1000)], tabayyan=[(.1, 800, 300), (.4, 820, 450), (.75, 660, 800)],
           spread=[(.1, 560, 580), (.45, 800, 700), (.75, 560, 1100)], nadam=[(.1, 800, 290), (.45, 760, 750), (.75, 800, 1100)],
           kafa=[(.1, 820, 330), (.45, 760, 620), (.75, 620, 970)], three=[(.05, 800, 360), (.35, 800, 590), (.65, 830, 830)],
           fix=[(.1, 800, 320), (.4, 820, 500), (.7, 800, 660)])
def flame(d, x, y, s, u):
    h = s*(1 + .1*math.sin(u*11 + x))
    d.polygon([(x-60*s, y), (x-30*s, y-80*s), (x-18*s, y-45*s), (x, y-150*h), (x+22*s, y-60*s), (x+40*s, y-95*s), (x+60*s, y)], fill=(230,90,30))
    d.polygon([(x-30*s, y), (x, y-85*h), (x+30*s, y)], fill=(255,200,50))

def drops(d, x, y, u, n=12):
    for i in range(n):
        xx = x + (i*47) % 200 - 100; yy = y + (u*320 + i*67) % 220
        d.ellipse([xx-8, yy, xx+8, yy+24], fill=(70,150,230))

def speech(d, x, y, t, col, w=300, size=52):
    d.rounded_rectangle([x-w/2, y-58, x+w/2, y+58], 52, fill='white', outline=col, width=8)
    d.polygon([(x-20, y+55), (x+20, y+55), (x, y+105)], fill=col)
    T(d, (x, y), t, size, col)

def b_verse9(d, u, D):
    T(d, (480, 90), 'الْإِسْرَاءُ - ٥٣', 46, GOLD)
    L = [('﴿وَقُل لِّعِبَادِي يَقُولُوا', INK), ('الَّتِي هِيَ أَحْسَنُ', GREEN), ('إِنَّ الشَّيْطَانَ يَنزَغُ بَيْنَهُمْ', RED), ('إِنَّ الشَّيْطَانَ كَانَ', INK), ('لِلْإِنسَانِ عَدُوًّا مُّبِينًا﴾', INK)]
    for i, (l, c) in enumerate(L):
        if u > .2 + i*D*.15: T(d, (480, 270 + i*180), l, 66, c)

def b_two(d, u, D):
    title(d, 'حَسَنٌ .. وَأَحْسَنُ', BLUE, size=68)
    speech(d, 700, 330, 'أَنْتَ مُخْطِئٌ!', RED, 340)
    if u > D*.35: speech(d, 260, 330, 'لَعَلَّكَ لَمْ تَنْتَبِهْ', GREEN, 420, 48)
    fig(d, 700, 900, 1.6, face='sad', arms='down')
    fig(d, 260, 900, 1.6, face='smile', arms='wide')
    if u > D*.55:
        T(d, (480, 1000), 'الْمَعْنَى وَاحِدٌ', 56, INK)
        T(d, (480, 1100), 'وَالْأَثَرُ مُخْتَلِفٌ', 64, RED)

def b_nazgh(d, u, D):
    title(d, '﴿يَنزَغُ بَيْنَهُمْ﴾', RED, y=90, size=68)
    T(d, (480, 280), 'يُفْسِدُ وَيُهَيِّجُ الْعَدَاوَةَ', 60)
    gap = 90*ease((u - D*.25)/(D*.5))
    fig(d, 270 - gap, 1000, 1.7, face='sad'); fig(d, 690 + gap, 1000, 1.7, face='sad')
    g = ease((u - D*.15)/(D*.55))
    if g > 0: flame(d, 480, 1000, .4 + 1.6*g, u)
    if u > D*.55: T(d, (480, 1100), 'وَالْوَقُودُ: كَلِمَةٌ جَارِحَةٌ', 52, RED)

def b_dafa(d, u, D):
    title(d, 'ادْفَعْ بِالْأَحْسَنِ', GREEN, size=68)
    T(d, (480, 250), '﴿ادْفَعْ بِالَّتِي هِيَ أَحْسَنُ', 60, GREEN)
    T(d, (480, 360), 'فَإِذَا الَّذِي بَيْنَكَ وَبَيْنَهُ عَدَاوَةٌ', 50)
    T(d, (480, 460), 'كَأَنَّهُ وَلِيٌّ حَمِيمٌ﴾', 60, BLUE)
    T(d, (480, 540), 'فُصِّلَتْ - ٣٤', 40, GOLD)
    p = ease((u - D*.3)/(D*.45))
    if p < 1:
        flame(d, 480, 1040, 1.6*(1-p), u); drops(d, 480, 620, u)
    fig(d, 200 + 90*p, 1100, 1.5, face='smile' if p > .7 else 'sad', arms='reach', side=1)
    fig(d, 760 - 90*p, 1100, 1.5, face='smile', arms='reach', side=-1)
    if p >= 1: heart(d, 480, 820 + 10*math.sin(u*4), 70)

def b_qul(d, u, D):
    title(d, 'قُلْ خَيْرًا أَوِ اصْمُتْ', BLUE, size=62)
    L = [('«مَنْ كَانَ يُؤْمِنُ بِاللَّهِ', INK), ('وَالْيَوْمِ الْآخِرِ', INK), ('فَلْيَقُلْ خَيْرًا', GREEN), ('أَوْ لِيَصْمُتْ»', RED)]
    for i, (l, c) in enumerate(L):
        if u > .3 + D*.13*i: T(d, (480, 290 + i*140), l, 72, c)
    T(d, (480, 860), 'مُتَّفَقٌ عَلَيْهِ', 44, (110,90,70))
    fig(d, 480, 1130, .95, face='smile')

def b_msg(d, u, D):
    title(d, 'وَالرِّسَالَةُ كَلَامٌ أَيْضًا', BLUE, size=58)
    phone(d, 480, 660, 2.2)
    a = ease((u - D*.15)/(D*.2))
    bubble(d, 480, 500, 'لِمَ لَمْ تَرُدَّ؟!', (245,190,180), 44, 300)
    cross(d, 480, 500, 90, a)
    if u > D*.5: bubble(d, 480, 700, 'لَعَلَّكَ بِخَيْرٍ؟', (190,230,180), 44, 300)
    if u > D*.75:
        heart(d, 480, 850 + 8*math.sin(u*4), 45)
        T(d, (480, 1120), 'اقْرَأْهَا قَبْلَ أَنْ تُرْسِلَ', 56, GREEN)

def b_three9(d, u, D):
    title(d, 'كَيْفَ أَخْتَارُ الْأَحْسَنَ؟', BLUE, size=60)
    for i, (l, c) in enumerate((('١  اهْدَأْ قَبْلَ أَنْ تَتَكَلَّمَ', BLUE), ('٢  اخْتَرْ أَلْطَفَ لَفْظٍ', GREEN), ('٣  تَذَكَّرْ عَدُوَّكَ الْحَقِيقِيَّ', RED))):
        p = ease((u - D*.25*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 340 + i*230
        d.rounded_rectangle([x-390, y-85, x+390, y+85], 60, outline=c, width=9); T(d, (x, y), l, 56, c)

def b_sum9(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('اخْتَرْ أَحْسَنَ الْكَلَامِ', GREEN), ('الشَّيْطَانُ يُفْسِدُ بِالْكَلِمَةِ', RED), ('قُلْ خَيْرًا أَوِ اصْمُتْ', BLUE), ('«وَالْكَلِمَةُ الطَّيِّبَةُ صَدَقَةٌ»', (200,110,20)))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-390, y-75, x+390, y+75], 60, outline=c, width=8); T(d, (x, y), l, 52, c)

SC = dict(blank=b_blank, verse=b_verse9, two=b_two, nazgh=b_nazgh, dafa=b_dafa, qul=b_qul, msg=b_msg, three=b_three9, sum=b_sum9)
PTR = dict(two=[(.1, 860, 420), (.45, 420, 420), (.75, 760, 1100)], nazgh=[(.1, 820, 300), (.4, 600, 900), (.75, 820, 1110)],
           dafa=[(.1, 820, 270), (.45, 560, 900), (.75, 620, 800)], qul=[(.1, 840, 310), (.45, 800, 580), (.75, 780, 720)],
           msg=[(.1, 660, 530), (.45, 680, 720), (.75, 780, 1140)], three=[(.05, 800, 370), (.35, 800, 600), (.65, 840, 830)])
def meaning(d, y, word, mean, col=BLUE, size=48):
    d.rounded_rectangle([70, y-105, 890, y+105], 40, outline=col, width=7)
    T(d, (480, y-42), word, 66, col); T(d, (480, y+50), mean, size)

def b_surah(d, u, D):
    T(d, (480, 90), 'سُورَةُ الشَّرْحِ', 50, GOLD)
    L = ['﴿أَلَمْ نَشْرَحْ لَكَ صَدْرَكَ', 'وَوَضَعْنَا عَنكَ وِزْرَكَ', 'الَّذِي أَنقَضَ ظَهْرَكَ', 'وَرَفَعْنَا لَكَ ذِكْرَكَ', 'فَإِنَّ مَعَ الْعُسْرِ يُسْرًا', 'إِنَّ مَعَ الْعُسْرِ يُسْرًا', 'فَإِذَا فَرَغْتَ فَانصَبْ', 'وَإِلَىٰ رَبِّكَ فَارْغَب﴾']
    for i, l in enumerate(L):
        if u > .2 + i*D*.1: T(d, (480, 210 + i*128), l, 58, GREEN if i in (4, 5) else INK)

def b_sadr(d, u, D):
    title(d, '﴿نَشْرَحْ لَكَ صَدْرَكَ﴾', GREEN, y=85, size=58)
    meaning(d, 320, 'الشَّرْحُ', 'التَّوْسِيعُ وَالتَّنْوِيرُ')
    g = ease((u - D*.25)/(D*.5))
    for i in range(14):
        a = i*math.pi/7 + u*.25
        d.line([(480+150*math.cos(a), 750+150*math.sin(a)), (480+(160+190*g)*math.cos(a), 750+(160+190*g)*math.sin(a))], fill=GOLD, width=12)
    heart(d, 480, 750, 90 + 60*g)
    if u > D*.6: T(d, (480, 1130), 'إِيمَانٌ وَعِلْمٌ وَسَكِينَةٌ', 56, BLUE)

def b_wizr(d, u, D):
    title(d, '﴿وِزْرَكَ﴾  ﴿أَنقَضَ﴾', RED, y=88, size=58)
    meaning(d, 320, 'الْوِزْرُ', 'الْحِمْلُ الثَّقِيلُ', RED)
    meaning(d, 560, 'أَنقَضَ ظَهْرَكَ', 'أَثْقَلَهُ وَأَتْعَبَهُ', (200,110,20))
    lift = 190*ease((u - D*.45)/(D*.35))
    y = 990 - lift
    d.polygon([(330, y+60), (370, y-80), (500, y-120), (620, y-60), (640, y+60)], fill=(140,130,120), outline=INK)
    d.line([(280, 1062), (690, 1062)], fill=(120,80,45), width=22)
    if lift > 20:
        for x in (380, 480, 580): arrow(d, (x, 1045), (x, y+85), 1, GREEN, 12)
    if u > D*.75: T(d, (480, 1135), 'فَوَضَعَهُ اللَّهُ عَنْهُ', 54, GREEN)

def b_dhikr(d, u, D):
    title(d, '﴿وَرَفَعْنَا لَكَ ذِكْرَكَ﴾', GREEN, y=85, size=56)
    minaret(d, 780, 1100, u)
    for i, (l, f) in enumerate((('فِي الْأَذَانِ', .1), ('وَفِي الْإِقَامَةِ', .3), ('وَفِي التَّشَهُّدِ', .5))):
        if u > D*f:
            y = 330 + i*150
            d.rounded_rectangle([90, y-55, 520, y+55], 50, outline=BLUE, width=7); T(d, (305, y), l, 54, BLUE)
    if u > D*.65:
        T(d, (340, 850), 'أَشْهَدُ أَنَّ مُحَمَّدًا', 62); T(d, (340, 960), 'رَسُولُ اللَّهِ', 68, GREEN)

def spring(d, x, y, side, u, p):
    if p <= 0: return
    pts = [(x + side*260*t*p, y + 260*t*t*p + 8*math.sin(u*7 + t*9)) for t in [i/12 for i in range(13)]]
    d.line(pts, fill=(70,150,230), width=34, joint='curve')
    ex, ey = pts[-1]
    d.ellipse([ex-90, ey-10, ex+90, ey+50], fill=(130,195,245))

def rock(d, u, D):
    p = ease((u - D*.25)/(D*.45))
    spring(d, 370, 640, -1, u, p); spring(d, 590, 640, 1, u, p)
    d.polygon([(330, 800), (360, 580), (480, 500), (610, 570), (640, 800)], fill=(140,130,120), outline=INK)
    T(d, (485, 680), 'الْعُسْرُ', 58, 'white')
    if p > .8: T(d, (170, 1040), 'يُسْرٌ', 62, BLUE); T(d, (790, 1040), 'يُسْرٌ', 62, BLUE)

def b_yusr(d, u, D):
    title(d, 'مَعَ الْعُسْرِ يُسْرٌ', GREEN, size=68)
    T(d, (480, 250), '﴿فَإِنَّ مَعَ الْعُسْرِ يُسْرًا﴾', 66, GREEN)
    T(d, (480, 380), '«مَعَ» أَيْ: قَرِيبٌ مِنْهُ مُصَاحِبٌ لَهُ', 46)
    rock(d, u, D)

def b_count(d, u, D):
    title(d, 'كَمْ عُسْرًا؟ وَكَمْ يُسْرًا؟', BLUE, size=58)
    meaning(d, 320, 'الْعُسْرِ .. الْعُسْرِ', 'مُعَرَّفٌ بِـ«أَلْ»: هُوَ نَفْسُهُ', RED, 46)
    if u > D*.4: meaning(d, 570, 'يُسْرًا .. يُسْرًا', 'نَكِرَةٌ مُكَرَّرَةٌ: يُسْرٌ آخَرُ', GREEN, 46)
    if u > D*.7:
        T(d, (480, 830), '١  عُسْرٌ', 90, RED); T(d, (480, 970), '٢  يُسْرَانِ', 90, GREEN)

def b_nasab(d, u, D):
    title(d, '﴿فَإِذَا فَرَغْتَ فَانصَبْ﴾', BLUE, y=85, size=56)
    meaning(d, 320, 'فَرَغْتَ', 'انْتَهَيْتَ مِنْ شُغْلِكَ')
    meaning(d, 560, 'فَانصَبْ', 'اجْتَهِدْ فِي الْعِبَادَةِ', GREEN)
    for i, l in enumerate(('عَمَلٌ', 'دِرَاسَةٌ', 'شُغْلُ الْبَيْتِ')):
        y = 760 + i*90
        d.rounded_rectangle([760, y-30, 820, y+30], 10, outline=INK, width=5)
        if u > D*(.12 + .1*i): d.line([(772, y), (787, y+18), (822, y-28)], fill=GREEN, width=11)
        T(d, (620, y), l, 46)
    if u > D*.55:
        d.rounded_rectangle([100, 760, 380, 1120], 20, fill=(150,40,50), outline=GOLD, width=10)
        d.pieslice([160, 800, 320, 960], 180, 360, fill=(60,110,100), outline=GOLD)
        d.rectangle([160, 880, 320, 1060], fill=(60,110,100))

def b_raghab(d, u, D):
    title(d, '﴿وَإِلَىٰ رَبِّكَ فَارْغَب﴾', GREEN, y=85, size=60)
    meaning(d, 320, 'فَارْغَب', 'وَجِّهْ رَغْبَتَكَ وَدُعَاءَكَ', GREEN)
    T(d, (480, 510), 'إِلَى رَبِّكَ وَحْدَهُ', 68, BLUE)
    fig(d, 480, 1110, 1.9, face='smile', arms='up')
    for i in range(7): sparkle(d, 140 + i*115, 640 + (i % 2)*70 - (u*40 + i*25) % 60, 24)

def b_sum10(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('شَرْحُ الصَّدْرِ نِعْمَةٌ', GREEN), ('عُسْرٌ وَاحِدٌ وَيُسْرَانِ', BLUE), ('إِذَا فَرَغْتَ فَاعْبُدْ', (200,110,20)), ('وَارْغَبْ إِلَى رَبِّكَ', RED))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-390, y-75, x+390, y+75], 60, outline=c, width=8); T(d, (x, y), l, 56, c)

SC = dict(blank=b_blank, verse=b_surah, sadr=b_sadr, wizr=b_wizr, dhikr=b_dhikr, yusr=b_yusr, count=b_count, nasab=b_nasab, raghab=b_raghab, sum=b_sum10)
PTR = dict(sadr=[(.1, 800, 380), (.4, 640, 800), (.75, 800, 1140)], wizr=[(.1, 800, 380), (.35, 800, 630), (.65, 660, 1000)],
           dhikr=[(.1, 540, 360), (.45, 540, 660), (.75, 600, 1000)], yusr=[(.1, 840, 270), (.4, 640, 700), (.75, 880, 1080)],
           count=[(.1, 800, 380), (.45, 800, 630), (.75, 700, 990)], nasab=[(.1, 800, 380), (.45, 800, 620), (.75, 360, 1000)],
           raghab=[(.1, 800, 380), (.45, 780, 560), (.75, 620, 860)])
def clock11(d, x, y, r, u):
    d.ellipse([x-r, y-r, x+r, y+r], fill='white', outline=INK, width=10)
    for i in range(12):
        a = i*math.pi/6
        d.line([(x+(r-22)*math.cos(a), y+(r-22)*math.sin(a)), (x+(r-6)*math.cos(a), y+(r-6)*math.sin(a))], fill=INK, width=6)
    for sp, ln, w in ((2.2, .75, 8), (.35, .5, 14)):
        a = u*sp - math.pi/2
        d.line([(x, y), (x+r*ln*math.cos(a), y+r*ln*math.sin(a))], fill=RED if w < 10 else INK, width=w)

def ice(d, x, y, m, u):
    k = 1 - .82*m
    w, h = 260*(1 - .35*m), 280*k
    d.ellipse([x-90-120*m, y-22, x+90+120*m, y+30], fill=(140,200,245))
    d.rounded_rectangle([x-w/2, y-h, x+w/2, y], 36, fill=(200,232,252), outline=(70,140,200), width=7)
    if h > 90: d.line([(x-w/2+34, y-h+30), (x-w/2+34, y-55)], fill='white', width=16)
    for i in range(3):
        yy = y - h + 40 + (u*140 + i*90) % max(40, h)
        if yy < y: d.ellipse([x+w/2+14+i*14-8, yy, x+w/2+14+i*14+8, yy+22], fill=(70,150,230))

def b_surah11(d, u, D):
    T(d, (480, 100), 'سُورَةُ الْعَصْرِ', 54, GOLD)
    L = [('﴿وَالْعَصْرِ', GOLD), ('إِنَّ الْإِنسَانَ لَفِي خُسْرٍ', RED), ('إِلَّا الَّذِينَ آمَنُوا', GREEN), ('وَعَمِلُوا الصَّالِحَاتِ', GREEN), ('وَتَوَاصَوْا بِالْحَقِّ', BLUE), ('وَتَوَاصَوْا بِالصَّبْرِ﴾', BLUE)]
    for i, (l, c) in enumerate(L):
        if u > .2 + i*D*.13: T(d, (480, 270 + i*165), l, 70, c)

def b_asr(d, u, D):
    title(d, '﴿وَالْعَصْرِ﴾', BLUE, y=90, size=66)
    T(d, (480, 260), 'قَسَمٌ بِالدَّهْرِ وَالزَّمَانِ', 62)
    T(d, (480, 370), 'وَقِيلَ: وَقْتُ صَلَاةِ الْعَصْرِ', 48, (110,90,70))
    clock11(d, 480, 740, 260, u*1.6)
    if u > D*.55: T(d, (480, 1100), 'وَاللَّهُ لَا يُقْسِمُ إِلَّا بِعَظِيمٍ', 52, GREEN)

def b_thalj(d, u, D):
    title(d, 'بَائِعُ الثَّلْجِ', BLUE, size=72)
    m = ease((u - D*.15)/(D*.75))
    ice(d, 300, 900, m, u)
    fig(d, 700, 940, 1.7, face='sad' if m > .5 else 'o', arms='wide')
    clock11(d, 480, 330, 120, u*2.4)
    if u > D*.5: T(d, (480, 1070), 'رَأْسُ مَالِي يَذُوبُ!', 66, RED)

def b_khusr(d, u, D):
    title(d, '﴿لَفِي خُسْرٍ﴾', RED, y=90, size=66)
    T(d, (480, 250), 'نُقْصَانٌ وَهَلَاكٌ', 62)
    T(d, (480, 360), 'وَعُمُرُكَ رَأْسُ مَالِكَ', 58, BLUE)
    torn = int((u - D*.15)/(D*.09)) if u > D*.15 else 0
    left = max(1, 8 - torn)
    for i in range(left):
        o = i*9
        d.rounded_rectangle([300-o, 520-o, 660-o, 940-o], 26, fill='white', outline=INK, width=4)
    o = (left-1)*9
    d.rectangle([300-o, 520-o, 660-o, 610-o], fill=RED)
    T(d, (480-o, 565-o), 'يَوْمٌ', 56, 'white')
    T(d, (480-o, 770-o), '؟', 190, INK)
    if torn and torn < 8:
        f = ((u - D*.15)/(D*.09)) % 1
        x, y = 480 + 330*f, 720 + 380*f
        d.polygon([(x-90, y-60), (x+80, y-90), (x+100, y+50), (x-70, y+80)], fill=(240,235,225), outline=INK)
    if u > D*.6: T(d, (480, 1110), 'يَمْضِي وَلَا يَعُودُ', 58, RED)

DOORS = [('الْإِيمَانُ', GREEN), ('الْعَمَلُ الصَّالِحُ', BLUE), ('التَّوَاصِي بِالْحَقِّ', (200,110,20)), ('التَّوَاصِي بِالصَّبْرِ', RED)]
def b_doors(d, u, D):
    title(d, 'طَرِيقُ النَّجَاةِ', GREEN, size=72)
    for i, (l, c) in enumerate(DOORS):
        x = 700 - (i % 2)*440; y = 570 + (i//2)*480
        if u > D*(.1 + .16*i):
            d.pieslice([x-150, y-400, x+150, y-100], 180, 360, fill=c)
            d.rectangle([x-150, y-250, x+150, y], fill=c)
            d.pieslice([x-118, y-365, x+118, y-135], 180, 360, fill=(255,235,170))
            d.rectangle([x-118, y-250, x+118, y-18], fill=(255,235,170))
            T(d, (x, y-160), str('١٢٣٤'[i]), 90, c)
            T(d, (x, y+50), l, 42, c)

def b_iman(d, u, D):
    title(d, 'آمَنُوا وَعَمِلُوا', GREEN, size=70)
    T(d, (480, 250), '﴿آمَنُوا﴾: تَصْدِيقٌ فِي الْقَلْبِ', 56, GREEN)
    heart(d, 700, 540, 150)
    for i in range(8):
        a = i*math.pi/4 + u*.4
        sparkle(d, 700+210*math.cos(a), 540+180*math.sin(a), 22)
    if u > D*.4:
        T(d, (480, 800), '﴿وَعَمِلُوا الصَّالِحَاتِ﴾', 62, BLUE)
        for i, l in enumerate(('صَلَاةٌ', 'صَدَقَةٌ', 'بِرٌّ')):
            if u > D*(.48 + .1*i):
                x = 760 - i*280
                d.rounded_rectangle([x-115, 930, x+115, 1060], 45, outline=BLUE, width=8); T(d, (x, 995), l, 56, BLUE)
    fig(d, 230, 700, 1.3, face='smile', arms='up')

def b_haqq11(d, u, D):
    title(d, '﴿وَتَوَاصَوْا بِالْحَقِّ﴾', (200,110,20), y=88, size=60)
    T(d, (480, 260), 'يُوصِي بَعْضُهُمْ بَعْضًا بِالْخَيْرِ', 56)
    T(d, (480, 370), 'بِرِفْقٍ وَحِكْمَةٍ', 58, GREEN)
    n = 4
    for i in range(n):
        p = ease((u - D*(.1 + .17*i))/(D*.2))
        x = 800 - i*213
        fig(d, x, 900, 1.15, face='smile' if p > .5 else 'sad', arms='wide' if p > .5 else 'down')
        if p > 0: sparkle(d, x, 520 - 10*math.sin(u*4+i), 40*p)
        if i: arrow(d, (x+150, 620), (x+60, 620), p, GOLD, 12)
    if u > D*.7: T(d, (480, 1070), 'لَا أَنْجُو وَحْدِي', 68, BLUE)

def b_sabr(d, u, D):
    title(d, '﴿وَتَوَاصَوْا بِالصَّبْرِ﴾', RED, y=88, size=60)
    for i, l in enumerate(('صَبْرٌ عَلَى الطَّاعَةِ', 'وَصَبْرٌ عَنِ الْمَعْصِيَةِ', 'وَصَبْرٌ عَلَى الْأَقْدَارِ')):
        if u > D*.2*i + .3:
            y = 280 + i*150
            d.rounded_rectangle([110, y-58, 850, y+58], 50, outline=RED, width=8); T(d, (480, y), l, 54, RED)
    d.polygon([(100, 1120), (880, 1120), (880, 760)], fill=(150,135,120), outline=INK)
    p = ease((u - D*.2)/(D*.7))
    x = 180 + 600*p; y = 1120 - 360*((x-100)/780)
    fig(d, x, y, 1.0, walk=u if 0 < p < 1 else None, face='smile')

def b_shafi(d, u, D):
    title(d, 'قَوْلٌ يُرْوَى', BLUE, size=68)
    L = [('عَنِ الْإِمَامِ الشَّافِعِيِّ:', (110,90,70), 52), ('«لَوْ تَدَبَّرَ النَّاسُ', INK, 72), ('هَذِهِ السُّورَةَ', INK, 72), ('لَوَسِعَتْهُمْ»', GREEN, 80)]
    for i, (l, c, s) in enumerate(L):
        if u > D*.14*i + .2: T(d, (480, 310 + i*150), l, s, c)
    d.polygon([(200, 940), (480, 990), (760, 940), (760, 1100), (480, 1150), (200, 1100)], fill=(245,230,200), outline=INK)
    d.line([(480, 990), (480, 1150)], fill=INK, width=6)

def b_sum11(d, u, D):
    title(d, 'الْخُلَاصَةُ', GREEN, size=72)
    for i, (l, c) in enumerate((('عُمُرُكَ رَأْسُ مَالِكَ', RED), ('آمِنْ وَاعْمَلْ صَالِحًا', GREEN), ('أَوْصِ غَيْرَكَ بِالْحَقِّ', (200,110,20)), ('وَاصْبِرْ وَأَوْصِ بِالصَّبْرِ', BLUE))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        x = 480 - (1-p)*900; y = 290 + i*210
        d.rounded_rectangle([x-390, y-75, x+390, y+75], 60, outline=c, width=8); T(d, (x, y), l, 56, c)

SC = dict(blank=b_blank, verse=b_surah11, asr=b_asr, thalj=b_thalj, khusr=b_khusr, doors=b_doors, iman=b_iman, haqq=b_haqq11, sabr=b_sabr, shafi=b_shafi, sum=b_sum11)
PTR = dict(asr=[(.1, 800, 300), (.45, 700, 760), (.75, 780, 1130)], thalj=[(.1, 560, 360), (.4, 420, 820), (.75, 760, 1120)],
           khusr=[(.1, 800, 270), (.4, 720, 650), (.75, 720, 1130)], doors=[(.1, 760, 420), (.35, 320, 420), (.6, 780, 860), (.8, 340, 860)],
           iman=[(.1, 800, 560), (.45, 820, 820), (.75, 640, 1020)], haqq=[(.1, 800, 300), (.4, 620, 700), (.75, 760, 1090)],
           sabr=[(.1, 830, 300), (.4, 830, 460), (.65, 830, 610)], shafi=[(.1, 820, 330), (.45, 780, 600), (.75, 720, 1000)])
from PIL import ImageFilter
def vgrad(d, c1, c2, y0=0, y1=1200):
    for y in range(y0, y1, 6):
        k = (y-y0)/(y1-y0)
        d.rectangle([0, y, 960, y+6], fill=tuple(int(a+(b-a)*k) for a, b in zip(c1, c2)))

def glow(d, x, y, r, col, a=26):
    for i in range(7, 0, -1):
        rr = r*i/4
        d.ellipse([x-rr, y-rr, x+rr, y+rr], fill=col+(a,))

def lab(d, x, y, t, col=(255,255,255), size=60):
    w = d.textlength(t, font=FB(size), direction='rtl', language='ar')
    d.rounded_rectangle([x-w/2-34, y-size*.95, x+w/2+34, y+size*.95], 46, fill=(10,12,24,190), outline=(255,207,58), width=4)
    d.text((x, y), t, font=FB(size), fill=col, anchor='mm', direction='rtl', language='ar')

def stars(d, u, n=40, h=700):
    for i in range(n):
        x = (i*211+37) % 960; y = (i*97+19) % h
        r = 2.5 + 2*math.sin(u*3+i)
        d.ellipse([x-r, y-r, x+r, y+r], fill=(255,245,200,220))

def mosq(d, x, y, s, u, flip=1, body=(45,38,42)):
    P = lambda dx, dy: (x+dx*s*flip, y+dy*s)
    def ell(cx, cy, rx, ry, **k):
        px, py = P(cx, cy); d.ellipse([px-rx*s, py-ry*s, px+rx*s, py+ry*s], **k)
    f = math.sin(u*55)
    for kx, ky, fx, fy in ((55,30,120,100), (15,45,35,135), (-20,40,-55,130)):
        d.line([P(5, 5), P(kx, ky), P(fx, fy)], fill=(110,100,105,255), width=max(1, int(4*s)), joint='curve')
    for k, a in ((0, 0), (1, 30)):
        d.polygon([P(0,-18), P(-60-a, -140-45*f+a*.3), P(-135-a, -150-50*f), P(-150-a, -112-40*f), P(-55, -20)], fill=(190,215,245,150-60*k), outline=(120,140,180,220))
    for i, (kx, ky, fx, fy) in enumerate(((40,40,85,125), (0,55,-5,150), (-35,45,-110,120))):
        d.line([P(15-i*20, 10), P(kx, ky), P(fx, fy+5*math.sin(u*6+i))], fill=body, width=max(2, int(6*s)), joint='curve')
    for i in range(6):
        cx = -38 - i*26; cy = 8 + i*i*1.6
        ell(cx, cy, 24-i*2, 22-i*2.4, fill=body)
        ell(cx, cy, 6, 20-i*2.4, fill=(220,190,150,170))
    ell(5, 0, 40, 32, fill=body)
    ell(52, -10, 26, 24, fill=body)
    ell(62, -16, 13, 13, fill=(200,60,45)); ell(66, -20, 4, 4, fill=(255,255,255))
    d.line([P(70, 2), P(112, 45), P(132, 92)], fill=body, width=max(2, int(7*s)), joint='curve')
    for dy in (-26, -6):
        d.line([P(68, -30), P(108, -62+dy), P(140, -60+dy)], fill=body, width=max(1, int(3*s)))

def leaf(d, x, y, rx, ry, col=(55,130,60)):
    pts = [(x+rx*math.cos(a), y+ry*math.sin(a)*(abs(math.sin(a))**.3)) for a in [i*math.pi/20 for i in range(40)]]
    d.polygon(pts, fill=col); d.line([(x-rx, y), (x+rx, y)], fill=(150,200,120), width=7)
    for i in range(-3, 4):
        d.line([(x+i*rx/5, y), (x+i*rx/5+rx/6, y-ry*.6)], fill=(150,200,120,160), width=4)
        d.line([(x+i*rx/5, y), (x+i*rx/5+rx/6, y+ry*.6)], fill=(150,200,120,160), width=4)

def night(d, u):
    vgrad(d, (8,14,45), (40,60,105))
    stars(d, u)
    glow(d, 780, 170, 130, (255,250,210), 14); d.ellipse([705, 95, 855, 245], fill=(250,245,215))
    d.ellipse([-300, 960, 620, 1500], fill=(18,60,45)); d.ellipse([350, 1000, 1300, 1500], fill=(12,45,35))

def b_verse12(d, u, D):
    night(d, u)
    L = [('﴿إِنَّ اللَّهَ لَا يَسْتَحْيِي', (255,255,255)), ('أَن يَضْرِبَ مَثَلًا مَّا', (255,255,255)), ('بَعُوضَةً فَمَا فَوْقَهَا﴾', (255,215,90))]
    for i, (l, c) in enumerate(L):
        if u > .2 + i*D*.2: T(d, (480, 340 + i*170), l, 76, c)
    mosq(d, 480 + 260*math.sin(u*1.1), 960 + 70*math.sin(u*2.3), 1.15, u, 1 if math.cos(u*1.1) > 0 else -1, (210,190,170))

def b_sabab(d, u, D):
    vgrad(d, (255,150,80), (250,215,150))
    glow(d, 480, 700, 200, (255,240,180), 22); d.ellipse([360, 620, 600, 860], fill=(255,225,120))
    d.ellipse([-200, 800, 700, 1500], fill=(190,125,70)); d.ellipse([300, 860, 1200, 1500], fill=(165,105,60))
    cx, cy = 190, 230
    for i in range(10):
        a = i*math.pi/5
        d.line([(cx, cy), (cx+180*math.cos(a), cy+180*math.sin(a))], fill=(255,255,255,210), width=3)
    for r in (45, 85, 125, 170):
        d.line([(cx+r*math.cos(i*math.pi/5), cy+r*math.sin(i*math.pi/5)) for i in range(11)], fill=(255,255,255,210), width=3)
    sy = cy + 40 + 90*abs(math.sin(u*.9))
    d.line([(cx, cy), (cx, sy)], fill=(70,50,40), width=3)
    d.ellipse([cx-22, sy-18, cx+22, sy+24], fill=(40,28,30))
    for i in range(4):
        for sd in (-1, 1): d.line([(cx+sd*12, sy), (cx+sd*42, sy-18+i*13), (cx+sd*55, sy+i*15)], fill=(40,28,30), width=5)
    fx, fy = 720+90*math.sin(u*3), 250+60*math.sin(u*4.3)
    for sd in (-1, 1): d.ellipse([fx+sd*8-25, fy-45-10*math.sin(u*40), fx+sd*30+25, fy-5], fill=(220,235,255,170))
    d.ellipse([fx-30, fy-20, fx+30, fy+24], fill=(50,45,50))
    for i, x in enumerate((210, 740)):
        d.ellipse([x-75, 900, x+75, 1050], fill=(60,35,45)); d.pieslice([x-130, 1020, x+130, 1300], 180, 360, fill=(60,35,45))
        if u > D*(.25 + .2*i): lab(d, x + (60 if i == 0 else -50), 800 - i*190, 'مَاذَا أَرَادَ اللَّهُ؟', (255,230,200), 48)

def b_haya(d, u, D):
    vgrad(d, (90,110,150), (210,225,240))
    r = ease(u/(D*.7))
    y = 900 - 480*r
    for i in range(16):
        a = i*math.pi/8 + u*.2
        d.line([(480+160*math.cos(a), y+160*math.sin(a)), (480+(230+250*r)*math.cos(a), y+(230+250*r)*math.sin(a))], fill=(255,220,110,150), width=14)
    glow(d, 480, y, 220, (255,230,140), 24); d.ellipse([350, y-130, 610, y+130], fill=(255,205,60))
    for i, (cx, cy) in enumerate(((330, 420), (640, 520), (470, 640))):
        x = cx + (1 if i % 2 else -1)*560*r
        for dx, dy, rr in ((-80,10,75), (0,-30,100), (90,10,70)):
            d.ellipse([x+dx-rr, cy+dy-rr, x+dx+rr, cy+dy+rr], fill=(245,246,250,235))
    d.polygon([(0, 1200), (0, 900), (250, 760), (470, 960), (720, 780), (960, 940), (960, 1200)], fill=(60,90,70))
    if u > D*.45: lab(d, 480, 1100, 'الْحَقُّ لَا يُسْتَحْيَا مِنْ بَيَانِهِ', (255,240,200), 54)

def b_macro(d, u, D):
    vgrad(d, (30,80,55), (130,180,100))
    for i in range(14):
        glow(d, (i*173) % 960, (i*241) % 1200, 40+i*3, (210,255,180), 9)
    leaf(d, 480, 880, 520, 200)
    k = 1.9 + .35*ease(u/D)
    mosq(d, 540, 640 + 10*math.sin(u*2), k, u*.45)
    for i, (t, x, y, px, py, f) in enumerate((('جَنَاحَانِ', 220, 190, 330, 400, .12), ('خُرْطُومٌ دَقِيقٌ', 670, 1055, 790, 800, .4), ('سِتُّ أَرْجُلٍ', 240, 1055, 380, 850, .65))):
        if u > D*f:
            d.line([(x, y), (px, py)], fill=(255,255,255,230), width=5); d.ellipse([px-10, py-10, px+10, py+10], fill=(255,207,58))
            lab(d, x, y, t)

def b_sense(d, u, D):
    vgrad(d, (5,5,20), (25,15,45))
    stars(d, u, 16, 300)
    for i, (x, y, r) in enumerate(((300, 880, 150), (460, 910, 120), (600, 940, 100), (190, 820, 110))):
        glow(d, x, y, r, (255,70,40), 20)
        d.ellipse([x-r*.75, y-r*.55, x+r*.75, y+r*.55], fill=(235,110,50,190))
    for i, (x1, y1) in enumerate(((760, 860), (790, 930), (770, 1000), (700, 1060))):
        d.line([(600, 940), (x1, y1)], fill=(235,110,50,230), width=52); d.ellipse([x1-26, y1-26, x1+26, y1+26], fill=(245,135,60))
    d.line([(0, 870), (300, 890), (600, 940)], fill=(235,110,50,230), width=170, joint='curve')
    for i in range(9):
        p = (u*.35 + i/9) % 1
        x = 190 + 520*p; y = 720 - 420*p + 40*math.sin(p*9+i)
        d.ellipse([x-20-40*p, y-20-40*p, x+20+40*p, y+20+40*p], outline=(150,220,255,int(200*(1-p))), width=6)
    q = ease(u/(D*.85))
    mosq(d, 830 - 420*q, 300 + 380*q + 25*math.sin(u*5), 1.0, u, -1, (215,200,190))
    lab(d, 480, 110, 'تَلْتَقِطُ نَفَسَكَ وَحَرَارَتَكَ', (170,225,255), 58)

def fly_(d, x, y, s, u):
    for sd in (-1, 1): d.ellipse([x+sd*5*s-35*s, y-70*s-12*s*math.sin(u*40), x+sd*45*s+35*s, y-8*s], fill=(215,230,250,180))
    d.ellipse([x-45*s, y-30*s, x+45*s, y+36*s], fill=(45,45,55)); d.ellipse([x+25*s, y-22*s, x+75*s, y+22*s], fill=(150,45,45))
    for i in range(-1, 2): d.line([(x+i*24*s, y+25*s), (x+i*38*s, y+70*s)], fill=(30,30,35), width=int(7*s)+1)

def eagle(d, x, y, s, u):
    f = 60*math.sin(u*5)
    d.polygon([(x-30*s, y), (x-290*s, y-(70+f)*s), (x-230*s, y+25*s), (x-40*s, y+40*s)], fill=(110,70,40))
    d.polygon([(x+30*s, y), (x+290*s, y-(70+f)*s), (x+230*s, y+25*s), (x+40*s, y+40*s)], fill=(110,70,40))
    d.ellipse([x-55*s, y-30*s, x+55*s, y+90*s], fill=(95,58,35)); d.ellipse([x-30*s, y-75*s, x+30*s, y-15*s], fill=(245,240,230))
    d.polygon([(x-10*s, y-38*s), (x+10*s, y-38*s), (x, y-10*s)], fill=(240,180,40))

def b_bigger(d, u, D):
    vgrad(d, (90,170,235), (200,230,250))
    d.ellipse([-300, 960, 700, 1600], fill=(100,165,80)); d.ellipse([300, 1010, 1300, 1600], fill=(80,145,65))
    lab(d, 480, 100, 'أَكْبَرُ مِنْهَا', (255,215,90), 64)
    mosq(d, 800, 930, .55, u)
    if u > D*.2: fly_(d, 580, 790, 1.0, u)
    if u > D*.4:
        d.line([(300, 200), (300, 560+20*math.sin(u*2))], fill=(240,240,240), width=4)
        y = 560+20*math.sin(u*2); d.ellipse([255, y-35, 345, y+60], fill=(40,30,35))
        for i in range(4):
            for sd in (-1, 1): d.line([(300+sd*20, y), (300+sd*90, y-45+i*30), (300+sd*125, y+i*40)], fill=(40,30,35), width=9)
    if u > D*.6: eagle(d, 640 - 60*math.sin(u), 360, 1.15, u)
    arrow(d, (880, 1100), (130, 300), ease((u - D*.3)/(D*.5)), (255,207,58), 12)

def wing(d, x, y, s, u):
    pts = [(x-380*s, y+90*s), (x-200*s, y-140*s), (x+180*s, y-200*s), (x+390*s, y-110*s), (x+330*s, y+30*s), (x+40*s, y+120*s)]
    d.polygon(pts, fill=(185,215,250,130), outline=(235,245,255,255))
    for px, py in ((390,-110), (300,-170), (330,30), (180,-80), (40,120)):
        d.line([(x-380*s, y+90*s), (x-80*s, y+(py*.35)*s), (x+px*s, y+py*s)], fill=(240,248,255,230), width=max(2, int(5*s)), joint='curve')
    for i in range(30):
        d.ellipse([x+(-200+(i*61)%520)*s, y+(-120+(i*47)%190)*s, x+(-200+(i*61)%520)*s+6, y+(-120+(i*47)%190)*s+6], fill=(255,255,255,210))

def b_smaller(d, u, D):
    vgrad(d, (10,30,60), (25,80,100))
    z = ease((u - D*.15)/(D*.55))
    lab(d, 480, 100, 'أَوْ: مَا فَاقَهَا فِي الصِّغَرِ', (255,215,90), 58)
    mosq(d, 480, 620 - 200*z, 1.9*(1-z) + .5, u*.5, 1, (220,200,180))
    if z > .05: wing(d, 480, 820, z*1.05, u)
    cx, cy = 300 + 260*z, 800
    d.ellipse([cx-190, cy-190, cx+190, cy+190], outline=(255,207,58), width=18)
    d.line([(cx+135, cy+135), (cx+300, cy+300)], fill=(160,110,50), width=40)
    if u > D*.6: lab(d, 480, 1070, 'حَتَّى جَنَاحُهَا!', size=60)

def b_dunya(d, u, D):
    vgrad(d, (20,8,45), (70,35,90)); stars(d, u, 60, 1200)
    tilt = 110*ease((u - D*.35)/(D*.4))
    d.polygon([(440, 1120), (520, 1120), (492, 470), (468, 470)], fill=(200,160,60)); d.ellipse([350, 1090, 610, 1160], fill=(170,130,45))
    ly = (480 - tilt, 480 + tilt)
    d.line([(190, ly[0]), (770, ly[1])], fill=(235,195,80), width=22); d.ellipse([455, 455, 505, 505], fill=(255,225,130))
    for i, x in enumerate((190, 770)):
        py = ly[i] + 290
        for dx in (-120, 120): d.line([(x, ly[i]), (x+dx, py)], fill=(235,195,80), width=6)
        d.pieslice([x-135, py-60, x+135, py+60], 0, 180, fill=(235,195,80))
    y = ly[1] + 190
    glow(d, 770, y, 100, (90,180,255), 18); d.ellipse([665, y-105, 875, y+105], fill=(50,130,215))
    off = (u*40) % 90
    for dx, dy, r in ((-45,-30,38), (30,10,48), (-20,55,26), (55,-55,22)):
        d.ellipse([770+dx-r, y+dy-r*.7, 770+dx+r, y+dy+r*.7], fill=(80,170,90))
    wing(d, 190, ly[0]+240, .32, u)
    lab(d, 190, ly[0]-70, 'جَنَاحُ بَعُوضَةٍ', size=44); lab(d, 770, ly[1]-70, 'الدُّنْيَا', size=48)
    if u > D*.7: lab(d, 480, 150, 'لَا تَعْدِلُهُ عِنْدَ اللَّهِ!', (255,215,90), 62)

def flower(d, x, y, g, col):
    if g <= 0: return
    h = 190*g
    d.line([(x, y), (x, y-h)], fill=(45,130,55), width=12)
    d.ellipse([x-55*g, y-h*.55, x, y-h*.3], fill=(70,160,70))
    for i in range(6):
        a = i*math.pi/3
        px, py = x+38*g*math.cos(a), y-h+38*g*math.sin(a)
        d.ellipse([px-30*g, py-30*g, px+30*g, py+30*g], fill=col)
    d.ellipse([x-22*g, y-h-22*g, x+22*g, y-h+22*g], fill=(255,210,60))

def b_two12(d, u, D):
    vgrad(d, (110,135,170), (200,215,235))
    d.rectangle([480, 820, 960, 1200], fill=(120,80,50))
    d.polygon([(0, 1200), (0, 880), (130, 800), (300, 860), (480, 810), (480, 1200)], fill=(120,118,120))
    for x0 in (240, 720):
        for dx, dy, r in ((-90,10,70), (0,-30,95), (95,10,65)):
            d.ellipse([x0+dx-r, 220+dy-r, x0+dx+r, 220+dy+r], fill=(235,238,245))
        for i in range(26):
            x = x0-150+(i*53) % 300; y = 310+(u*520+i*97) % 500
            d.line([(x, y), (x-6, y+34)], fill=(70,140,230), width=7)
    for i, x in enumerate((560, 680, 800, 900)):
        flower(d, x, 1000+(i % 2)*90, ease((u - D*(.15+.1*i))/(D*.3)), [(230,80,110), (150,90,210), (255,140,40), (230,80,110)][i])
    for i in range(5):
        x = 60+i*95; d.line([(x, 930+i*30 % 70), (x+40, 990), (x+20, 1080)], fill=(70,68,72), width=7)
    lab(d, 720, 90, '﴿وَيَهْدِي بِهِ كَثِيرًا﴾', (160,240,160), 46)
    lab(d, 240, 90, '﴿يُضِلُّ بِهِ كَثِيرًا﴾', (255,170,150), 46)
    lab(d, 480, 1085, 'مَطَرٌ وَاحِدٌ .. وَأَرْضَانِ', size=54)

def link_(d, x, y, col):
    d.rounded_rectangle([x-85, y-48, x+85, y+48], 48, outline=col, width=28)

def b_fasiq(d, u, D):
    vgrad(d, (25,20,30), (70,45,45))
    b = ease((u - D*.3)/(D*.2))
    for i in range(3):
        link_(d, 110+i*125 - 40*b, 560, (200,200,210)); link_(d, 850-i*125 + 40*b, 560, (200,200,210))
    if b < .5: link_(d, 480, 560, (255,207,58))
    else:
        for i in range(10):
            a = i*math.pi/5
            d.line([(480+50*math.cos(a), 560+50*math.sin(a)), (480+(90+90*b)*math.cos(a), 560+(90+90*b)*math.sin(a))], fill=(255,120,70), width=12)
        d.arc([380, 490, 500, 640], 90, 270, fill=(255,207,58), width=28)
        d.arc([480, 520, 600, 670], 270, 90, fill=(255,207,58), width=28)
    lab(d, 480, 230, '﴿الَّذِينَ يَنقُضُونَ عَهْدَ اللَّهِ﴾', (255,190,160), 56)
    lab(d, 480, 920, 'الْفَاسِقُ: الْخَارِجُ عَنِ الطَّاعَةِ', size=52)

def b_ulama(d, u, D):
    vgrad(d, (10,22,50), (45,60,95))
    glow(d, 480, 760, 260, (255,225,130), 22)
    for i in range(30):
        p = (u*.3 + i/30) % 1
        x = 480 + (((i*137) % 600) - 300)*(.3+p); y = 800 - 640*p
        sparkle(d, x, y, 16*(1-p)+4, (255,230,140))
    d.polygon([(110, 760), (480, 850), (850, 760), (850, 1000), (480, 1100), (110, 1000)], fill=(250,238,210), outline=(150,100,40), width=8)
    d.line([(480, 850), (480, 1100)], fill=(150,100,40), width=8)
    for i in range(4):
        d.line([(170, 820+i*45), (430, 882+i*45)], fill=(150,120,90), width=7)
        d.line([(790, 820+i*45), (530, 882+i*45)], fill=(150,120,90), width=7)
    T(d, (480, 200), '﴿وَتِلْكَ الْأَمْثَالُ نَضْرِبُهَا لِلنَّاسِ', 52, (255,255,255))
    T(d, (480, 310), 'وَمَا يَعْقِلُهَا إِلَّا الْعَالِمُونَ﴾', 58, (255,215,90))

def b_sum12(d, u, D):
    night(d, u)
    for i, (l, c) in enumerate((('الْحَقُّ لَا يُسْتَحْيَا مِنْهُ', (255,230,150)), ('فِي الصَّغِيرِ آيَةٌ عَظِيمَةٌ', (170,240,170)), ('الدُّنْيَا لَا تَسْتَحِقُّ الْغُرُورَ', (170,220,255)), ('تَأَمَّلِ الْمَثَلَ لِتَهْتَدِيَ', (255,180,160)))):
        p = ease((u - D*.14*i)*1.6)
        if p <= 0: continue
        y = 320 + i*200 + 8*math.sin(u*2+i)
        glow(d, 480, y, 130, c, 8); lab(d, 480 - (1-p)*900, y, l, c, 56)
    mosq(d, 480+300*math.sin(u), 1110+20*math.sin(u*3), .7, u, 1 if math.cos(u) > 0 else -1, (210,190,170))

SC = dict(blank=b_blank, verse=b_verse12, sabab=b_sabab, haya=b_haya, macro=b_macro, sense=b_sense, bigger=b_bigger, smaller=b_smaller, dunya=b_dunya, two=b_two12, fasiq=b_fasiq, ulama=b_ulama, sum=b_sum12)
PTR = {}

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


# ---------------------------------------------------------------- script: (speaker, text, mode, board)
S = [
 (6, 'يَا إِلَهِي! رَجُلٌ وَاحِدٌ فِي وَجْهِ فِرْعَوْنَ وَمَلَئِهِ؟!', 'gasp', 'court'),
 (3, 'هَذَا مُؤْمِنُ آلِ فِرْعَوْنَ يَا نَايِفُ، كَانَ يَكْتُمُ إِيمَانَهُ.', 'spk', 'court'),
 (0, '', 'play', 'secret'),
 (5, 'وَمَا الَّذِي جَعَلَهُ يَتَكَلَّمُ؟', 'spk', 'secret'),
 (3, 'أَرَادَ فِرْعَوْنُ قَتْلَ مُوسَى عَلَيْهِ السَّلَامُ، فَقَالَ الْمُؤْمِنُ:', 'spkP', 'secret'),
 (3, '﴿أَتَقْتُلُونَ رَجُلًا أَن يَقُولَ رَبِّيَ اللَّهُ', 'board', 'v28'),
 (3, 'وَقَدْ جَاءَكُم بِالْبَيِّنَاتِ مِن رَّبِّكُمْ﴾.', 'board', 'v28'),
 (1, 'أَنَا لَوْ كُنْتُ مَكَانَهُ لَصَرَخْتُ فِيهِمْ!', 'spk', 'v28'),
 (3, 'وَهُوَ لَمْ يَصْرُخْ، تَعَلَّمْ كَيْفَ خَاطَبَهُمْ.', 'spkP', 'v28'),
 (3, 'قَالَ: ﴿يَا قَوْمِ﴾، فَأَشْعَرَهُمْ أَنَّهُ وَاحِدٌ مِنْهُمْ.', 'board', 'qawm'),
 (3, 'وَقَالَ: ﴿فَمَن يَنصُرُنَا﴾، فَجَعَلَ نَفْسَهُ مَعَهُمْ.', 'board', 'qawm'),
 (4, 'وَكَيْفَ أَقْنَعَهُمْ؟', 'ask', 'qawm'),
 (0, '﴿وَإِن يَكُ كَاذِبًا فَعَلَيْهِ كَذِبُهُ', 'board', 'scale'),
 (0, 'وَإِن يَكُ صَادِقًا يُصِبْكُم بَعْضُ الَّذِي يَعِدُكُمْ﴾.', 'board', 'scale'),
 (3, 'بَدَأَ بِمَا يَقْبَلُونَهُ، لِيَسْمَعُوا مَا بَعْدَهُ.', 'spkP', 'scale'),
 (0, '', 'play', 'past'),
 (2, 'ذَكَّرَهُمْ بِمَنْ هَلَكَ قَبْلَهُمْ!', 'gasp', 'past'),
 (3, 'نَعَمْ، وَقَالَ: ﴿إِنِّي أَخَافُ عَلَيْكُم﴾، تَخْوِيفَ مُشْفِقٍ.', 'board', 'past'),
 (5, 'وَهَلِ اكْتَفَى بِالتَّخْوِيفِ؟', 'spk', 'past'),
 (3, '﴿إِنَّمَا هَٰذِهِ الْحَيَاةُ الدُّنْيَا مَتَاعٌ', 'board', 'dar'),
 (3, 'وَإِنَّ الْآخِرَةَ هِيَ دَارُ الْقَرَارِ﴾.', 'board', 'dar'),
 (3, '﴿مَا لِي أَدْعُوكُمْ إِلَى النَّجَاةِ وَتَدْعُونَنِي إِلَى النَّارِ﴾.', 'board', 'call'),
 (4, 'وَهَلْ قَبِلُوا مِنْهُ؟', 'ask', 'call'),
 (3, 'لَمْ يَقْبَلُوا، فَقَالَ لَهُمْ:', 'spk', 'call'),
 (3, '﴿فَسَتَذْكُرُونَ مَا أَقُولُ لَكُمْ وَأُفَوِّضُ أَمْرِي إِلَى اللَّهِ﴾.', 'board', 'tafwid'),
 (0, '', 'play', 'saved'),
 (6, 'سُبْحَانَ اللَّهِ! نَجَّاهُ اللَّهُ!', 'gasp', 'saved'),
 (3, '﴿فَوَقَاهُ اللَّهُ سَيِّئَاتِ مَا مَكَرُوا وَحَاقَ بِآلِ فِرْعَوْنَ سُوءُ الْعَذَابِ﴾.', 'board', 'saved'),
 (1, 'أَنَا إِذَا نَصَحْتُ أَخِي قُلْتُ لَهُ: يَا جَاهِلُ!', 'spk', 'saved'),
 (3, 'بَلْ قُلْ: يَا أَخِي، فَالرِّفْقُ لَا يَكُونُ فِي شَيْءٍ إِلَّا زَانَهُ.', 'board', 'sum'),
 (0, 'وَانْصَحْ بِعِلْمٍ وَشَفَقَةٍ، وَالْهِدَايَةُ بِيَدِ اللَّهِ.', 'board', 'sum'),
 (0, 'ضَعْ إِعْجَابًا وَتَعْلِيقًا،', 'spk', 'sum'),
 (0, 'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.', 'end', 'sum'),
 (0, 'جَزَاكَ اللَّهُ خَيْرًا.', 'end', 'sum'),
]
# timing (provisional, no voice)
chunks, t = [], 1.0
for i, (sp, tx, mode, bd) in enumerate(S):
    n = len([w for w in tx.split() if len(w) > 1])
    dur = max(1.8, n * (0.72 if '﴿' in tx[:1] or (bd == 'verse' and mode == 'board') else 0.56) + 0.3)
    if mode == 'drop': dur = 3.2
    if mode == 'play': dur = 5.5
    chunks.append(dict(sp=sp, tx=tx, mode=mode, bd=bd, a=t, b=t + dur))
    gap = 0.7 if i + 1 < len(S) and S[i + 1][0] != sp else 0.2
    t += dur + gap
TOTAL = t + 1.6
spans = {}
for c in chunks:
    if c['bd']:
        a, b = spans.get(c['bd'], (c['a'], c['b'])); spans[c['bd']] = (min(a, c['a']), max(b, c['b']))
# a scene's own animation runs while it is being explained, not during the next question
for k in spans:
    own = [c for c in chunks if c['bd'] == k and c['mode'] in ('board', 'spkP', 'end', 'play')]
    if own: spans[k] = (own[0]['a'], own[-1]['b'])
DROP = dict(a=-10.0)

# ---------------------------------------------------------------- board rendering
def verse_big(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u >= D*.6*i/len(L): T(d, (480, top + i*step), l, 76, c)

def king(d, x, y, s=1.0, col=(70,20,30)):
    man(d, x, y, s, col); crown(d, x, y-245*s, 1.2*s)

def pill_(d, y, t, col, size=52, x=480, half=390, h=85):
    d.rounded_rectangle([x-half,y-h,x+half,y+h], 30, fill=(20,30,60,235), outline=(255,207,58), width=6)
    T(d, (x,y), t, size, col)

def b_court(d, u, D):
    vgrad(d, (45,8,16), (120,50,30))
    for x in (60,900): d.rectangle([x-30,250,x+30,900], fill=(110,70,50)); glow(d, x, 300, 80, (255,170,60), 24)
    d.rectangle([0,900,960,1200], fill=(65,35,30))
    d.rectangle([560,560,860,900], fill=(150,110,40), outline=(255,207,58), width=8)
    king(d, 710, 850, 1.5)
    for x in (380,470): man(d, x, 900, 1.0, (45,18,22))
    p = ease(u/1.2); x = -60 + 220*p
    glow(d, x, 780, 170, (255,235,160), 20); man(d, x, 950, 1.35, (235,225,200))
    lab(d, 480, 150, 'رَجُلٌ وَاحِدٌ أَمَامَهُمْ!', W_, 62)

def b_secret(d, u, D):
    night(d, u)
    man(d, 480, 900, 2.4, (28,34,58))
    s = 55 + 9*math.sin(u*4)
    glow(d, 480, 590, 150, (255,215,90), 30); heart(d, 480, 590, s, (255,205,70))
    lab(d, 480, 150, '﴿يَكْتُمُ إِيمَانَهُ﴾', G_, 80)
    if u > D*.4: lab(d, 480, 1030, 'ثُمَّ نَطَقَ حِينَ أَرَادُوا الْقَتْلَ', W_, 46)

def b_v28(d, u, D):
    verse_big(d, u, D, [('﴿أَتَقْتُلُونَ رَجُلًا', W_), ('أَن يَقُولَ رَبِّيَ اللَّهُ', G_), ('وَقَدْ جَاءَكُم بِالْبَيِّنَاتِ', B_), ('مِن رَّبِّكُمْ﴾', B_)], 300, 200)

def b_qawm(d, u, D):
    vgrad(d, (25,45,80), (215,165,120))
    for i,x in enumerate((110,250,390,570,710,850)): man(d, x, 900+(i%2)*50, 1.0, (40,30,45))
    glow(d, 480, 950, 150, (255,235,160), 22); man(d, 480, 1010, 1.25, (235,225,200))
    lab(d, 480, 150, '﴿يَا قَوْمِ﴾', G_, 100)
    if u > D*.35: lab(d, 480, 310, 'أَنَا مِنْكُمْ وَأَخَافُ عَلَيْكُمْ', W_, 48)
    if u > D*.6: lab(d, 480, 450, '﴿فَمَن يَنصُرُنَا﴾', B_, 66)

def b_scale(d, u, D):
    night(d, u)
    lab(d, 480, 140, 'حُجَّةٌ هَادِئَةٌ', G_, 66)
    for i,(a,b,c) in enumerate((('إِنْ كَانَ كَاذِبًا', 'فَعَلَيْهِ كَذِبُهُ', W_), ('وَإِنْ كَانَ صَادِقًا', 'أَصَابَكُمْ بَعْضُ وَعِيدِهِ', R_))):
        p = ease((u-D*.28*i)*2)
        if p <= 0: continue
        y = 400+i*340
        d.rounded_rectangle([80,y-130,880,y+140], 36, fill=(20,30,60,235), outline=(255,207,58), width=6)
        T(d, (480,y-55), a, 58, B_); T(d, (480,y+60), b, 54, c)
    if u > D*.65: lab(d, 480, 1045, 'فَلِمَاذَا تَقْتُلُونَهُ؟', G_, 58)

def b_past(d, u, D):
    vgrad(d, (25,22,32), (95,70,55))
    for i in range(30):
        x=(i*131+u*260)%1000-20; y=420+(i*89)%600
        d.line([(x,y),(x+45,y-8)], fill=(190,160,120,120), width=5)
    for i,(n,x) in enumerate((('نُوحٍ',760),('عَادٌ',480),('ثَمُودُ',200))):
        p = ease((u-D*.16*i)*2)
        if p <= 0: continue
        y = 900+200*(1-p)
        d.rounded_rectangle([x-115,y-330,x+115,y+60], 100, fill=(120,112,100), outline=(60,55,50), width=8)
        T(d, (x,y-180), 'قَوْمُ' if i==0 else n, 52, W_); 
        if i==0: T(d, (x,y-90), n, 52, W_)
    d.rectangle([0,950,960,1200], fill=(70,52,38))
    lab(d, 480, 150, '﴿مِّثْلَ يَوْمِ الْأَحْزَابِ﴾', R_, 60)
    if u > D*.5: lab(d, 480, 1045, 'أَخَافُ عَلَيْكُمْ', W_, 60)

def b_dar(d, u, D):
    land(d, (120,180,230), (245,215,170), (175,140,90))
    p = ease(u/(D*.8))
    d.polygon([(590,760),(750,480+150*p),(910,760)], fill=(150,110,80), outline=(80,55,40))
    lab(d, 750, 860, 'مَتَاعٌ', R_, 58)
    glow(d, 240, 600, 180, (255,245,190), 22)
    d.rectangle([90,520,390,760], fill=(245,240,225), outline=(255,190,40), width=10)
    d.polygon([(60,520),(240,360),(420,520)], fill=(40,130,90), outline=(255,190,40))
    d.rounded_rectangle([205,640,275,760], 30, fill=(120,75,45))
    lab(d, 240, 860, 'دَارُ الْقَرَارِ', G_, 58)
    lab(d, 480, 150, 'دُنْيَا تَزُولُ.. وَآخِرَةٌ تَبْقَى', W_, 52)

def b_call(d, u, D):
    vgrad(d, (10,14,35), (40,35,55))
    d.polygon([(480,1200),(170,380),(360,380),(560,1200)], fill=(60,140,110))
    d.polygon([(420,1200),(620,380),(800,380),(560,1200)], fill=(150,55,35))
    glow(d, 265, 360, 130, (200,255,210), 28); glow(d, 710, 400, 120, (255,120,40), 24)
    flames(d, 710, 420, .7, u)
    man(d, 480, 1100, 1.1, (235,225,200))
    lab(d, 265, 170, '﴿النَّجَاةِ﴾', (170,240,170), 66)
    lab(d, 710, 170, '﴿النَّارِ﴾', R_, 66)

def b_tafwid(d, u, D):
    verse_big(d, u, D, [('﴿فَسَتَذْكُرُونَ مَا أَقُولُ لَكُمْ', W_), ('وَأُفَوِّضُ أَمْرِي إِلَى اللَّهِ', G_), ('إِنَّ اللَّهَ بَصِيرٌ بِالْعِبَادِ﴾', B_)], 320, 220)

def b_saved(d, u, D):
    night(d, u)
    r = 300*ease(u/1.5)+1
    glow(d, 480, 720, 260, (170,230,255), 22)
    d.arc([480-r,720-r,480+r,720+r], 180, 360, fill=(255,215,90), width=16)
    man(d, 480, 850, 1.6, (235,225,200))
    for i,x in enumerate((70,890)): man(d, x, 930, 1.1, (80,30,30))
    lab(d, 480, 150, '﴿فَوَقَاهُ اللَّهُ﴾', G_, 90)
    if u > D*.45: lab(d, 480, 1040, '﴿سَيِّئَاتِ مَا مَكَرُوا﴾', W_, 56)

def b_sum(d, u, D):
    night(d, u)
    lab(d, 480, 140, 'كَيْفَ تَنْصَحُ؟', G_, 66)
    for i,(t,c) in enumerate((('قَرِّبْهُ: يَا أَخِي', W_), ('حَاوِرْهُ بِالْحُجَّةِ لَا بِالصُّرَاخِ', B_), ('أَشْعِرْهُ أَنَّكَ تَخَافُ عَلَيْهِ', (170,240,170)), ('ثُمَّ فَوِّضِ الْأَمْرَ لِلَّهِ', G_))):
        p = ease((u-D*.17*i)*2)
        if p <= 0: continue
        pill_(d, 340+i*210, t, c, 50, 480-(1-p)*900, 400, 80)

SC = dict(blank=b_blank, court=b_court, secret=b_secret, v28=b_v28, qawm=b_qawm, scale=b_scale, past=b_past, dar=b_dar, call=b_call, tafwid=b_tafwid, saved=b_saved, sum=b_sum)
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
    if key in ('secret', 'saved'):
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

def coeffs(dst, src):
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float))

def paste_quad(base, tex, quad, mask=None, shadow=0):
    x0 = max(0, int(min(p[0] for p in quad)) - 4); y0 = max(0, int(min(p[1] for p in quad)) - 4)
    x1 = min(base.width, int(max(p[0] for p in quad)) + 4); y1 = min(base.height, int(max(p[1] for p in quad)) + 4)
    if x1 <= x0 or y1 <= y0: return
    local = [(x - x0, y - y0) for x, y in quad]
    tw, th = tex.size
    cf = coeffs(local, [(0, 0), (tw, 0), (tw, th), (0, th)])
    size = (x1 - x0, y1 - y0)
    w = tex.transform(size, Image.PERSPECTIVE, cf, Image.BICUBIC)
    if mask is None:
        m = Image.new('L', (size[0] * 2, size[1] * 2), 0)
        ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in local], fill=255)
        m = m.resize(size, Image.LANCZOS)
        if shadow:
            sh = m.filter(ImageFilter.GaussianBlur(12)).point(lambda v: v * shadow // 255)
            base.paste((20, 8, 4), (x0 + 14, y0 + 22), sh)
    else:
        m = mask.crop((x0, y0, x1, y1))
    base.paste(w, (x0, y0), m)

def project(name, P, out):
    m = meta[name]; ro = np.array(m['cam']); ta = np.array(m['ta'])
    fw = ta - ro; fw /= np.linalg.norm(fw); rt = np.cross(fw, (0, 1, 0)); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
    th = math.tan(math.radians(m['fov'] / 2)); q = np.array(P) - ro; z = q @ fw
    ow, oh = out
    return (((q @ rt / z) / (th * m['w'] / m['h']) + 1) / 2 * ow, (1 - (q @ up / z) / th) / 2 * oh, (oh / 2) / (z * th))

def quad3d(yaw, lift=0.0):
    r = np.array((math.cos(yaw), 0, -math.sin(yaw))); f = np.array((math.sin(yaw), 0, math.cos(yaw)))
    c = np.array((0, 0.447 + lift, -0.55))
    return [c - r * .36 - f * .45, c + r * .36 - f * .45, c + r * .36 + f * .45, c - r * .36 + f * .45]

def keymask(im):
    a = np.asarray(im).astype(int)
    m = (a[..., 0] > 120) & (a[..., 2] > 120) & (a[..., 1] < a[..., 0] // 2) & (a[..., 1] < a[..., 2] // 2) & (abs(a[..., 0] - a[..., 2]) < 50)
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))

@functools.lru_cache(None)
def shot(name, size=(W, H)):
    im = Image.open('ym/%s.png' % name).convert('RGB').resize(size, Image.LANCZOS)
    mask = keymask(im)
    a = np.array(im); m = np.asarray(mask) > 0; a[m] = (240, 238, 232)
    return Image.fromarray(a), mask

def with_board(name, bd, t, size=(W, H)):
    im, mask = shot(name, size)
    im = im.copy()
    yaw = meta[name]['yaw']
    if yaw is not None and bd:
        quad = [project(name, p, size)[:2] for p in quad3d(yaw)]
        paste_quad(im, board(bd, t), quad, mask=mask)
    return im

# ---------------------------------------------------------------- overlays
@functools.lru_cache(None)
def hand(kind):
    im = Image.open('ym/%s.png' % kind).convert('RGB')
    m = keymask(im).point(lambda v: 255 - v).filter(ImageFilter.MinFilter(3))
    im = im.convert('RGBA'); im.putalpha(m)
    a = np.asarray(m); ys, xs = np.nonzero(a)
    k = np.argmin(xs + ys)  # finger tip
    return im.resize((630, 900), Image.LANCZOS), (xs[k] * .9 + 8, ys[k] * .9 + 8)

def pill(d, cx, cy, text, size, fill=(12, 14, 22, 215), col='white', edge=(255, 207, 58)):
    w = d.textlength(text, font=FB(size), direction='rtl', language='ar')
    d.rounded_rectangle([cx - w / 2 - 34, cy - size * .85, cx + w / 2 + 34, cy + size * .85], size, fill=fill, outline=edge, width=3)
    T(d, (cx, cy), text, size, col)

def wrap(d, text, size, maxw):
    lines, cur = [], ''
    for w in text.split():
        s = (cur + ' ' + w).strip()
        if cur and d.textlength(s, font=FB(size), direction='rtl', language='ar') > maxw: lines.append(cur); cur = w
        else: cur = s
    return lines + [cur]

def subtitle(d, c, cy=1705):
    lines = wrap(d, c['tx'], 54, 940)
    h = len(lines) * 100 + 40
    d.rounded_rectangle([40, cy - h / 2, 1040, cy + h / 2], 34, fill=(10, 12, 20, 218), outline=(255, 207, 58), width=3)
    quran = '﴿' in c['tx'] or '﴾' in c['tx'] or (c['bd'] == 'verse' and c['mode'] == 'board')
    for i, l in enumerate(lines):
        T(d, (540, cy - h / 2 + 70 + i * 100), l, 54, (150, 240, 180) if quran else 'white')

def progress(d, t):
    p = min(1, t / TOTAL)
    d.rounded_rectangle([50, 1866, 1030, 1880], 7, fill=(255, 255, 255, 70))
    x = 1030 - 980 * p
    d.rounded_rectangle([x, 1866, 1030, 1880], 7, fill=(255, 207, 58, 255))
    d.ellipse([x - 17, 1856, x + 17, 1890], fill=(255, 207, 58, 255), outline=(255, 255, 255, 255), width=4)

MOUTH = (2, 3, 2, 0, 3, 2, 0, 3, 3, 2, 0, 2)
def mouth_at(c, t):
    if not (c['a'] <= t < c['b'] - .12): return 0
    return MOUTH[int((t - c['a']) / 0.13) % len(MOUTH)]

def head_crop(name, t):
    im, _ = shot(name)
    hx, hy, hz, hr = meta[name]['head']
    x, y, k = project(name, (hx, hy, hz), (W, H)); r = hr * k
    box = (int(x - 1.35 * r), int(y - 1.2 * r), int(x + 1.35 * r), int(y + 1.5 * r))
    return im.crop(box).resize((270, 270), Image.LANCZOS)

CIRC = Image.new('L', (1080, 1080), 0); ImageDraw.Draw(CIRC).ellipse([0, 0, 1079, 1079], fill=255); CIRC = CIRC.resize((270, 270), Image.LANCZOS)

@functools.lru_cache(None)
def table_bg():
    im, _ = shot('top')
    return Image.blend(im.filter(ImageFilter.GaussianBlur(3)), Image.new('RGB', (W, H), (10, 8, 14)), .35)

@functools.lru_cache(None)
def wide_back():
    im = Image.open('ym/wide_empty.png').convert('RGB')
    bg = im.resize((2356, 1920)).crop((638, 0, 1718, 1920)).filter(ImageFilter.GaussianBlur(28))
    return Image.blend(bg, Image.new('RGB', (W, H), (8, 8, 14)), .55)

WY = 430
def wide_frame(t, bd, name, fall=None):
    fr = wide_back().copy()
    if fall is None:
        fr.paste(with_board(name, bd, t, (1080, 880)), (0, WY))
    else:
        base = shot('wide_empty', (1080, 880))[0].copy()
        canvas = fr.copy(); canvas.paste(base, (0, WY))
        p = min(1, fall / .62)
        target = [np.array(project('wide_parch', q, (1080, 880))[:2]) + (0, WY) for q in quad3d(0.0)]
        start = [np.array(v, float) for v in ((250, -760), (830, -760), (870, 40), (210, 40))]
        e = p * p
        sway = math.sin(fall * 9) * 60 * (1 - p)
        quad = [tuple(s + (g - s) * e + (sway, 0)) for s, g in zip(start, target)]
        paste_quad(canvas, board('blank', t), quad, shadow=int(170 * e))
        if p >= 1: canvas.paste(with_board('wide_parch', 'blank', t, (1080, 880)), (0, WY))
        fr = canvas
    d = ImageDraw.Draw(fr, 'RGBA')
    return fr

def frame_at(t):
    idx = 0
    for i, c in enumerate(chunks):
        if t >= c['a'] - .25: idx = i
    c = chunks[idx]
    sp, mode, bd = c['sp'], c['mode'], c['bd']
    landed = t >= DROP['a'] + .62
    if bd == 'blank' and mode != 'drop': bd = None
    if mode == 'drop':
        fr = wide_frame(t, 'blank', 'wide_parch', fall=max(0, t - DROP['a']))
        d = ImageDraw.Draw(fr, 'RGBA')
        av = head_crop('c0_%d' % mouth_at(c, t), t)
        fr.paste(av, (405, 90), CIRC); d.ellipse([405, 90, 675, 360], outline=(255, 207, 58), width=6)
    elif t < 1.0:
        fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')
        d = ImageDraw.Draw(fr, 'RGBA')
    elif mode == 'end':
        fr = wide_frame(t, bd, 'wide_end' if mouth_at(c, t) else 'wide_parch')
        d = ImageDraw.Draw(fr, 'RGBA')
    elif mode in ('spk', 'spkP'):
        m = mouth_at(c, t)
        tag = 'p' if mode == 'spkP' and sp in (0, 3) else ''
        name = 'c%d%s_%d' % (sp, tag, m)
        if not landed:
            im = shot(name)[0].copy()
            # table is still empty before the board arrives
            quad = [project(name, p, (W, H))[:2] for p in quad3d(meta[name]['yaw'])]
            mask = shot(name)[1]
            im.paste(Image.new('RGB', (W, H), (104, 66, 40)), (0, 0), mask)
        else:
            im = with_board(name, bd or 'blank', t)
        z = 1 + .035 * ease((t - c['a']) / 4)
        nw, nh = int(W * z), int(H * z)
        fr = im.resize((nw, nh), Image.BILINEAR).crop(((nw - W) // 2, (nh - H) // 5, (nw - W) // 2 + W, (nh - H) // 5 + H))
        d = ImageDraw.Draw(fr, 'RGBA')
        pill(d, 910, 110, NAMES[sp], 50)
    elif mode == 'gasp':
        fr = table_bg().copy()
        d = ImageDraw.Draw(fr, 'RGBA')
        sheet = board(bd, t)
        sh = 16*math.sin(t*60) if t - c['a'] < .6 else 0
        paste_quad(fr, sheet, [(96+sh, 420), (984+sh, 420), (1050+sh, 1560), (30+sh, 1560)], shadow=190)
        fr = gasp(fr, c, t)
        d = ImageDraw.Draw(fr, 'RGBA')
        pause_icon(d)
    else:
        fr = table_bg().copy()
        d = ImageDraw.Draw(fr, 'RGBA')
        a, b = spans[bd]
        rise = ease((t - a) / .45)
        sheet = board(bd, t)
        quad = [(96, 372), (984, 372), (1050, 1530), (30, 1530)]
        quad = [(x, y + (1 - rise) * 40) for x, y in quad]
        paste_quad(fr, sheet, quad, shadow=190)
        if mode != 'play': fr.paste(head_crop('c%d_%d' % (sp, mouth_at(c, t)), t), (405, 40), CIRC)
        d = ImageDraw.Draw(fr, 'RGBA')
        if mode != 'play':
            d.ellipse([405, 40, 675, 310], outline=(255, 207, 58), width=6)
            pill(d, 860, 175, NAMES[sp], 46)
        if mode == 'ask': pause_icon(d)
        if sp in (0, 3) and bd in PTR:
            u = (t - a) / (b - a); pts = PTR[bd]
            if u >= pts[0][0]:
                k = max(i for i, p in enumerate(pts) if u >= p[0])
                cur = np.array(pts[k][1:], float)
                prev = np.array(pts[k - 1][1:], float) if k else np.array((1100, 1400), float)
                q = ease((u - pts[k][0]) * (b - a) / .5)
                pos = prev + (cur - prev) * q
                # board -> screen
                cf = coeffs([(0, 0), (960, 0), (960, 1200), (0, 1200)], quad)
                den = cf[6] * pos[0] + cf[7] * pos[1] + 1
                sx = (cf[0] * pos[0] + cf[1] * pos[1] + cf[2]) / den; sy = (cf[3] * pos[0] + cf[4] * pos[1] + cf[5]) / den
                him, tip = hand('hq' if sp == 0 else 'hh')
                wob = 7 * math.sin(t * 6)
                fr.paste(him, (int(sx - tip[0] + 6 + wob), int(sy - tip[1] + 6 + wob)), him)
                d = ImageDraw.Draw(fr, 'RGBA')
    if mode == 'board': popout(fr, bd, t - spans[bd][0], t); d = ImageDraw.Draw(fr, 'RGBA')
    if c['tx'] and t < c['b'] + .35 and t >= c['a']:
        subtitle(d, c, 1710)
    progress(d, t)
    if t > TOTAL - .5:
        fr = Image.blend(fr, Image.new('RGB', (W, H), 'black'), (t - TOTAL + .5) / .5)
    return fr

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        picks = [0, 2, 5, 10, 13, 16, 20, 21, 25, 27, 30, 33]
        o = Image.new('RGB', (2160, 1920))
        for k, i in enumerate(picks):
            c = chunks[i]
            tt = c['a'] + (c['b'] - c['a']) * (.93 if i != 2 else .12)
            o.paste(frame_at(tt).resize((360, 640)), ((k % 6) * 360, (k // 6) * 640))
        o.crop((0, 0, 2160, 1280)).save('ep28/test.jpg')
        print(TOTAL, len(chunks))
    else:
        n = int(TOTAL * FPS); part, parts = int(sys.argv[1]), int(sys.argv[2])
        f0, f1 = n * part // parts, n * (part + 1) // parts
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-threads', '1',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-maxrate', '950k', '-bufsize', '1900k', '-pix_fmt', 'yuv420p', 'ep28/part%d.mp4' % part], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(frame_at(f / FPS).tobytes())
            if f % 300 == 0: print(f, f1, flush=True)
        p.stdin.close(); p.wait()
        print('DONE', TOTAL)
