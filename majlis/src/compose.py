import sys, math, json, subprocess, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
meta = json.load(open('ep1/meta.json'))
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
    lines = ['﴿يَا أَيُّهَا الَّذِينَ آمَنُوا', 'عَلَيْكُمْ أَنفُسَكُمْ ۖ', 'لَا يَضُرُّكُم مَّن ضَلَّ', 'إِذَا اهْتَدَيْتُمْ ۚ', 'إِلَى اللَّهِ مَرْجِعُكُمْ جَمِيعًا', 'فَيُنَبِّئُكُم بِمَا كُنتُمْ تَعْمَلُونَ﴾']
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

SC = dict(blank=b_blank, verse=b_verse, self=b_self, hadith=b_hadith, key=b_key, names=b_names, advice=b_advice,
          thalaba=b_thalaba, steps=b_steps, sum=b_sum, friend=b_friend)
# pointing targets per board scene: (fraction of scene, x, y) in board coordinates
PTR = dict(self=[(.1, 760, 800), (.5, 330, 720), (.85, 560, 1130)], key=[(.05, 620, 170), (.3, 780, 1000), (.55, 310, 1000), (.8, 600, 1150)],
           advice=[(.1, 560, 400), (.65, 520, 990)], steps=[(.05, 790, 600), (.3, 510, 840), (.55, 230, 1010)],
           hadith=[(.25, 650, 260), (.55, 800, 1140), (.8, 500, 700)], thalaba=[(.12, 760, 430), (.3, 330, 440), (.45, 760, 790), (.6, 330, 790), (.78, 560, 990)],
           names=[(.05, 690, 420), (.35, 690, 710), (.6, 690, 1000)])

# ---------------------------------------------------------------- script: (speaker, text, mode, board)
S = [
 (5, 'يَا قُصَيُّ، نَصَحْتُ صَاحِبِي،', 'spk', None),
 (5, 'فَقَالَ لِي رَجُلٌ: دَعْهُ، عَلَيْكَ بِنَفْسِكَ،', 'spk', None),
 (5, 'أَلَمْ تَقْرَأِ الْآيَةَ؟ فَهَلْ أَسْكُتُ؟', 'spk', None),
 (0, 'أَهْلًا بِكَ يَا مَازِنُ.', 'spk', None),
 (0, 'لِنَقْرَأِ الْآيَةَ كَامِلَةً أَوَّلًا.', 'drop', 'blank'),
 (0, 'قَالَ اللَّهُ تَعَالَى:', 'spkP', 'verse'),
 (0, '﴿يَا أَيُّهَا الَّذِينَ آمَنُوا عَلَيْكُمْ أَنفُسَكُمْ ۖ', 'board', 'verse'),
 (0, 'لَا يَضُرُّكُم مَّن ضَلَّ إِذَا اهْتَدَيْتُمْ ۚ', 'board', 'verse'),
 (0, 'إِلَى اللَّهِ مَرْجِعُكُمْ جَمِيعًا', 'board', 'verse'),
 (0, 'فَيُنَبِّئُكُم بِمَا كُنتُمْ تَعْمَلُونَ﴾', 'board', 'verse'),
 (4, 'وَمَا مَعْنَى ﴿عَلَيْكُمْ أَنفُسَكُمْ﴾؟', 'spk', 'verse'),
 (0, 'أَيِ الْزَمُوا أَنْفُسَكُمْ وَأَصْلِحُوهَا.', 'board', 'self'),
 (0, 'وَ﴿لَا يَضُرُّكُم مَّن ضَلَّ﴾ أَيْ:', 'board', 'self'),
 (0, 'لَا تُؤَاخَذُونَ بِضَلَالِ غَيْرِكُمْ،', 'board', 'self'),
 (0, 'إِذَا قُمْتُمْ بِمَا عَلَيْكُمْ.', 'board', 'self'),
 (2, 'إِذَنْ كَلَامُ الرَّجُلِ صَحِيحٌ!', 'spk', 'self'),
 (2, 'مَا دُمْتُ صَالِحًا فَلَا شَأْنَ لِي بِأَحَدٍ.', 'spk', 'self'),
 (3, 'مَهْلًا يَا سَالِمُ.', 'spk', 'self'),
 (3, 'هَذَا الْفَهْمُ نَبَّهَ عَلَيْهِ أَبُو بَكْرٍ الصِّدِّيقُ رَضِيَ اللَّهُ عَنْهُ.', 'spkP', 'hadith'),
 (3, 'ذَكَرَ أَنَّكُمْ تَقْرَؤُونَ هَذِهِ الْآيَةَ،', 'board', 'hadith'),
 (3, 'وَأَنَّهُ سَمِعَ رَسُولَ اللَّهِ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ يَقُولُ:', 'board', 'hadith'),
 (3, '«إِنَّ النَّاسَ إِذَا رَأَوُا الْمُنْكَرَ وَلَا يُغَيِّرُونَهُ،', 'board', 'hadith'),
 (3, 'أَوْشَكَ اللَّهُ عَزَّ وَجَلَّ أَنْ يَعُمَّهُمْ بِعِقَابِهِ».', 'board', 'hadith'),
 (1, 'فَكَيْفَ نَجْمَعُ بَيْنَ الْآيَةِ وَالْحَدِيثِ يَا قُصَيُّ؟', 'spk', 'hadith'),
 (0, 'الْمِفْتَاحُ فِي قَوْلِهِ تَعَالَى: ﴿إِذَا اهْتَدَيْتُمْ﴾.', 'board', 'key'),
 (0, 'فَمِنْ تَمَامِ الْهِدَايَةِ أَنْ تَأْمُرَ بِالْمَعْرُوفِ،', 'board', 'key'),
 (0, 'وَتَنْهَى عَنِ الْمُنْكَرِ، بِحَسَبِ اسْتِطَاعَتِكَ.', 'board', 'key'),
 (3, 'وَبِهَذَا فَسَّرَهَا حُذَيْفَةُ وَسَعِيدُ بْنُ الْمُسَيِّبِ،', 'board', 'names'),
 (3, 'وَهُوَ مَا رَجَّحَهُ الْإِمَامُ الطَّبَرِيُّ.', 'board', 'names'),
 (5, 'وَإِنْ نَصَحْتُهُ فَلَمْ يَقْبَلْ مِنِّي؟', 'spk', 'names'),
 (0, 'فَقَدْ أَدَّيْتَ مَا عَلَيْكَ، وَلَا يَضُرُّكَ ضَلَالُهُ.', 'board', 'advice'),
 (0, 'وَهَذَا هُوَ مَوْضِعُ الطُّمَأْنِينَةِ فِي الْآيَةِ.', 'board', 'advice'),
 (6, 'وَهَلْ هُنَاكَ وَقْتٌ يَقْتَصِرُ فِيهِ الْمَرْءُ عَلَى نَفْسِهِ؟', 'spk', 'advice'),
 (3, 'جَاءَ فِي حَدِيثِ أَبِي ثَعْلَبَةَ الْخُشَنِيِّ، وَقَدْ سُئِلَ عَنْ هَذِهِ الْآيَةِ،', 'spkP', 'thalaba'),
 (3, 'أَنَّ النَّبِيَّ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ قَالَ:', 'board', 'thalaba'),
 (3, '«بَلِ ائْتَمِرُوا بِالْمَعْرُوفِ، وَتَنَاهَوْا عَنِ الْمُنْكَرِ،', 'board', 'thalaba'),
 (3, 'حَتَّى إِذَا رَأَيْتَ شُحًّا مُطَاعًا، وَهَوًى مُتَّبَعًا،', 'board', 'thalaba'),
 (3, 'وَدُنْيَا مُؤْثَرَةً، وَإِعْجَابَ كُلِّ ذِي رَأْيٍ بِرَأْيِهِ،', 'board', 'thalaba'),
 (3, 'فَعَلَيْكَ بِخَاصَّةِ نَفْسِكَ».', 'board', 'thalaba'),
 (3, 'رَوَاهُ أَبُو دَاوُدَ، وَالتِّرْمِذِيُّ وَحَسَّنَهُ،', 'board', 'thalaba'),
 (3, 'وَفِي إِسْنَادِهِ كَلَامٌ عِنْدَ بَعْضِ أَهْلِ الْعِلْمِ.', 'board', 'thalaba'),
 (4, 'وَكَيْفَ نُنْكِرُ الْمُنْكَرَ؟', 'spk', 'thalaba'),
 (0, 'قَالَ رَسُولُ اللَّهِ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ:', 'spkP', 'steps'),
 (0, '«مَنْ رَأَى مِنْكُمْ مُنْكَرًا فَلْيُغَيِّرْهُ بِيَدِهِ،', 'board', 'steps'),
 (0, 'فَإِنْ لَمْ يَسْتَطِعْ فَبِلِسَانِهِ، فَإِنْ لَمْ يَسْتَطِعْ فَبِقَلْبِهِ،', 'board', 'steps'),
 (0, 'وَذَلِكَ أَضْعَفُ الْإِيمَانِ». رَوَاهُ مُسْلِمٌ.', 'board', 'steps'),
 (0, 'وَالتَّغْيِيرُ بِالْيَدِ لِمَنْ لَهُ سُلْطَةٌ،', 'board', 'steps'),
 (0, 'وَيَكُونُ ذَلِكَ كُلُّهُ بِعِلْمٍ وَرِفْقٍ.', 'board', 'steps'),
 (2, 'الْآنَ فَهِمْتُ.', 'spk', 'steps'),
 (2, 'الْآيَةُ لَا تَعْذِرُ السَّاكِتَ الْقَادِرَ عَلَى النُّصْحِ.', 'board', 'sum'),
 (5, 'وَتُطَمْئِنُ النَّاصِحَ الَّذِي لَمْ يُسْتَجَبْ لَهُ.', 'board', 'sum'),
 (5, 'سَأَعُودُ إِلَى صَاحِبِي وَأَنْصَحُهُ بِرِفْقٍ.', 'board', 'friend'),
 (0, 'أَحْسَنْتَ يَا مَازِنُ.', 'spk', 'friend'),
 (0, 'ضَعْ إِعْجَابًا وَتَعْلِيقًا،', 'spk', 'friend'),
 (0, 'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.', 'end', 'friend'),
 (0, 'جَزَاكَ اللَّهُ خَيْرًا.', 'end', 'friend'),
]
# timing (provisional, no voice)
chunks, t = [], 0.6
for i, (sp, tx, mode, bd) in enumerate(S):
    n = len([w for w in tx.split() if len(w) > 1])
    dur = max(1.8, n * (0.72 if '﴿' in tx[:1] or (bd == 'verse' and mode == 'board') else 0.56) + 0.3)
    if mode == 'drop': dur = 3.2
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
    own = [c for c in chunks if c['bd'] == k and c['mode'] in ('board', 'spkP', 'end')]
    if own: spans[k] = (own[0]['a'], own[-1]['b'])
DROP = next(c for c in chunks if c['mode'] == 'drop')

# ---------------------------------------------------------------- board rendering
def board(key, t):
    im = Image.new('RGB', (960, 1200), (250, 249, 245))
    d = ImageDraw.Draw(im)
    d.rectangle([14, 14, 945, 1185], outline=(214, 205, 186), width=4)
    a, b = spans.get(key, (0, 1))
    SC[key](d, max(0, t - a), b - a)
    return im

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
    im = Image.open('ep1/%s.png' % name).convert('RGB').resize(size, Image.LANCZOS)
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
    im = Image.open('ep1/%s.png' % kind).convert('RGB')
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
    im = Image.open('ep1/wide_empty.png').convert('RGB')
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
    if fall is None or fall > .7:
      pill(d, 540, 190, 'مَجْلِسُ قُصَيٍّ', 70, col=(255, 214, 90))
      T(d, (540, 325), 'تَفْسِيرُ قَوْلِهِ تَعَالَى: ﴿عَلَيْكُمْ أَنفُسَكُمْ﴾', 46, 'white')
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
        fr.paste(av, (405, 1330), CIRC); d.ellipse([405, 1330, 675, 1600], outline=(255, 207, 58), width=6)
    elif t < 0.6 + 0.0:
        fr = wide_frame(t, None, 'wide_empty')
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
    else:
        fr = table_bg().copy()
        d = ImageDraw.Draw(fr, 'RGBA')
        a, b = spans[bd]
        rise = ease((t - a) / .45)
        sheet = board(bd, t)
        quad = [(96, 372), (984, 372), (1050, 1530), (30, 1530)]
        quad = [(x, y + (1 - rise) * 40) for x, y in quad]
        paste_quad(fr, sheet, quad, shadow=190)
        av = head_crop('c%d_%d' % (sp, mouth_at(c, t)), t)
        fr.paste(av, (405, 40), CIRC)
        d = ImageDraw.Draw(fr, 'RGBA')
        d.ellipse([405, 40, 675, 310], outline=(255, 207, 58), width=6)
        pill(d, 860, 175, NAMES[sp], 46)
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
    if t < c['b'] + .35 and t >= c['a'] - .1:
        subtitle(d, c, 1710)
    progress(d, t)
    if t > TOTAL - .5:
        fr = Image.blend(fr, Image.new('RGB', (W, H), 'black'), (t - TOTAL + .5) / .5)
    return fr

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        picks = [1, 4, 6, 12, 16, 22, 25, 28, 31, 37, 44, 52]
        o = Image.new('RGB', (2160, 1920))
        for k, i in enumerate(picks):
            c = chunks[i]
            tt = c['a'] + (c['b'] - c['a']) * (.95 if i != 4 else .12)
            o.paste(frame_at(tt).resize((360, 640)), ((k % 6) * 360, (k // 6) * 640))
        o.crop((0, 0, 2160, 1280)).save('ep1/test.jpg')
        print(TOTAL, len(chunks))
    else:
        n = int(TOTAL * FPS); part, parts = int(sys.argv[1]), int(sys.argv[2])
        f0, f1 = n * part // parts, n * (part + 1) // parts
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-', '-threads', '1',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-maxrate', '950k', '-bufsize', '1900k', '-pix_fmt', 'yuv420p', 'ep1/part%d.mp4' % part], stdin=subprocess.PIPE)
        for f in range(f0, f1):
            p.stdin.write(frame_at(f / FPS).tobytes())
            if f % 300 == 0: print(f, f1, flush=True)
        p.stdin.close(); p.wait()
        print('DONE', TOTAL)
