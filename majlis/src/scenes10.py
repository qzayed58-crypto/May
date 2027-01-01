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
