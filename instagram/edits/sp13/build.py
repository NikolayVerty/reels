# index.html для ролика из выступления: выключил рекламу — клиенты остались (Директ vs карты, тёплый трафик).
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=49.40
caps=[(0.10,"Директологи в зале есть?"),(2.30,"Камнями не бросайтесь"),(4.76,"Почему Яндекс Бизнес,"),(6.26,"а не Яндекс Директ?"),(9.66,"Директ приводит клиентов,"),(11.68,"пока есть бюджет"),(13.34,"Нет бюджета —"),(14.30,"нет клиентов"),
(15.69,"Карты работают иначе"),(17.43,"Клиенты приходят"),(18.93,"даже без бюджета"),(20.39,"Вижу на своём бизнесе"),(22.55,"Нет рекламной кампании —"),(24.27,"а поток клиентов"),(25.53,"всё равно есть"),
(26.41,"Это тёплый трафик"),(27.81,"как по сарафану"),(28.85,"как по рекомендации"),(32.71,"Почитали отзывы,"),(33.91,"увидели фотографии"),(35.43,"Классная упаковка,"),(36.19,"лид-магниты,"),(37.55,"сторис — всё понятно"),
(40.27,"Хорошие места,"),(41.17,"хорошая репутация"),(42.53,"Приходят уже купить"),(44.23,"Не нужно объяснять,"),(45.63,"кто вы"),(47.37,"Вас уже знают"),(48.09,"Это тёплый трафик")]
CH=[]; JS=[]
for i,(t,txt) in enumerate(caps):
    end=caps[i+1][0] if i+1<len(caps) else DUR
    CH.append(f'<div class="prow"><div class="plq" id="c{i}">{txt}</div></div>')
    JS.append(f'tl.fromTo("#c{i}",{{opacity:0,y:12,scale:.9}},{{opacity:1,y:0,scale:1,duration:.14,ease:"back.out(2.2)"}},{t});tl.set("#c{i}",{{opacity:0}},{end});')
html=r'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>
@font-face{font-family:Manrope;font-weight:500;src:url(assets/fonts/manrope-cyrillic-500-normal.woff2)}
@font-face{font-family:Manrope;font-weight:700;src:url(assets/fonts/manrope-cyrillic-700-normal.woff2)}
@font-face{font-family:Manrope;font-weight:800;src:url(assets/fonts/manrope-cyrillic-800-normal.woff2)}
@font-face{font-family:Manrope;font-weight:800;src:url(assets/fonts/manrope-latin-800-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:Manrope;font-weight:700;src:url(assets/fonts/manrope-latin-700-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:Play;font-style:italic;font-weight:800;src:url(assets/fonts/playfair-display-cyrillic-800-italic.woff2)}
:root{--y:#FFC24B;--ink:#0F0F12;--gr:#1A1A1F;--ok:#16A34A}
html,body{margin:0;background:#000}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--ink);font-family:Manrope,sans-serif}
#base{position:absolute;inset:0;width:1080px;height:1920px}
#ov{position:absolute;inset:0}
#lbl{position:absolute;left:60px;top:58px;font-weight:700;font-size:28px;color:#9a9aa3;letter-spacing:.5px}
#lbl b{color:var(--y)}
#h{position:absolute;left:60px;top:100px;width:960px;font-weight:800;font-size:66px;line-height:1.02;color:#fff}
#h span{color:var(--y)}
.prow{position:absolute;left:0;right:0;top:1340px;display:flex;justify-content:center}
.plq{background:var(--y);color:var(--ink);font-weight:800;font-size:56px;line-height:1.1;padding:10px 26px 14px;white-space:nowrap;box-shadow:6px 6px 0 var(--ink);opacity:0}

.card{position:absolute;left:30px;top:282px;width:1020px;height:590px;background:#fff;border-radius:28px;box-shadow:0 0 0 40px var(--ink);overflow:hidden;opacity:0}
.card .t{position:absolute;left:40px;top:28px;font-weight:800;font-size:40px;color:var(--ink)}
.card .s{position:absolute;left:40px;top:80px;font-weight:500;font-size:24px;color:#888}
.lg{position:absolute;font-weight:800;font-size:32px;opacity:0;white-space:nowrap}
#lgD{left:110px;top:150px;color:#E5484D} #lgG{left:640px;top:200px;color:var(--ok)}
#off{position:absolute;left:520px;top:120px;background:var(--ink);color:#fff;font-weight:800;font-size:26px;padding:6px 14px;border-radius:10px;opacity:0;transform:translateX(-50%)}
#zero{position:absolute;left:660px;top:420px;color:#E5484D;font-weight:800;font-size:30px;opacity:0}
#flow{position:absolute;left:740px;top:325px;color:var(--ok);font-weight:800;font-size:30px;opacity:0}
.it{display:flex;align-items:center;gap:20px;font-weight:800;font-size:40px;color:var(--ink);padding:9px 0;border-top:2px solid #eee;opacity:0}
.it b{flex:none;width:46px;height:46px;border-radius:50%;background:var(--ok);color:#fff;display:flex;align-items:center;justify-content:center;font-size:28px}
#list{position:absolute;left:40px;right:40px;top:130px;display:grid;grid-template-columns:1fr 1fr;column-gap:40px}
#warm{position:absolute;left:40px;top:150px;width:940px;font-family:Play;font-style:italic;font-weight:800;font-size:84px;line-height:1.05;color:var(--ink)}
#warm span{color:var(--ok)}
#stamp{position:absolute;left:280px;top:400px;border:8px solid var(--ok);color:var(--ok);font-weight:800;font-size:52px;padding:8px 24px;border-radius:14px;background:rgba(255,255,255,.92);transform:rotate(-6deg);opacity:0;white-space:nowrap}
#pay,#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay3 div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>Суровый Питерский форум</b></div>
 <div id="h">Выключил рекламу —<br><span>клиенты остались</span></div>
 <div class="card" id="cd1"><div class="t">Поток клиентов</div><div class="s">схема, не реальные данные</div>
  <svg width="1020" height="590" viewBox="0 0 1020 590" style="position:absolute;inset:0">
   <line x1="80" y1="510" x2="980" y2="510" stroke="#ccc" stroke-width="4"/>
   <line x1="80" y1="140" x2="80" y2="510" stroke="#ccc" stroke-width="4"/>
   <line id="div" x1="560" y1="160" x2="560" y2="510" stroke="#0F0F12" stroke-width="4" stroke-dasharray="12 10" opacity="0"/>
   <path id="pD" d="M80 210 L560 210 L600 495 L980 495" stroke="#E5484D" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1400" stroke-dashoffset="1400"/>
   <path id="pG" d="M80 470 C 260 430, 420 340, 560 310 S 820 280, 980 270" stroke="#16A34A" stroke-width="12" fill="none" stroke-linecap="round" stroke-dasharray="1100" stroke-dashoffset="1100"/>
  </svg>
  <div class="lg" id="lgD">Директ</div><div class="lg" id="lgG">Яндекс Карты</div>
  <div id="off">реклама выкл</div>
  <div id="zero">нет бюджета = 0</div>
  <div id="flow">поток есть</div>
 </div>
 <div class="card" id="cd2"><div class="t">Тёплый трафик</div><div class="s">что человек видит до того, как прийти</div>
  <div id="warm">Как по <span>сарафану</span></div>
  <div id="list">
   <div class="it" id="i1"><b>✓</b>Отзывы</div><div class="it" id="i2"><b>✓</b>Фотографии</div>
   <div class="it" id="i3"><b>✓</b>Упаковка</div><div class="it" id="i4"><b>✓</b>Лид-магниты</div>
   <div class="it" id="i5"><b>✓</b>Сторис</div><div class="it" id="i6"><b>✓</b>Репутация</div>
  </div>
  <div id="stamp">ПРИХОДЯТ КУПИТЬ</div>
 </div>
 <div id="pay"><div>ПОТОК КЛИЕНТОВ ОСТАЁТСЯ</div></div>
 <div id="pay3"><div>ВАС УЖЕ ЗНАЮТ</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
tl.fromTo("#cd1",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},4.76);
tl.to("#lgD",{opacity:1,duration:.2},9.66);
tl.to("#pD",{attr:{"stroke-dashoffset":920},duration:1.8,ease:"none"},9.66);
tl.to("#div",{attr:{opacity:1},duration:.2},13.34);
tl.fromTo("#off",{opacity:0,y:-10},{opacity:1,y:0,duration:.2},13.34);
tl.to("#pD",{attr:{"stroke-dashoffset":0},duration:.8,ease:"power2.in"},13.74);
tl.fromTo("#zero",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},14.52);
tl.to("#lgG",{opacity:1,duration:.2},15.69);
tl.to("#pG",{attr:{"stroke-dashoffset":550},duration:2.2,ease:"none"},15.69);
tl.to("#pG",{attr:{"stroke-dashoffset":0},duration:1.6,ease:"none"},18.93);
tl.fromTo("#flow",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},23.05);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},25.53);
tl.set("#pay",{opacity:0},26.40);
tl.to("#cd1",{opacity:0,duration:.2},26.41);
tl.fromTo("#cd2",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},26.41);
tl.to("#warm",{opacity:0,duration:.2},32.50);
const T={i1:32.71,i2:33.91,i3:35.43,i4:36.65,i5:37.55,i6:41.17};
for(const k in T) tl.fromTo("#"+k,{opacity:0,x:-30},{opacity:1,x:0,duration:.25,ease:"power2.out"},T[k]);
tl.fromTo("#stamp",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},42.53);
tl.fromTo("#pay3",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},47.37);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
