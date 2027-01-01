s = open('scenes18.py').read()
helpers = s.split('def b_blank')[0]
tail = s[s.index('def board(key, t):'):]
tail = tail.replace("if key in ('mir', 'gone', 'haba'):", "if key in ('garden', 'end'):").replace("if key == 'radd':", "if key == 'masha':")
open('scenes25.py', 'w').write(helpers + open('body25.py').read() + '\n' + tail)


S = [
 (1,'تَخَيَّلْ يَا مَازِنُ أَنَّ لَكَ بُسْتَانَيْنِ مِنَ الْعِنَبِ، يَجْرِي بَيْنَهُمَا نَهَرٌ!','spk','garden'),
 (5,'يَا لَيْتَ! لَنْ أَحْزَنَ أَبَدًا.','spk','garden'),
 (3,'انْتَظِرْ.. انْظُرْ مَاذَا حَدَثَ لِصَاحِبِهِمَا.','spk','garden'),
 (0,'','play','garden'),
 (3,'﴿وَاضْرِبْ لَهُم مَّثَلًا رَّجُلَيْنِ جَعَلْنَا لِأَحَدِهِمَا جَنَّتَيْنِ مِنْ أَعْنَابٍ﴾.','board','garden'),
 (0,'','play','boast'),
 (4,'يَا إِلَهِي! يَتَكَبَّرُ عَلَى صَاحِبِهِ!','gasp','boast'),
 (0,'','play','forever'),
 (6,'أَيَظُنُّ أَنَّ النِّعْمَةَ لَا تَزُولُ؟!','ask','forever'),
 (3,'نَعَمْ، اغْتَرَّ بِهَا، حَتَّى شَكَّ فِي السَّاعَةِ.','spkP','forever'),
 (2,'وَبِمَاذَا رَدَّ عَلَيْهِ صَاحِبُهُ الْمُؤْمِنُ؟','spk','forever'),
 (3,'ذَكَّرَهُ بِأَصْلِهِ: ﴿أَكَفَرْتَ بِالَّذِي خَلَقَكَ مِن تُرَابٍ﴾؟','board','advice'),
 (0,'وَنَصَحَهُ: ﴿وَلَوْلَا إِذْ دَخَلْتَ جَنَّتَكَ قُلْتَ مَا شَاءَ اللَّهُ لَا قُوَّةَ إِلَّا بِاللَّهِ﴾.','board','masha'),
 (0,'','play','storm'),
 (1,'سُبْحَانَ اللَّهِ! ذَهَبَ كُلُّ شَيْءٍ!','ask','storm'),
 (3,'﴿وَأُحِيطَ بِثَمَرِهِ فَأَصْبَحَ يُقَلِّبُ كَفَّيْهِ عَلَىٰ مَا أَنفَقَ فِيهَا﴾.','board','regret'),
 (5,'نَدِمَ! وَلَكِنْ بَعْدَ مَاذَا؟','spk','regret'),
 (3,'وَلِهَذَا لَا تَحْتَقِرْ فَقِيرًا، وَلَا تَغْتَرَّ بِمَالٍ.','spkP','regret'),
 (4,'وَمَاذَا أَقُولُ إِذَا أَعْجَبَنِي مَا عِنْدِي؟','spk','regret'),
 (3,'قُلْ: مَا شَاءَ اللَّهُ لَا قُوَّةَ إِلَّا بِاللَّهِ، وَاشْكُرْ مَنْ أَعْطَاكَ.','board','masha'),
 (0,'فَالْمَالُ قَدْ يَزُولُ، وَمَا عِنْدَ اللَّهِ خَيْرٌ وَأَبْقَى.','board','end'),
 (0,'ضَعْ إِعْجَابًا وَتَعْلِيقًا،','spk','end'),
 (0,'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.','end','end'),
 (0,'جَزَاكَ اللَّهُ خَيْرًا.','end','end'),
]
open('ep25.py','w').write('S = [\n' + ''.join(' %r,\n' % (x,) for x in S) + ']\n')
m = open('mk21.py').read().replace('scenes21','scenes25').replace('ep21','ep25').replace('compose21','compose25').replace('mux21','mux25').replace('٢١','٢٥')
open('mk25.py','w').write(m)
exec(m)
import re
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f,'w').write(s.replace(a, b))
sub('compose25.py', "'ep1/", "'ym/")
# the board is already on the table: the video opens with a question
sub('compose25.py', "DROP = next(c for c in chunks if c['mode'] == 'drop')", "DROP = dict(a=-10.0)")
sub('compose25.py', "fr = wide_frame(t, None, 'wide_empty')", "fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')")
s = open('mux25.py').read(); open('mux25.py','w').write(re.sub(r"a\[i:i\+n\]\+=x", "pass", s))
s = open('compose25.py').read(); open('compose25.py','w').write(re.sub(r'picks = \[[^\]]*\]', 'picks = [0, 3, 5, 6, 7, 9, 11, 12, 13, 15, 19, 20]', s))
