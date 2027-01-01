def verse_big(d, u, D, L, top, step):
    vgrad(d, (12,14,30), (50,36,28)); stars(d, u, 12, 130)
    for i, (l, c) in enumerate(L):
        if u >= D*.6*i/len(L): T(d, (480, top + i*step), l, 74, c)

def card(d, y, t, col, x=480, size=52):
    d.rounded_rectangle([x-400,y-80,x+400,y+80], 30, fill=(20,30,60,235), outline=(255,207,58), width=6)
    T(d, (x,y), t, size, col)

CR=(235,225,200)
def stoop(d, x, y, u, col=(130,45,40)):
    ph=math.sin(u*5)*18
    for sd in (-1,1): d.line([(x-70,y-110),(x-70+sd*(22+ph*sd),y)], fill=col, width=30)
    d.line([(x-70,y-115),(x+50,y-85)], fill=col, width=70)
    d.line([(x+40,y-85),(x+75,y-5)], fill=col, width=20)
    d.ellipse([x+55,y-110,x+135,y-30], fill=col)

def roads(d, u):
    vgrad(d, (20,28,60), (70,60,80))
    d.rectangle([0,620,960,1200], fill=(55,45,40))
    d.polygon([(580,620),(700,620),(900,1200),(520,1200)], fill=(205,175,110))
    d.line([(160,620),(330,720),(90,860),(360,990),(170,1200)], fill=(120,90,70), width=110, joint='curve')
    glow(d, 640, 560, 160, (255,235,160), 24)
    for x,y in ((230,800),(150,1000),(330,1110)): d.ellipse([x-45,y-18,x+45,y+18], fill=(8,6,10))

def b_two30(d, u, D):
    roads(d, u)
    stoop(d, 200+30*math.sin(u), 930, u)
    man(d, 690, 1000-min(u,D)*22, 1.3, CR, walk=u*.5)
    lab(d, 480, 150, 'أَيُّهُمَا أَهْدَى؟', G_, 76)

def b_mukib(d, u, D):
    roads(d, u)
    stoop(d, 200+min(u*18,110), 940+min(u*8,50), u)
    lab(d, 480, 150, '﴿مُكِبًّا عَلَىٰ وَجْهِهِ﴾', R_, 66)
    if u > D*.4: lab(d, 480, 320, 'لَا يَرَى طَرِيقَهُ', W_, 56)

def b_sawi(d, u, D):
    roads(d, u)
    man(d, 690, 1080-340*ease(u/D), 1.5, CR, walk=u*.5)
    lab(d, 480, 150, '﴿سَوِيًّا﴾', (170,240,170), 84)
    if u > D*.4: lab(d, 480, 320, '﴿عَلَىٰ صِرَاطٍ مُّسْتَقِيمٍ﴾', G_, 56)

def b_v22(d, u, D):
    verse_big(d, u, D, [('﴿أَفَمَن يَمْشِي مُكِبًّا عَلَىٰ وَجْهِهِ', R_), ('أَهْدَىٰ أَمَّن يَمْشِي سَوِيًّا', (170,240,170)), ('عَلَىٰ صِرَاطٍ مُّسْتَقِيمٍ﴾', G_)], 320, 230)

def b_mathal(d, u, D):
    night(d, u)
    lab(d, 480, 150, 'مَثَلٌ لِفَرِيقَيْنِ', G_, 68)
    card(d, 450, 'الْمُكِبُّ: الْكَافِرُ التَّائِهُ', R_)
    if u > D*.4: card(d, 750, 'السَّوِيُّ: الْمُؤْمِنُ عَلَى بَصِيرَةٍ', (170,240,170))

def b_senses(d, u, D):
    night(d, u)
    lab(d, 480, 140, 'مَا الَّذِي يُقِيمُكَ؟', G_, 66)
    for i,n in enumerate(('السَّمْعَ','الْأَبْصَارَ','الْأَفْئِدَةَ')):
        p=ease((u-D*.22*i)*2)
        if p<=0: continue
        y=360+i*250
        d.rounded_rectangle([110,y-105,850,y+105], 40, fill=(20,30,60,235), outline=(255,207,58), width=6)
        T(d, (390,y), n, 70, W_)
        x=700
        if i==0:
            for r in (25,50,75): d.arc([x-r,y-r,x+r,y+r], -60, 60, fill=(170,215,255), width=12)
        elif i==1:
            d.ellipse([x-80,y-45,x+80,y+45], fill=(245,245,235)); d.ellipse([x-30,y-30,x+30,y+30], fill=(40,110,150))
        else: heart(d, x, y-5, 55+5*math.sin(u*4), (230,70,90))

def b_regret(d, u, D):
    vgrad(d, (30,5,5), (150,50,20)); flames(d, 480, 1120, 1.4, u)
    verse_ = [('﴿لَوْ كُنَّا نَسْمَعُ', W_), ('أَوْ نَعْقِلُ', G_), ('مَا كُنَّا فِي أَصْحَابِ السَّعِيرِ﴾', W_)]
    for i,(l,c) in enumerate(verse_):
        if u >= D*.18*i: lab(d, 480, 200+i*200, l, c, 58)

def b_hashr(d, u, D):
    night(d, u)
    lab(d, 480, 150, 'وَيَوْمَ الْقِيَامَةِ؟', G_, 68)
    for i,l in enumerate(('«أَلَيْسَ الَّذِي أَمْشَاهُ عَلَى الرِّجْلَيْنِ','فِي الدُّنْيَا قَادِرًا عَلَى أَنْ يُمْشِيَهُ','عَلَى وَجْهِهِ يَوْمَ الْقِيَامَةِ؟»')):
        if u >= D*.2*i: T(d, (480, 420+i*150), l, 54, W_)
    if u > D*.6: lab(d, 480, 1040, 'مُتَّفَقٌ عَلَيْهِ', B_, 48)

def b_sum(d, u, D):
    night(d, u)
    lab(d, 480, 140, 'كَيْفَ أَمْشِي سَوِيًّا؟', G_, 64)
    for i,(t,c) in enumerate((('أَسْمَعُ الْحَقَّ', W_), ('أَتَفَكَّرُ وَلَا أُقَلِّدُ فِي الْبَاطِلِ', B_), ('أَشْكُرُ اللَّهَ بِاسْتِعْمَالِ نِعَمِهِ', (170,240,170)), ('أَسْأَلُهُ الْهِدَايَةَ', G_))):
        p=ease((u-D*.16*i)*2)
        if p>0: card(d, 340+i*210, t, c, 480-(1-p)*900, 50)

SC = dict(blank=b_blank, two=b_two30, mukib=b_mukib, sawi=b_sawi, v22=b_v22, mathal=b_mathal, senses=b_senses, regret=b_regret, hashr=b_hashr, sum=b_sum)
PTR = {}
