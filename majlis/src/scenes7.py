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
           minfajr=[(.1, 800, 100), (.35, 680, 560), (.7, 640, 960)], fajr=[(.1, 520, 330), (.45, 760, 920), (.75, 600, 940)],
           adhan=[(.1, 520, 360), (.4, 330, 750), (.75, 820, 1080)], mouth=[(.1, 700, 300), (.45, 750, 430), (.7, 360, 950)],
           iftar=[(.1, 860, 280), (.45, 620, 660), (.75, 700, 1010)])
