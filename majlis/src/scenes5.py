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
        for i in range(7): d.line([(120+i*120, 990), (170+i*115, 1080), (150+i*125, 1140)], fill=INK, width=6)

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
