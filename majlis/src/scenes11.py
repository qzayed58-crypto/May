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
        x = 700 - (i % 2)*440; y = 620 + (i//2)*500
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
    L = [('قَالَ الْإِمَامُ الشَّافِعِيُّ:', (110,90,70), 52), ('«لَوْ تَدَبَّرَ النَّاسُ', INK, 72), ('هَذِهِ السُّورَةَ', INK, 72), ('لَوَسِعَتْهُمْ»', GREEN, 80)]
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
           khusr=[(.1, 800, 270), (.4, 720, 650), (.75, 720, 1130)], doors=[(.1, 760, 420), (.35, 320, 420), (.6, 760, 920), (.8, 320, 920)],
           iman=[(.1, 800, 560), (.45, 820, 820), (.75, 640, 1020)], haqq=[(.1, 800, 300), (.4, 620, 700), (.75, 760, 1090)],
           sabr=[(.1, 830, 300), (.4, 830, 460), (.65, 830, 610)], shafi=[(.1, 820, 330), (.45, 780, 600), (.75, 720, 1000)])
