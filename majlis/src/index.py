import json,html,collections
items=json.load(open('site/items.json',encoding='utf-8'))
secs=collections.OrderedDict()
for s,n,c in items: secs.setdefault(s,[]).append((n,c))
e=html.escape
def sid(i): return 's%d'%i
out=['''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>صور مجلس قصي</title>
<meta name="claude:search" content="معرض صور مرجعية ثلاثية الأبعاد لمجلس قصي وشخصيات الإيموجي الصفراء. تُعرض كل صورة وحدها بحجم كبير، ويمكن تكبيرها بالضغط عليها.">
<style>
body{margin:0;background:#14171c;color:#f3efe6;font-family:system-ui,"Segoe UI",Tahoma,sans-serif}
header{padding:20px 14px 6px;text-align:center}h1{margin:0;font-size:1.5rem;color:#ffcf3a}p{margin:6px 0;color:#bdb8ad}
nav{position:sticky;top:0;background:#14171cf2;display:flex;gap:8px;overflow-x:auto;padding:10px;z-index:2}
nav a{white-space:nowrap;color:#f3efe6;text-decoration:none;border:1px solid #4a4f59;border-radius:99px;padding:6px 14px}
section{max-width:820px;margin:0 auto;padding:0 12px;scroll-margin-top:60px}h2{color:#ffcf3a;border-bottom:1px solid #333944;padding-bottom:6px;scroll-margin-top:60px}
figure{margin:0 0 22px}figure img{width:100%;height:auto;display:block;border-radius:14px;cursor:zoom-in;background:#222}
figcaption{padding:8px 2px;color:#d9d4c8}
#v{position:fixed;inset:0;background:#000e;display:none;overflow:auto;z-index:9;touch-action:auto}#v.on{display:flex}
#v img{margin:auto;max-width:100%;max-height:100vh}#v.big img{max-width:none;max-height:none;width:220%}
#v button{position:fixed;top:12px;left:12px;font-size:1rem;padding:8px 16px;border-radius:99px;border:0;background:#ffcf3a;color:#111}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style></head><body><header><h1>صور مجلس قصي</h1><p>'''+str(len(items))+''' صورة. اضغط على أي صورة لتكبيرها.</p></header><nav>''']
out+=['<a href="#%s">%s</a>'%(sid(i),e(s)) for i,s in enumerate(secs)]
out.append('</nav>')
k=0
for i,(s,l) in enumerate(secs.items()):
    out.append('<section id="%s"><h2>%s</h2>'%(sid(i),e(s)))
    for n,c in l:
        k+=1
        out.append('<figure><img loading="lazy" src="img/%s.jpg" alt="%s"><figcaption>%d — %s</figcaption></figure>'%(n,e(s+' — '+c),k,e(c)))
    out.append('</section>')
out.append('''<div id="v"><button type="button">إغلاق</button><img alt=""></div>
<script>const v=document.getElementById('v'),m=v.querySelector('img');
document.querySelectorAll('figure img').forEach(i=>i.addEventListener('click',()=>{m.src=i.src;v.className='on'}));
m.addEventListener('click',()=>v.classList.toggle('big'));v.querySelector('button').addEventListener('click',()=>v.className='')</script></body></html>''')
open('site/index.html','w',encoding='utf-8').write('\n'.join(out))
print(len(items),len(secs))
