"""Рождественская пати прошла: /xmas26/ собирается из осенней страницы /fall26/ (фото, программа), баннеры «следующая» → Valentine's.
Запуск один раз из корня репозитория. Старая страница регистрации — в истории git (до 26.12.2026)."""
import re,json
fall=open('fall26/index.html').read(); home=open('index.html').read()
HEART='<path d="M12 20.5C5 15.5 2.5 12 2.5 8.4 2.5 5.6 4.6 3.6 7.2 3.6c2 0 3.7 1.1 4.8 3 1.1-1.9 2.8-3 4.8-3 2.6 0 4.7 2 4.7 4.8 0 3.6-2.5 7.1-9.5 12.1z"></path>'
VCSS='''.xban.love{background:#3B0A1A;border-color:#E5243B}.xban.love:hover{border-color:#FF8FA3}
.xban.love .candy{background:repeating-linear-gradient(135deg,#E5243B 0 18px,#FFF7F9 18px 36px,#FF8FA3 36px 54px)}
.xban.love h3 span{color:#3B0A1A}
'''
def banner(s):
    i=s.index('<a class="xban" href="/xmas26/">'); j=s.index('</a>',i); b=s[i:j]
    b=b.replace('class="xban" href="/xmas26/"','class="xban love" href="/love/"').replace('CHRISTMAS EDITION','VALENTINE’S EDITION').replace('December 19','February 14').replace('>DEC<','>FEB<').replace('>19<','>14<')
    b=re.sub(r'<path d="M12 2v20.*?</path>\s*<path .*?</path>',HEART,b).replace('#4ADE80','#FF8FA3')
    assert 'M12 2v20' not in b
    s=s[:i]+b+s[j:]
    return s.replace('.xtxt{position:relative',VCSS+'.xtxt{position:relative',1)
fall=banner(fall)
# ---------- страница Christmas
x=fall
def rep(a,b,n=1):
    global x
    assert x.count(a)>=1,a[:80]
    x=x.replace(a,b) if n==0 else x.replace(a,b,n)
rep('<title>TEENS PARTY · OCT 31, 2026</title>','<title>TEENS PARTY · CHRISTMAS · DEC 19, 2026</title>')
rep('TEENS PARTY 31 октября 2026 — программа и фото.','TEENS PARTY Christmas, 19 декабря 2026 — программа и фото.')
rep('/fall26/','/xmas26/',0)
P=[('Горячий бар','Безалкогольный глинтвейн, какао с маршмеллоу и печенье.',('Hot bar','Alcohol-free mulled punch, cocoa with marshmallows and cookies.'),('Гарячий бар','Безалкогольний глінтвейн, какао з маршмелоу та печиво.')),
('Секретная миссия','Тайное задание по QR: выполни так, чтобы никто не догадался.',('Secret mission','A secret task by QR: do it so nobody finds out.'),('Таємна місія','Таємне завдання через QR: виконай так, щоб ніхто не здогадався.')),
('Квиз','Командная битва: рождественские фильмы, песни и факты.',('Quiz','A team battle: Christmas movies, songs and facts.'),('Квіз','Командна битва: різдвяні фільми, пісні та факти.')),
('Битва свитеров','Самый нелепый свитер выбирали голосованием.',('Sweater battle','Everyone voted for the ugliest sweater.'),('Битва светрів','Найбезглуздіший светр обирали голосуванням.')),
('Ужин','Много вкусной еды и десерты.',('Dinner','Lots of good food and desserts.'),('Вечеря','Багато смачної їжі та десерти.')),
('Real Talk','Коротко и честно о том, зачем вообще Рождество.',('Real Talk','Short and honest: why Christmas at all.'),('Real Talk','Коротко й чесно про те, навіщо взагалі Різдво.'))]
i=x.index('<div class="pgrid"'); i=x.index('>',i)+1; j=x.index('</details>',i)
x=x[:i]+'\n'+''.join(f'''    <div style="border: 1px solid #1F7A46; border-radius: 20px; padding: 22px; display: flex; flex-direction: column; gap: 10px; min-height: 150px">
      <span style="font-family: Unbounded, sans-serif; font-weight: 700; font-size: 14px; color: #FF6B6B">{n:02d}</span>
      <span style="font-family: Unbounded, sans-serif; font-weight: 700; font-size: 22px; line-height: 1.1">{t}</span>
      <span style="color: #B7C4BC; font-size: 15px">{d}</span>
    </div>
''' for n,(t,d,_,_) in enumerate(P,1))+'  </div>\n'+x[j:]
m=re.search(r'var TR=(\{.*?\});\n',x); tr=json.loads(m.group(1)); 
for t,d,e,u in P: tr[t]=[e[0],u[0]]; tr[d]=[e[1],u[1]]
tr={k:v for k,v in tr.items() if 'Оригиналы' not in k and '385' not in k}
N=len(json.load(open('xmas26/photos.json'))); tr[f'Показать все {N} фото']=[f'Show all {N} photos',f'Показати всі {N} фото']
x=x[:m.start(1)]+json.dumps(tr,ensure_ascii=False)+x[m.end(1):]
rep('Показать все 385 фото',f'Показать все {N} фото')
x=re.sub(r'  <div class="orig">.*?</div>\n','',x,count=1)
FEAT=['x_5Q4A0360','x_5Q4A0193','x_5Q4A0081','x_5Q4A0386','x_5Q4A0094','x_IMG_1010']
x=re.sub(r"var FEAT=\[.*?\]",'var FEAT='+json.dumps(FEAT),x,1)
# название события под заголовком + рождественские краски + снег
rep('-webkit-text-stroke: 2px #F4F4F5">PARTY</span></h1>','-webkit-text-stroke: 2px #F4F4F5">PARTY</span></h1>\n    <span style="display: block; margin-top: 18px; font-family: Unbounded, sans-serif; font-weight: 700; font-size: clamp(18px, 2.6vw, 30px); color: #FF6B6B">CHRISTMAS · DEC 19</span>')
k=x.index('<a class="xban'); a,b=x[:k],x[k:]; ke=b.index('</a>'); ban,b=b[:ke],b[ke:]
def col(s):
    for p,q in (('#0E0F12; color: #F4F4F5; font-family: Inter','transparent; color: #F4F4F5; font-family: Inter'),('background:#0E0F12}','background:#0B1A13}'),('color: #0E0F12; -webkit-text-stroke','color: #0B1A13; -webkit-text-stroke'),('background:#0E0F12!important','background:#0B1A13!important'),('#15171B','#10231A'),('#2A2D35','#1F7A46'),('#3A3D46','#2B8A54'),('#1C1F25','#16301F'),('#FF8A3D','#EF4444'),('#FFB27A','#FF8A8A')): s=s.replace(p,q)
    return s
x=col(a)+ban+col(b)
rep('</style>','#snow{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:1}\n</style>')
rep('<div class="lb" id="lb"','<canvas id="snow" aria-hidden="true"></canvas>\n<div class="lb" id="lb"')
i=x.rindex('</script>'); x=x[:i]+'''
/* снег */
(function(){ if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var c=document.getElementById('snow'), x=c.getContext('2d'), F=[], W, H, d=Math.min(2,window.devicePixelRatio||1), last=0;
  function size(){ W=window.innerWidth; H=window.innerHeight; c.width=W*d; c.height=H*d; x.setTransform(d,0,0,d,0,0); }
  size(); window.addEventListener('resize',size);
  for(var i=0;i<(W<720?28:60);i++) F.push({x:Math.random(),y:Math.random()*H,r:1+Math.random()*2.4,v:14+Math.random()*26,p:Math.random()*6.3});
  function step(t){ var dt=Math.min(.05,(t-last)/1000||0); last=t; x.clearRect(0,0,W,H); x.fillStyle='rgba(255,255,255,.55)';
    F.forEach(function(f){ f.y+=f.v*dt; if(f.y>H+5){ f.y=-5; f.x=Math.random(); } x.beginPath(); x.arc(f.x*W+Math.sin(t/1600+f.p)*14,f.y,f.r,0,6.3); x.fill(); });
    requestAnimationFrame(step); }
  requestAnimationFrame(step); })();
'''+x[i:]
assert '/fall26' not in x
open('xmas26/index.html','w').write(x); open('fall26/index.html','w').write(fall)
# ---------- главная
h=banner(home).replace('<!-- NEXT EVENT: карточка в рождественских красках -->','<!-- NEXT EVENT: Valentine’s -->')
# карточка Christmas: фото вместо заглушки, на первое место после активных
e=h.index('>MERRY CHRISTMAS<'); s0=h.rindex('    <div data-cat="party"',0,e); s1=h.index('    <div data-cat="empty"',e); h=h[:s0]+h[s1:]
f=h.index('src="/fall26/p/b_5Q4A2391.webp"'); c0=h.rindex('    <div data-cat="party"',0,f); c1=h.index('    <div data-cat="trip"',f); card=h[c0:c1]
card=card.replace('/fall26/p/b_5Q4A2391.webp','/xmas26/p/x_5Q4A0360.webp').replace('Общее фото всех участников TEENS PARTY','Общее фото участников рождественской TEENS PARTY').replace('OCT 31, 2026','DEC 19, 2026').replace('>TEENS PARTY<','>Christmas<').replace('href="/fall26/"','href="/xmas26/"')
a=h.index('id="actEv"'); a=h.index('\n',a)+1; h=h[:a]+card+h[a:]
# галерея
g='<button type="button" class="chip" data-g="gb">'; h=h.replace(g,'<button type="button" class="chip" data-g="xm">Christmas</button>'+g,1)
def cell(f,alt): return f'''      <div style="flex: none; width: var(--gw); min-width: 240px; scroll-snap-align: start; position: relative; border-radius: 20px; overflow: hidden">
        <img loading="lazy" decoding="async" src="/xmas26/t/{f}.webp" data-full="/xmas26/p/{f}.webp" alt="{alt}" style="display: block; width: 100%; aspect-ratio: 4 / 3; object-fit: cover; object-position: center">
        <span style="position: absolute; left: 12px; bottom: 12px; background: #0E0F12; color: #F4F4F5; font-weight: 700; font-size: 12px; padding: 7px 12px; border-radius: 999px">Christmas · DEC 19</span>
      </div>
'''
q=h.index('    <div data-gcat="gb"'); h=h[:q]+'    <div data-gcat="xm" style="display: contents">\n'+''.join(cell(f,'Общее фото участников рождественской TEENS PARTY' if i==0 else '') for i,f in enumerate(FEAT))+'    </div>\n'+h[q:]
o0=h.index("  var rest=[], tpw="); o1=h.index("  lb.querySelector('.x')",o0)
h=h[:o0]+'''  [['tp','/fall26/'],['xm','/xmas26/']].forEach(function(S){
    var rest=[], w=$$('[data-gcat="'+S[0]+'"]',grail).pop(), tpl=w.lastElementChild, dir=S[1];
    function more(n){ rest.splice(0,n).forEach(function(f){ var c=tpl.cloneNode(true), g=c.querySelector('img'); g.alt=''; g.src=dir+'t/'+f+'.webp'; g.setAttribute('data-full',dir+'p/'+f+'.webp'); w.appendChild(c); }); }
    function near(){ if(rest.length && w.style.display!=='none' && w.lastElementChild.getBoundingClientRect().left<grail.getBoundingClientRect().right+grail.clientWidth*2) more(12); }
    grail.addEventListener('scroll', near, {passive:true});
    fetch(dir+'photos.json').then(function(r){ return r.json(); }).then(function(d){ var have=$$('img',w).map(function(x){ return x.getAttribute('src'); }).join(' '); rest=d.map(function(x){ return x.f; }).filter(function(f){ return have.indexOf(f)<0; }); more(6); }).catch(function(){});
  });
'''+h[o1:]
m=re.search(r'var TR=(\{.*?\});\n',h); tr=json.loads(m.group(1)); tr['Общее фото участников рождественской TEENS PARTY']=['Group photo from the Christmas TEENS PARTY','Спільне фото учасників різдвяної TEENS PARTY']
h=h[:m.start(1)]+json.dumps(tr,ensure_ascii=False)+h[m.end(1):]
open('index.html','w').write(h)
r=open('robots.txt').read()
if '/xmas26/' not in r: open('robots.txt','w').write(r.rstrip('\n')+'\nDisallow: /xmas26/\n')
