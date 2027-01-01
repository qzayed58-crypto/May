import wave, subprocess, numpy as np
src=open('compose14.py').read(); ns={'__name__':'m'}; exec(compile(src,'compose14.py','exec'),ns)
chunks,TOTAL,NAMES,DROP=ns['chunks'],ns['TOTAL'],ns['NAMES'],ns['DROP']
sr=44100; a=np.zeros(int(TOTAL*sr)); rng=np.random.default_rng(5)
n=int(.7*sr); noise=np.diff(rng.standard_normal(n+1)); env=np.sin(np.linspace(0,np.pi,n))**2*(.4+.6*np.abs(np.sin(np.linspace(0,23,n))))
x=noise*env; x*=10**(-56/20)/np.abs(x).max(); i=int(DROP['a']*sr); a[i:i+n]+=x
with wave.open('ep14/a.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.round(a*32767).astype('<i2').tobytes())
open('ep14/list.txt','w').write("file 'part0.mp4'\nfile 'part1.mp4'\n")
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','ep14/list.txt','-i','ep14/a.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','96k','-shortest','/home/claude/مجلس قصي - الحلقة ١٤.mp4'],check=True)
f=lambda s:'%d:%05.2f'%(s//60,s%60)
open('/home/claude/توقيت الحلقة ١٤.txt','w').write(''.join('%s – %s | %s: %s\n'%(f(c['a']),f(c['b']),NAMES[c['sp']] if c['tx'] else 'مشهد صامت',c['tx']) for c in chunks))
out=[];
for c in chunks:
    if not c['tx']: continue
    if out and out[-1][0]==c['sp']: out[-1][1].append(c['tx'])
    else: out.append((c['sp'],[c['tx']]))
open('/home/claude/نص الحلقة ١٤.txt','w').write('\n\n'.join('%s: %s'%(NAMES[s],' '.join(t)) for s,t in out)+'\n')
