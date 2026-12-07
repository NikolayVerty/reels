# index.html для ролика из выступления: как проверить, работают ли карты — кабинету не верим, показатель №1 позиции.
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=38.20
caps=[(0.10,"Как мы отслеживаем?"),(1.54,"Тут много спорных моментов"),(3.28,"Человек даже не заходя,"),(5.16,"не звоня, без маршрута"),(6.94,"знает: «Это рядом с домом —"),(8.96,"просто пойду»"),(9.92,"Это тяжело отследить"),
(12.98,"Мы не опираемся"),(14.02,"на кабинет Яндекс Бизнеса"),(16.36,"Он может приукрашивать"),(18.54,"Как и 2ГИС"),(21.08,"Берём основные показатели"),(22.72,"Рост позиций на картах"),
(24.74,"Заходим через инкогнито"),(26.22,"смотрим по ключевому запросу,"),(28.70,"где карточка находится"),(30.02,"«Салон красоты»,"),(31.46,"«Автосервис Митино»"),(32.26,"Смотрим позиции"),(33.40,"в радиусе"),(35.82,"Показатель №1 —"),(36.82,"позиции на картах")]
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

.card{position:absolute;left:30px;top:282px;width:1020px;height:590px;background:#fff;border-radius:28px;box-shadow:0 0 0 40px var(--ink);overflow:hidden;opacity:0;box-sizing:border-box;padding:30px 44px}
.card .t{font-weight:800;font-size:42px;color:var(--ink)}
.card .s{font-weight:500;font-size:24px;color:#888;margin-top:2px}
.st{display:flex;align-items:center;gap:22px;font-weight:800;font-size:42px;color:var(--ink);padding:14px 0;border-top:2px solid #eee;opacity:0}
.st b{flex:none;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;color:#fff;background:#E5484D}
.st.ok b{background:var(--ok)} .st.ok{color:var(--ok)}
#rows1{margin-top:20px}
.tabs{display:flex;gap:14px;margin-top:18px}
.tab{font-weight:800;font-size:30px;padding:8px 18px;border-radius:12px;background:#eee;color:#555}
.tab.on{background:var(--ink);color:var(--y)}
#tab2{opacity:0}
.tiles{display:flex;gap:22px;margin-top:28px}
.tile{flex:1;background:#F3F4F6;border-radius:18px;padding:22px}
.tile .k{font-weight:700;font-size:28px;color:#666}
.tile .v{font-weight:800;font-size:76px;color:var(--ink);margin-top:6px;color:#bbb}
.tile .bars{display:flex;align-items:flex-end;gap:8px;height:70px;margin-top:14px}
.tile .bars i{flex:1;background:#2F6BFF;border-radius:4px}
#stampX{position:absolute;left:250px;top:250px;border:8px solid #E5484D;color:#E5484D;font-weight:800;font-size:58px;padding:8px 24px;border-radius:14px;background:rgba(255,255,255,.9);transform:rotate(-7deg);opacity:0;white-space:nowrap}
.q{display:flex;align-items:center;gap:16px;margin-top:20px;background:#F3F4F6;border-radius:16px;padding:14px 18px;opacity:0}
.q .inc{flex:none;background:#3B3B44;color:#fff;font-weight:800;font-size:24px;padding:6px 12px;border-radius:10px}
.q .txt{position:relative;font-weight:700;font-size:36px;color:var(--ink);height:46px;flex:1}
.q .txt span{position:absolute;left:0;top:0;white-space:nowrap;opacity:0}
.q .txt span.ph{color:#999;opacity:1}
#list{position:relative;margin-top:16px;height:330px}
.r{position:absolute;left:0;right:0;height:54px;border-radius:12px;background:#F3F4F6;display:flex;align-items:center;gap:16px;padding:0 18px;box-sizing:border-box;font-weight:800;font-size:30px;color:#aaa}
.r b{flex:none;width:40px;text-align:right;color:#bbb}
.r.me{background:var(--y);color:var(--ink);box-shadow:0 6px 18px rgba(0,0,0,.18);z-index:2}
.r.me b{color:var(--ink)}
#sch{position:absolute;right:44px;top:40px;font-weight:700;font-size:22px;color:#999}
#rad{position:absolute;right:44px;top:150px;background:var(--ok);color:#fff;font-weight:800;font-size:26px;padding:6px 14px;border-radius:10px;opacity:0}
#pay,#pay2,#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
#pay2 div{background:#E5484D;color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay3 div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>Суровый Питерский форум</b></div>
 <div id="h">Как проверить,<br><span>работают ли карты</span></div>
 <div class="card" id="cd1"><div class="t">Почему сложно посчитать</div><div class="s">клиент мог прийти так:</div>
  <div id="rows1">
   <div class="st" id="a1"><b>✕</b>Не заходил на сайт</div>
   <div class="st" id="a2"><b>✕</b>Не звонил</div>
   <div class="st" id="a3"><b>✕</b>Не строил маршрут</div>
   <div class="st ok" id="a4"><b>✓</b>Просто пришёл — «рядом с домом»</div>
  </div></div>
 <div class="card" id="cd2"><div class="t">Статистика в кабинете</div>
  <div class="tabs"><div class="tab on" id="tab1">Яндекс Бизнес</div><div class="tab on" id="tab2">2ГИС</div></div>
  <div class="tiles">
   <div class="tile"><div class="k">Просмотры</div><div class="v">???</div><div class="bars"><i style="height:40%"></i><i style="height:60%"></i><i style="height:75%"></i><i style="height:100%"></i></div></div>
   <div class="tile"><div class="k">Звонки</div><div class="v">???</div><div class="bars"><i style="height:30%"></i><i style="height:55%"></i><i style="height:70%"></i><i style="height:95%"></i></div></div>
   <div class="tile"><div class="k">Маршруты</div><div class="v">???</div><div class="bars"><i style="height:45%"></i><i style="height:50%"></i><i style="height:80%"></i><i style="height:100%"></i></div></div>
  </div>
  <div id="stampX">ПРИУКРАШИВАЕТ</div>
 </div>
 <div class="card" id="cd3"><div class="t">Показатель №1 — позиции</div><div id="sch">схема</div>
  <div class="q" id="q"><span class="inc">Инкогнито</span><div class="txt"><span class="ph" id="ph">ключевой запрос…</span><span id="q1">салон красоты</span><span id="q2">автосервис Митино</span></div></div>
  <div id="rad">в радиусе от точки</div>
  <div id="list"><div class="r" id="r1" style="top:0px"><b>1</b>████████ ████</div><div class="r" id="r2" style="top:58px"><b>2</b>████████ ████</div><div class="r" id="r3" style="top:116px"><b>3</b>████████ ████</div><div class="r" id="r4" style="top:174px"><b>4</b>████████ ████</div><div class="r" id="r5" style="top:232px"><b>5</b>████████ ████</div><div class="r me" id="me" style="top:232px"><b>?</b>Ваша карточка</div></div>
 </div>
 <div id="pay"><div>ЭТО ТЯЖЕЛО ОТСЛЕДИТЬ</div></div>
 <div id="pay2"><div>КАБИНЕТУ НЕ ВЕРИМ</div></div>
 <div id="pay3"><div>СМОТРИМ ПОЗИЦИИ НА КАРТАХ</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
tl.fromTo("#cd1",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},3.10);
const A={a1:3.82,a2:5.62,a3:6.36,a4:8.96};
for(const k in A) tl.fromTo("#"+k,{opacity:0,x:-30},{opacity:1,x:0,duration:.25,ease:"power2.out"},A[k]);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},10.18);
tl.set("#pay",{opacity:0},12.90);
tl.to("#cd1",{opacity:0,duration:.2},12.90);
tl.fromTo("#cd2",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},12.98);
tl.fromTo("#stampX",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},17.38);
tl.fromTo("#tab2",{opacity:0,x:-20},{opacity:1,x:0,duration:.25},18.76);
tl.fromTo("#pay2",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},19.26);
tl.set("#pay2",{opacity:0},21.00);
tl.to("#cd2",{opacity:0,duration:.2},21.00);
tl.fromTo("#cd3",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},21.08);
tl.to("#me",{y:-174,duration:1.2,ease:"power2.inOut"},23.24);
tl.fromTo("#q",{opacity:0,y:-10},{opacity:1,y:0,duration:.25},24.74);
tl.to("#ph",{opacity:0,duration:.15},30.02);
tl.to("#q1",{opacity:1,duration:.15},30.02);
tl.to("#q1",{opacity:0,duration:.15},31.40);
tl.to("#q2",{opacity:1,duration:.15},31.46);
tl.fromTo("#rad",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},33.40);
tl.fromTo("#pay3",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},35.82);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
