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
        if u > .2 + i*D*.13: T(d, (480, 240 + i*165), l, 90 if c == RED else 66, c)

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
    title(d, '﴿فَتَبَيَّنُوا﴾', RED, size=88)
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
    title(d, '﴿نَادِمِينَ﴾', RED, size=84)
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
