s = open('scenes18.py').read()
helpers = s.split('def b_blank')[0]
tail = s[s.index('def board(key, t):'):]
tail = tail.replace("if key in ('mir', 'gone', 'haba'):", "if key in ('whisper', 'shield'):").replace("if key == 'radd':", "if key == 'repent':")
open('scenes23.py', 'w').write(helpers + open('body23.py').read() + '\n' + tail)


S = [
 (5,'انْظُرْ يَا قُصَيُّ! مَا هَذَا الَّذِي يَنْزِلُ؟!','drop','blank'),
 (0,'','play','whisper'),
 (6,'عَجِيبٌ! كُلَّمَا تَكَلَّمَا عَنْهُ تَسَاقَطَ مِنْهُ شَيْءٌ!','ask','whisper'),
 (0,'هَذِهِ الْغِيبَةُ يَا نَايِفُ، وَقَدْ نَهَانَا اللَّهُ عَنْهَا.','ask','whisper'),
 (0,'﴿يَا أَيُّهَا الَّذِينَ آمَنُوا اجْتَنِبُوا كَثِيرًا مِّنَ الظَّنِّ إِنَّ بَعْضَ الظَّنِّ إِثْمٌ','board','v1'),
 (0,'وَلَا تَجَسَّسُوا وَلَا يَغْتَب بَّعْضُكُم بَعْضًا','board','v1'),
 (0,'أَيُحِبُّ أَحَدُكُمْ أَن يَأْكُلَ لَحْمَ أَخِيهِ مَيْتًا فَكَرِهْتُمُوهُ وَاتَّقُوا اللَّهَ إِنَّ اللَّهَ تَوَّابٌ رَّحِيمٌ﴾.','board','v2'),
 (1,'لِمَاذَا بَدَأَ بِالظَّنِّ يَا شَيْخُ؟','spk','v2'),
 (3,'لِأَنَّهُ الْبِدَايَةُ، تَظُنُّ السُّوءَ بِلَا دَلِيلٍ.','board','zann'),
 (3,'ثُمَّ تَتَجَسَّسُ لِتُثْبِتَ ظَنَّكَ.','board','spy'),
 (3,'ثُمَّ تَتَكَلَّمُ بِمَا وَجَدْتَ، وَهَذِهِ الْغِيبَةُ.','spkP','spy'),
 (4,'وَلَوْ كَانَ الْكَلَامُ صَحِيحًا؟','spk','spy'),
 (3,'قَالَ النَّبِيُّ ﷺ: «ذِكْرُكَ أَخَاكَ بِمَا يَكْرَهُ»، وَإِنْ لَمْ يَكُنْ فِيهِ فَهُوَ بُهْتَانٌ.','board','define'),
 (2,'وَلِمَاذَا شُبِّهَتْ بِأَكْلِ لَحْمِ الْأَخِ الْمَيِّتِ؟','spk','define'),
 (3,'لِأَنَّ الْغَائِبَ كَالْمَيِّتِ، لَا يَسْتَطِيعُ أَنْ يَدْفَعَ عَنْ نَفْسِهِ، وَعِرْضُهُ كَلَحْمِهِ.','board','absent'),
 (5,'وَإِذَا سَمِعْتُ مَنْ يَغْتَابُ؟','spk','absent'),
 (0,'لَا تُشَارِكْهُ، وَرُدَّ عَنْ أَخِيكَ، أَوْ غَيِّرِ الْحَدِيثَ.','board','shield'),
 (1,'وَمَنْ وَقَعَ فِيهَا؟','spk','shield'),
 (3,'يَتُوبُ إِلَى اللَّهِ، وَيَدْعُو لِمَنِ اغْتَابَهُ، وَيَذْكُرُهُ بِخَيْرٍ.','board','repent'),
 (0,'ضَعْ إِعْجَابًا وَتَعْلِيقًا،','spk','repent'),
 (0,'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.','end','repent'),
 (0,'جَزَاكَ اللَّهُ خَيْرًا.','end','repent'),
]
open('ep23.py','w').write('S = [\n' + ''.join(' %r,\n' % (x,) for x in S) + ']\n')
m = open('mk22.py').read() if False else open('mk21.py').read().replace('scenes21','scenes23').replace('ep21','ep23').replace('compose21','compose23').replace('mux21','mux23').replace('٢١','٢٣')
open('mk23.py','w').write(m)
exec(m)
import re
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f,'w').write(s.replace(a, b))
sub('compose23.py', "'ep1/", "'ym/")
# whoever speaks while the sheet falls
sub('compose23.py', "av = head_crop('c0_%d' % mouth_at(c, t), t)\n        fr.paste(av, (405, 90), CIRC)", "av = head_crop('c%d_%d' % (sp, mouth_at(c, t)), t)\n        fr.paste(av, (405, 90), CIRC); d = ImageDraw.Draw(fr, 'RGBA'); pill(d, 860, 225, NAMES[sp], 46)")
s = open('compose23.py').read(); open('compose23.py','w').write(re.sub(r'picks = \[[^\]]*\]', 'picks = [0, 1, 2, 4, 6, 8, 9, 12, 14, 16, 18, 19]', s))
