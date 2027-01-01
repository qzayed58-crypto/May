s = open('scenes18.py').read()
helpers = s.split('def b_blank')[0]
tail = s[s.index('def board(key, t):'):]
tail = tail.replace("if key in ('mir', 'gone', 'haba'):", "if key in ('palace', 'forgive'):").replace("if key == 'radd':", "if key == 'two':")
open('scenes27.py', 'w').write(helpers + open('body27.py').read() + '\n' + tail)


S = [
 (4,'مِنْ ظُلْمَةِ الْبِئْرِ إِلَى خَزَائِنِ مِصْرَ؟! كَيْفَ يَا شَيْخُ؟','spk','well'),
 (3,'تَابِعِ اللَّوْحَ يَا بَدْرُ، وَعُدَّ مَعِي.','spk','well'),
 (0,'','play','well'),
 (0,'','play','sold'),
 (5,'يَا إِلَهِي! بَاعُوهُ بِدَرَاهِمَ!','gasp','sold'),
 (0,'','play','door'),
 (0,'','play','jail'),
 (1,'بِئْرٌ، ثُمَّ بَيْعٌ، ثُمَّ سِجْنٌ! أَيْنَ الْفَرَجُ؟','ask','jail'),
 (0,'','play','palace'),
 (6,'سُبْحَانَ اللَّهِ! صَارَ عَزِيزَ مِصْرَ!','gasp','palace'),
 (3,'وَلَمَّا عَرَفَهُ إِخْوَتُهُ، ذَكَرَ لَهُمُ السِّرَّ:','spkP','palace'),
 (3,'﴿قَالَ أَنَا يُوسُفُ وَهَٰذَا أَخِي قَدْ مَنَّ اللَّهُ عَلَيْنَا','board','v'),
 (3,'إِنَّهُ مَن يَتَّقِ وَيَصْبِرْ فَإِنَّ اللَّهَ لَا يُضِيعُ أَجْرَ الْمُحْسِنِينَ﴾.','board','v'),
 (2,'وَمَا الْفَرْقُ بَيْنَ التَّقْوَى وَالصَّبْرِ؟','spk','v'),
 (3,'التَّقْوَى أَنْ تَتْرُكَ الْحَرَامَ، وَالصَّبْرُ أَنْ تَثْبُتَ عِنْدَ الْبَلَاءِ.','board','two'),
 (4,'وَمَاذَا فَعَلَ بِإِخْوَتِهِ حِينَ قَدَرَ عَلَيْهِمْ؟','spk','two'),
 (0,'عَفَا عَنْهُمْ وَقَالَ: ﴿لَا تَثْرِيبَ عَلَيْكُمُ الْيَوْمَ﴾.','board','forgive'),
 (1,'أَنَا لَا أَصْبِرُ حَتَّى عَلَى تَأَخُّرِ الْغَدَاءِ!','spk','forgive'),
 (3,'ابْدَأْ بِالْقَلِيلِ، فَإِنَّ مَنْ يَتَصَبَّرْ يُصَبِّرْهُ اللَّهُ.','spkP','forgive'),
 (0,'ضَعْ إِعْجَابًا وَتَعْلِيقًا،','spk','forgive'),
 (0,'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.','end','forgive'),
 (0,'جَزَاكَ اللَّهُ خَيْرًا.','end','forgive'),
]
open('ep27.py','w').write('S = [\n' + ''.join(' %r,\n' % (x,) for x in S) + ']\n')
m = open('mk21.py').read().replace('scenes21','scenes27').replace('ep21','ep27').replace('compose21','compose27').replace('mux21','mux27').replace('٢١','٢٧')
open('mk27.py','w').write(m)
exec(m)
import re
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f,'w').write(s.replace(a, b))
sub('compose27.py', "'ep1/", "'ym/")
# the board is already on the table: the video opens with a question
sub('compose27.py', "DROP = next(c for c in chunks if c['mode'] == 'drop')", "DROP = dict(a=-10.0)")
sub('compose27.py', "fr = wide_frame(t, None, 'wide_empty')", "fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')")
s = open('mux27.py').read(); open('mux27.py','w').write(re.sub(r"a\[i:i\+n\]\+=x", "pass", s))
s = open('compose27.py').read(); open('compose27.py','w').write(re.sub(r'picks = \[[^\]]*\]', 'picks = [2, 3, 5, 6, 8, 9, 11, 12, 14, 16, 18, 19]', s))
