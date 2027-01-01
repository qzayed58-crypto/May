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
    L = [('﴿إِنَّكَ لَا تَهْدِي مَنْ أَحْبَبْتَ', RED), ('وَلَٰكِنَّ اللَّهَ يَهْدِي مَن يَشَاءُ ۚ', INK), ('وَهُوَ أَعْلَمُ بِالْمُهْتَدِينَ﴾', INK)]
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
PTR = dict(bayan=[(.1, 800, 640), (.4, 540, 900), (.75, 300, 520)], tawfiq=[(.1, 800, 200), (.4, 580, 700), (.75, 800, 1050)],
           sabab=[(.1, 780, 450), (.45, 800, 700), (.75, 600, 1000)], ard=[(.1, 420, 920), (.4, 860, 800), (.7, 760, 1100)],
           you=[(.05, 850, 340), (.35, 800, 500), (.65, 750, 660)])
