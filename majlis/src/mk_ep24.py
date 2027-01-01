s = open('scenes18.py').read()
helpers = s.split('def b_blank')[0]
tail = s[s.index('def board(key, t):'):]
tail = tail.replace("if key in ('mir', 'gone', 'haba'):", "if key in ('rich', 'shukr'):").replace("if key == 'radd':", "if key == 'how':")
open('scenes24.py', 'w').write(helpers + open('body24.py').read() + '\n' + tail)


S = [
 (2,'يَا شَيْخُ، هَلْ يَجُوعُ أَهْلُ قَرْيَةٍ يَأْتِيهَا الرِّزْقُ مِنْ كُلِّ مَكَانٍ؟!','spk','rich'),
 (3,'انْظُرْ إِلَى اللَّوْحِ يَا سَالِمُ.','spk','rich'),
 (0,'','play','rich'),
 (4,'مَا شَاءَ اللَّهُ! أَمْنٌ وَخَيْرٌ كَثِيرٌ!','ask','rich'),
 (0,'','play','kufr'),
 (1,'يَا إِلَهِي! يَرْمُونَ النِّعْمَةَ!','gasp','kufr'),
 (0,'','play','hunger'),
 (0,'','play','fear'),
 (6,'سُبْحَانَ اللَّهِ! تَغَيَّرَ كُلُّ شَيْءٍ!','ask','fear'),
 (3,'﴿وَضَرَبَ اللَّهُ مَثَلًا قَرْيَةً كَانَتْ آمِنَةً مُّطْمَئِنَّةً يَأْتِيهَا رِزْقُهَا رَغَدًا مِّن كُلِّ مَكَانٍ','board','v'),
 (3,'فَكَفَرَتْ بِأَنْعُمِ اللَّهِ فَأَذَاقَهَا اللَّهُ لِبَاسَ الْجُوعِ وَالْخَوْفِ بِمَا كَانُوا يَصْنَعُونَ﴾.','board','v'),
 (5,'وَلِمَاذَا قَالَ: لِبَاسَ؟','spk','v'),
 (3,'لِأَنَّ الْجُوعَ وَالْخَوْفَ أَحَاطَا بِهِمْ كَمَا يُحِيطُ الثَّوْبُ بِلَابِسِهِ.','board','cloak'),
 (4,'وَمَا هَذِهِ الْقَرْيَةُ؟','spk','cloak'),
 (3,'قَالَ كَثِيرٌ مِنَ الْمُفَسِّرِينَ: مَكَّةُ، وَالْعِبْرَةُ لِكُلِّ مَنْ كَفَرَ النِّعْمَةَ.','spkP','cloak'),
 (1,'فَكَيْفَ نَحْفَظُ النِّعْمَةَ؟','spk','cloak'),
 (0,'بِالشُّكْرِ، قَالَ رَبُّنَا: ﴿لَئِن شَكَرْتُمْ لَأَزِيدَنَّكُمْ﴾.','board','shukr'),
 (2,'أَقُولُ: الْحَمْدُ لِلَّهِ، وَيَكْفِي؟','spk','shukr'),
 (3,'اعْتَرِفْ بِهَا بِقَلْبِكَ، وَاحْمَدْ بِلِسَانِكَ، وَاسْتَعْمِلْهَا فِي طَاعَتِهِ.','board','how'),
 (0,'وَقُلْ: «اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ زَوَالِ نِعْمَتِكَ، وَتَحَوُّلِ عَافِيَتِكَ».','board','dua'),
 (0,'ضَعْ إِعْجَابًا وَتَعْلِيقًا،','spk','dua'),
 (0,'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.','end','dua'),
 (0,'جَزَاكَ اللَّهُ خَيْرًا.','end','dua'),
]
open('ep24.py','w').write('S = [\n' + ''.join(' %r,\n' % (x,) for x in S) + ']\n')
m = open('mk21.py').read().replace('scenes21','scenes24').replace('ep21','ep24').replace('compose21','compose24').replace('mux21','mux24').replace('٢١','٢٤')
open('mk24.py','w').write(m)
exec(m)
import re
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f,'w').write(s.replace(a, b))
sub('compose24.py', "'ep1/", "'ym/")
# the board is already on the table: the video opens with a question
sub('compose24.py', "DROP = next(c for c in chunks if c['mode'] == 'drop')", "DROP = dict(a=-10.0)")
sub('compose24.py', "fr = wide_frame(t, None, 'wide_empty')", "fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')")
s = open('mux24.py').read(); open('mux24.py','w').write(re.sub(r"a\[i:i\+n\]\+=x", "pass", s))
s = open('compose24.py').read(); open('compose24.py','w').write(re.sub(r'picks = \[[^\]]*\]', 'picks = [0, 2, 4, 5, 6, 7, 10, 12, 14, 16, 18, 19]', s))
