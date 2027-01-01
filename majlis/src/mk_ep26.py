s = open('scenes18.py').read()
helpers = s.split('def b_blank')[0]
tail = s[s.index('def board(key, t):'):]
tail = tail.replace("if key in ('mir', 'gone', 'haba'):", "if key in ('love', 'bakh'):").replace("if key == 'radd':", "if key == 'alim':")
open('scenes26.py', 'w').write(helpers + open('body26.py').read() + '\n' + tail)


S = [
 (1,'يَا شَيْخُ، عِنْدِي ثَوْبٌ قَدِيمٌ مُمَزَّقٌ، إِذَا تَصَدَّقْتُ بِهِ نِلْتُ الْبِرَّ؟','spk','old'),
 (3,'لَكَ أَجْرٌ عَلَى نِيَّتِكَ، وَلَكِنِ انْظُرْ إِلَى اللَّوْحِ.','spk','old'),
 (0,'','play','old'),
 (0,'','play','love'),
 (5,'يَا إِلَهِي! أَعْطِي مَا أُحِبُّ؟!','gasp','love'),
 (3,'﴿لَن تَنَالُوا الْبِرَّ حَتَّىٰ تُنفِقُوا مِمَّا تُحِبُّونَ','board','v'),
 (3,'وَمَا تُنفِقُوا مِن شَيْءٍ فَإِنَّ اللَّهَ بِهِ عَلِيمٌ﴾.','board','v'),
 (2,'وَمَاذَا فَعَلَ الصَّحَابَةُ حِينَ سَمِعُوهَا؟','spk','v'),
 (3,'كَانَ لِأَبِي طَلْحَةَ بُسْتَانٌ اسْمُهُ بَيْرَحَاءُ، وَهُوَ أَحَبُّ مَالِهِ إِلَيْهِ.','board','bayr'),
 (6,'وَمَاذَا صَنَعَ بِهِ؟','ask','bayr'),
 (3,'جَعَلَهُ صَدَقَةً لِلَّهِ، فَقَالَ لَهُ النَّبِيُّ ﷺ: «بَخٍ، ذَلِكَ مَالٌ رَابِحٌ».','board','bakh'),
 (3,'وَأَشَارَ عَلَيْهِ أَنْ يَجْعَلَهُ فِي الْأَقْرَبِينَ، فَقَسَمَهُ بَيْنَهُمْ.','board','share'),
 (4,'وَأَنَا لَيْسَ عِنْدِي بُسْتَانٌ!','spk','share'),
 (0,'أَنْفِقْ مِمَّا تُحِبُّ وَلَوْ كَانَ قَلِيلًا: مِنْ مَالِكَ وَطَعَامِكَ وَوَقْتِكَ.','board','any'),
 (1,'إِذَنْ سَأَتَصَدَّقُ بِثَوْبِي الْجَدِيدِ!','spk','any'),
 (3,'أَحْسَنْتَ، وَلَا تَمُنَّ وَلَا تُرَاءِ، فَاللَّهُ يَعْلَمُ.','board','alim'),
 (0,'ضَعْ إِعْجَابًا وَتَعْلِيقًا،','spk','alim'),
 (0,'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.','end','alim'),
 (0,'جَزَاكَ اللَّهُ خَيْرًا.','end','alim'),
]
open('ep26.py','w').write('S = [\n' + ''.join(' %r,\n' % (x,) for x in S) + ']\n')
m = open('mk21.py').read().replace('scenes21','scenes26').replace('ep21','ep26').replace('compose21','compose26').replace('mux21','mux26').replace('٢١','٢٦')
open('mk26.py','w').write(m)
exec(m)
import re
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f,'w').write(s.replace(a, b))
sub('compose26.py', "'ep1/", "'ym/")
# the board is already on the table: the video opens with a question
sub('compose26.py', "DROP = next(c for c in chunks if c['mode'] == 'drop')", "DROP = dict(a=-10.0)")
sub('compose26.py', "fr = wide_frame(t, None, 'wide_empty')", "fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')")
s = open('mux26.py').read(); open('mux26.py','w').write(re.sub(r"a\[i:i\+n\]\+=x", "pass", s))
s = open('compose26.py').read(); open('compose26.py','w').write(re.sub(r'picks = \[[^\]]*\]', 'picks = [0, 2, 3, 4, 5, 8, 10, 11, 13, 14, 15, 16]', s))
