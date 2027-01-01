import re
src = open('compose12.py').read()
mark = '# ---------------------------------------------------------------- script:'
head, tail = src.split(mark, 1)
head += open('scenes13.py').read().split('def board(key, t):')[0] + '\n'
new = open('scenes13.py').read()
a, rest = tail.split('S = [', 1)
rest = rest[rest.index('# timing (provisional'):]
tail = a + open('ep13.py').read() + rest
tail = tail.replace("('board', 'spkP', 'end')", "('board', 'spkP', 'end', 'hook')")
# replace board()/popout with this episode's versions
i = tail.index('def board(key, t):'); j = tail.index('def coeffs(')
tail = tail[:i] + 'def board(key, t):' + new.split('def board(key, t):', 1)[1] + '\n' + tail[j:]
tail = tail.replace("    else:\n        fr = table_bg().copy()", "    elif mode == 'hook':\n        fr = table_bg().copy()\n        d = ImageDraw.Draw(fr, 'RGBA')\n        sheet = board(bd, t)\n        sh = 16*math.sin(t*60) if .35 < t - spans[bd][0] < 1.1 else 0\n        paste_quad(fr, sheet, [(96+sh, 420), (984+sh, 420), (1050+sh, 1560), (30+sh, 1560)], shadow=190)\n        fr = gasp(fr, c, t)\n        d = ImageDraw.Draw(fr, 'RGBA')\n    else:\n        fr = table_bg().copy()")
tail = tail.replace('ep12/', 'ep13/')
tail = re.sub(r'picks = \[[^\]]*\]', 'picks = [0, 1, 2, 3, 5, 8, 11, 14, 16, 20, 23, 28]', tail)
open('compose13.py', 'w').write(head + mark + tail)
m = open('mux12.py').read().replace('compose12', 'compose13').replace('ep12/', 'ep13/').replace('١٢', '١٣')
open('mux13.py', 'w').write(m)
