import re
src = open('compose12.py').read()
mark = '# ---------------------------------------------------------------- script:'
head, tail = src.split(mark, 1)
head += open('scenes15.py').read().split('def board(key, t):')[0] + '\n'
new = open('scenes15.py').read()
a, rest = tail.split('S = [', 1)
rest = rest[rest.index('# timing (provisional'):]
tail = a + open('ep15.py').read() + rest
tail = tail.replace("('board', 'spkP', 'end')", "('board', 'spkP', 'end', 'hook')")
# replace board()/popout with this episode's versions
i = tail.index('def board(key, t):'); j = tail.index('def coeffs(')
tail = tail[:i] + 'def board(key, t):' + new.split('def board(key, t):', 1)[1] + '\n' + tail[j:]
tail = tail.replace("    else:\n        fr = table_bg().copy()", "    elif mode == 'hook':\n        fr = table_bg().copy()\n        d = ImageDraw.Draw(fr, 'RGBA')\n        sheet = board(bd, t)\n        sh = 16*math.sin(t*60) if .35 < t - spans[bd][0] < 1.1 else 0\n        paste_quad(fr, sheet, [(96+sh, 420), (984+sh, 420), (1050+sh, 1560), (30+sh, 1560)], shadow=190)\n        fr = gasp(fr, c, t)\n        d = ImageDraw.Draw(fr, 'RGBA')\n    else:\n        fr = table_bg().copy()")
tail = tail.replace('ep12/', 'ep15/')
tail = re.sub(r'picks = \[[^\]]*\]', 'picks = [1, 2, 4, 5, 9, 11, 14, 16, 19, 21, 23, 25]', tail)
open('compose15.py', 'w').write(head + mark + tail)
m = open('mux12.py').read().replace('compose12', 'compose15').replace('ep12/', 'ep15/').replace('١٢', '١٥')
open('mux15.py', 'w').write(m)

c = open('compose15.py').read()
def rep(a, b):
    global c
    assert a in c, a
    c = c.replace(a, b)
rep("    if mode == 'drop': dur = 3.2\n", "    if mode == 'drop': dur = 3.2\n    if mode == 'play': dur = 5.0 if bd == 'house' else 5.5\n")
rep("('board', 'spkP', 'end', 'hook')", "('board', 'spkP', 'end', 'play')")
rep("elif mode == 'hook':", "elif mode == 'gasp':")
rep("sh = 16*math.sin(t*60) if .35 < t - spans[bd][0] < 1.1 else 0", "sh = 16*math.sin(t*60) if t - c['a'] < .6 else 0")
rep("fr = gasp(fr, c, t)\n        d = ImageDraw.Draw(fr, 'RGBA')\n", "fr = gasp(fr, c, t)\n        d = ImageDraw.Draw(fr, 'RGBA')\n        pause_icon(d)\n")
rep("av = head_crop('c%d_%d' % (sp, mouth_at(c, t)), t)\n        fr.paste(av, (405, 40), CIRC)", "if mode != 'play': fr.paste(head_crop('c%d_%d' % (sp, mouth_at(c, t)), t), (405, 40), CIRC)")
rep("d.ellipse([405, 40, 675, 310], outline=(255, 207, 58), width=6)\n        pill(d, 860, 175, NAMES[sp], 46)", "if mode != 'play':\n            d.ellipse([405, 40, 675, 310], outline=(255, 207, 58), width=6)\n            pill(d, 860, 175, NAMES[sp], 46)\n        if mode == 'ask': pause_icon(d)")
rep("if t < c['b'] + .35 and t >= c['a']:", "if c['tx'] and t < c['b'] + .35 and t >= c['a']:")
open('compose15.py','w').write(c)
x = open('mux15.py').read()
x = x.replace("NAMES[c['sp']],c['tx']) for c in chunks", "NAMES[c['sp']] if c['tx'] else 'مشهد صامت',c['tx']) for c in chunks").replace("for c in chunks:\n    if out", "for c in chunks:\n    if not c['tx']: continue\n    if out")
open('mux15.py','w').write(x)
