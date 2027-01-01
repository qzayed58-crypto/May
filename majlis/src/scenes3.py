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
