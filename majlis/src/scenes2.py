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
    L = [('﴿وَابْتَغِ فِيمَا آتَاكَ اللَّهُ', INK), ('الدَّارَ الْآخِرَةَ ۖ', INK), ('وَلَا تَنسَ نَصِيبَكَ مِنَ الدُّنْيَا ۖ', GREEN), ('وَأَحْسِن كَمَا أَحْسَنَ اللَّهُ إِلَيْكَ ۖ', INK), ('وَلَا تَبْغِ الْفَسَادَ فِي الْأَرْضِ﴾', INK)]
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
    d.rectangle([20, G0, 940, 1180], fill=(130, 90, 55))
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
    L = ['﴿تِلْكَ الدَّارُ الْآخِرَةُ', 'نَجْعَلُهَا لِلَّذِينَ', 'لَا يُرِيدُونَ عُلُوًّا فِي الْأَرْضِ', 'وَلَا فَسَادًا ۚ', 'وَالْعَاقِبَةُ لِلْمُتَّقِينَ﴾']
    for i, l in enumerate(L):
        if u > i * D / 6.5: T(d, (480, 130 + i * 135), l, 64, GREEN if i == 4 else INK)
    d.polygon([(330, 1150), (630, 1150), (520, 830), (440, 830)], fill=(235, 200, 110))
    d.pieslice([360, 740, 600, 920], 180, 360, fill=GOLD)
    for k in range(7):
        a = math.pi * (1 + (k + .5) / 7)
        d.line([(480 + 140 * math.cos(a), 830 + 110 * math.sin(a)), (480 + (180 + 15 * math.sin(u * 4 + k)) * math.cos(a), 830 + (145 + 15 * math.sin(u * 4 + k)) * math.sin(a))], fill=GOLD, width=8)
    p = ease(u / D)
    fig(d, 420 + 40 * p, 1150 - 200 * p, 1.0 - .4 * p, walk=u)

SC = dict(blank=b_blank, verse=b_verse, keys=b_keys, naseha=b_naseha, kibr=b_kibr, zeena=b_zeena, khasf=b_khasf, two=b_two, mizan=b_mizan, final=b_final)
PTR = dict(keys=[(.05, 760, 420), (.25, 340, 500), (.65, 600, 870)], naseha=[(.08, 800, 260), (.45, 780, 395), (.8, 600, 700)],
           kibr=[(.1, 780, 210), (.6, 620, 800)], zeena=[(.1, 560, 420), (.45, 800, 900), (.75, 330, 900)], khasf=[(.15, 520, 600), (.65, 700, 1010)],
           two=[(.1, 800, 330), (.3, 800, 950), (.5, 330, 340), (.65, 190, 600), (.85, 330, 960)], mizan=[(.1, 260, 950), (.45, 800, 700), (.75, 620, 1090)])
