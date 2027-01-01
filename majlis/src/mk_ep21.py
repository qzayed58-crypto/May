s = open('scenes18.py').read()
helpers = s.split('def b_blank')[0]
tail = s[s.index('def board(key, t):'):]
tail = tail.replace("if key in ('mir', 'gone', 'haba'):", "if key in ('books', 'steps'):").replace("if key == 'radd':", "if key == 'warn':")
open('scenes21.py', 'w').write(helpers + open('body21.py').read() + '\n' + tail)


S = [
 (5,'انْظُرْ يَا أَبَا ثَابِتٍ! مَا هَذَا الَّذِي عَلَى اللَّوْحِ؟','spk','donkey'),
 (1,'حِمَارٌ! وَعَلَى ظَهْرِهِ شَيْءٌ كَثِيرٌ!','spk','donkey'),
 (0,'','play','donkey'),
 (0,'','play','books'),
 (2,'كُتُبٌ! وَهَلْ يَفْهَمُ مِنْهَا شَيْئًا؟','ask','books'),
 (0,'لَا يَا سَالِمُ، لَيْسَ لَهُ مِنْهَا إِلَّا التَّعَبُ.','ask','books'),
 (0,'﴿مَثَلُ الَّذِينَ حُمِّلُوا التَّوْرَاةَ ثُمَّ لَمْ يَحْمِلُوهَا كَمَثَلِ الْحِمَارِ يَحْمِلُ أَسْفَارًا','board','verse'),
 (0,'بِئْسَ مَثَلُ الْقَوْمِ الَّذِينَ كَذَّبُوا بِآيَاتِ اللَّهِ وَاللَّهُ لَا يَهْدِي الْقَوْمَ الظَّالِمِينَ﴾.','board','verse'),
 (6,'وَمَا الْأَسْفَارُ؟','spk','verse'),
 (3,'الْكُتُبُ الْكِبَارُ، وَاحِدُهَا سِفْرٌ.','board','sifr'),
 (4,'وَمَا مَعْنَى: حُمِّلُوا ثُمَّ لَمْ يَحْمِلُوهَا؟','spk','sifr'),
 (3,'كُلِّفُوا أَنْ يَعْمَلُوا بِالتَّوْرَاةِ، فَلَمْ يَعْمَلُوا بِمَا فِيهَا، فَالْحِفْظُ وَحْدَهُ لَا يَكْفِي.','board','scale'),
 (1,'وَهَلْ هَذَا الْمَثَلُ يُخِيفُنَا نَحْنُ أَيْضًا؟','spk','scale'),
 (3,'نَعَمْ، فَمَنْ حَمَلَ الْقُرْآنَ وَلَمْ يَعْمَلْ بِهِ فَلْيَحْذَرْ، قَالَ النَّبِيُّ ﷺ: «وَالْقُرْآنُ حُجَّةٌ لَكَ أَوْ عَلَيْكَ».','board','warn'),
 (5,'وَلَوْ أَمَرْتُ النَّاسَ بِالْخَيْرِ وَلَمْ أَفْعَلْهُ؟','spk','warn'),
 (3,'اسْمَعْ قَوْلَ اللَّهِ: ﴿لِمَ تَقُولُونَ مَا لَا تَفْعَلُونَ كَبُرَ مَقْتًا عِندَ اللَّهِ أَن تَقُولُوا مَا لَا تَفْعَلُونَ﴾.','board','saff'),
 (2,'فَكَيْفَ النَّجَاةُ؟','spk','saff'),
 (0,'تَعَلَّمْ قَلِيلًا، وَافْهَمْهُ، ثُمَّ اعْمَلْ بِهِ قَبْلَ أَنْ تَزِيدَ.','board','steps'),
 (6,'إِذَنْ لَيْسَتِ الْعِبْرَةُ بِكَمْ حَفِظْتَ!','spk','steps'),
 (3,'بَلْ بِمَا غَيَّرَ فِيكَ مَا حَفِظْتَ.','spkP','steps'),
 (0,'وَقُلْ: «اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنْ عِلْمٍ لَا يَنْفَعُ».','board','dua'),
 (0,'ضَعْ إِعْجَابًا وَتَعْلِيقًا،','spk','dua'),
 (0,'فَذَلِكَ يُسَاعِدُ عَلَى نَشْرِ الْعِلْمِ.','end','dua'),
 (0,'جَزَاكَ اللَّهُ خَيْرًا.','end','dua'),
]
open('ep21.py','w').write('S = [\n' + ''.join(' %r,\n' % (x,) for x in S) + ']\n')
m = open('mk20.py').read().replace('scenes20','scenes21').replace('ep20','ep21').replace('compose20','compose21').replace('mux20','mux21').replace('٢٠','٢١')
open('mk21.py','w').write(m)
exec(m)
# board already on the table: no falling-paper opening
def sub(f, a, b):
    s = open(f).read(); assert a in s, (f, a); open(f,'w').write(s.replace(a, b))
sub('compose21.py', "DROP = next(c for c in chunks if c['mode'] == 'drop')", "DROP = dict(a=-10.0)")
sub('compose21.py', "fr = wide_frame(t, None, 'wide_empty')", "fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')")
sub('mux21.py', "a[i:i+n]+=x", "a[i:i+n]+=x if i>=0 else 0")

# opening: the whole majlis around the board that is already on the table
sub('compose21.py', "    elif mode == 'end':\n", "    elif idx == 0:\n        fr = wide_frame(t, chunks[0]['bd'], 'wide_parch')\n        d = ImageDraw.Draw(fr, 'RGBA')\n        fr.paste(head_crop('c%d_%d' % (sp, mouth_at(c, t)), t), (405, 90), CIRC)\n        d = ImageDraw.Draw(fr, 'RGBA')\n        d.ellipse([405, 90, 675, 360], outline=(255, 207, 58), width=6)\n        pill(d, 860, 225, NAMES[sp], 46)\n    elif mode == 'end':\n")
import re
s = open('compose21.py').read(); open('compose21.py','w').write(re.sub(r'picks = \[[^\]]*\]', 'picks = [0, 1, 2, 3, 4, 6, 9, 11, 13, 15, 17, 19]', s))
