# index.html для ролика из выступления: геомедийная реклама — соседи не знают о бизнесе.
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=35.10
caps=[(0.20,"Геомедийная реклама"),(1.22,"Используем её активно"),(3.78,"Для чего она нужна?"),(4.85,"Замечали рекламу"),(5.95,"при построении маршрута?"),(6.97,"Едете куда-нибудь —"),(7.77,"реклама пиццерии"),(9.83,"реклама салона красоты"),(11.87,"рядом, в вашем районе"),
(14.03,"Это не для трафика,"),(15.91,"а для узнаваемости"),(18.05,"К нам приходят:"),(19.85,"«Массажный салон"),(21.25,"в соседнем доме —"),(22.03,"а соседи не знают»"),
(23.53,"Если часто мелькать"),(25.47,"на глазах:"),(26.19,"здесь массаж,"),(27.87,"здесь массаж,"),(28.41,"здесь клиника…"),(30.37,"Это быстро расскажет"),(32.09,"о бизнесе"),(33.01,"в вашей локации")]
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

#map{position:absolute;left:30px;top:282px;width:1020px;height:590px;background:#E9EBEF;border-radius:28px;box-shadow:0 0 0 40px var(--ink);overflow:hidden;opacity:0}
#map svg{position:absolute;inset:0}
.tag{position:absolute;left:26px;top:22px;background:var(--ink);color:var(--y);font-weight:800;font-size:28px;padding:8px 16px;border-radius:10px}
.pin{position:absolute;transform:translate(-50%,-100%);display:flex;flex-direction:column;align-items:center;opacity:0}
.pin .l{background:#fff;color:var(--ink);font-weight:800;font-size:30px;padding:6px 14px;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.18);white-space:nowrap}
.pin .d{width:34px;height:34px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#E5484D;margin-top:8px;border:4px solid #fff}
.pin.y .d{background:var(--y)} .pin.g .d{background:var(--ok)}
#car{position:absolute;left:0;top:0;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:#2F6BFF;border:6px solid #fff;box-shadow:0 0 0 8px rgba(47,107,255,.25);opacity:0}
.ad{position:absolute;left:26px;right:26px;bottom:24px;background:#fff;border-radius:18px;box-shadow:0 8px 24px rgba(0,0,0,.2);padding:16px 22px;font-weight:800;font-size:34px;color:var(--ink);opacity:0}
.ad small{display:inline-block;font-size:22px;background:#eee;color:#666;padding:3px 10px;border-radius:6px;margin-right:14px;vertical-align:middle}
.blk{position:absolute;border-radius:14px;box-sizing:border-box;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;font-size:32px;line-height:1.1;opacity:0}
#bA{left:250px;top:250px;width:230px;height:190px;background:#fff;border:6px solid #9aa0aa;color:#555}
#bB{left:560px;top:250px;width:230px;height:190px;background:var(--y);border:6px solid var(--ink);color:var(--ink)}
#dist{position:absolute;left:480px;top:330px;width:80px;border-top:5px dashed var(--ink);opacity:0}
#q{position:absolute;left:300px;top:150px;font-weight:800;font-size:80px;color:#E5484D;opacity:0}
#pay{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
#pay2{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay2 div{background:#E5484D;color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay3 div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>Суровый Питерский форум</b></div>
 <div id="h">Соседи не знают<br><span>о твоём бизнесе</span></div>
 <div id="map">
  <svg width="1020" height="590" viewBox="0 0 1020 590">
   <rect x="0" y="0" width="1020" height="590" fill="#E9EBEF"/>
   <rect x="600" y="430" width="260" height="160" rx="16" fill="#CFE8C6"/>
   <g stroke="#fff" stroke-width="26" fill="none" stroke-linecap="round">
    <path d="M0 200H1020M0 380H1020M0 520H1020M80 0V590M420 0V590M900 0V590M240 0V590M680 0V590"/>
   </g>
   <path id="route" d="M80 560 L80 380 L420 380 L420 200 L900 200 L900 70" stroke="#2F6BFF" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1700" stroke-dashoffset="1700"/>
  </svg>
  <div class="tag" id="tg1">Пример · вы строите маршрут</div>
  <div class="tag" id="tg2" style="opacity:0">Соседний дом</div>
  <div class="tag" id="tg3" style="opacity:0">Ваш район</div>
  <div id="car"></div>
  <div class="pin" id="p1" style="left:520px;top:360px"><div class="l">Пиццерия</div><div class="d"></div></div>
  <div class="pin" id="p2" style="left:800px;top:180px"><div class="l">Салон красоты</div><div class="d"></div></div>
  <div class="ad" id="ad1"><small>Реклама</small>Пиццерия — рядом с маршрутом</div>
  <div class="ad" id="ad2"><small>Реклама</small>Салон красоты в вашем районе</div>
  <div class="blk" id="bA">Соседний<br>дом</div>
  <div class="blk" id="bB">Массажный<br>салон</div>
  <div id="dist"></div>
  <div class="pin y" id="m1" style="left:160px;top:180px"><div class="l">Массаж</div><div class="d"></div></div>
  <div class="pin y" id="m2" style="left:600px;top:300px"><div class="l">Массаж</div><div class="d"></div></div>
  <div class="pin g" id="m3" style="left:800px;top:360px"><div class="l">Клиника</div><div class="d"></div></div>
  <div class="pin" id="m4" style="left:340px;top:360px"><div class="l">…</div><div class="d"></div></div>
 </div>
 <div id="pay"><div>ЧТОБЫ О ТЕБЕ УЗНАЛИ</div></div>
 <div id="pay2"><div>А СОСЕДИ НЕ ЗНАЮТ</div></div>
 <div id="pay3"><div>СТАНЬ ЗАМЕТНЫМ В РАЙОНЕ</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
// A: маршрут, реклама пиццерии и салона
tl.fromTo("#map",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},4.85);
tl.to("#route",{attr:{"stroke-dashoffset":0},duration:1.6,ease:"power1.inOut"},5.0);
tl.set("#car",{x:80,y:560,opacity:1},6.6);
const P=[[80,380],[420,380],[420,200],[900,200],[900,70]],D=[1.0,2.2,1.2,2.6,0.8];let t=6.97;
P.forEach((p,i)=>{tl.to("#car",{x:p[0],y:p[1],duration:D[i],ease:"none"},t);t+=D[i];});
tl.fromTo("#p1",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},7.77);
tl.fromTo("#ad1",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},8.47);
tl.to("#ad1",{opacity:0,y:40,duration:.2},9.70);
tl.fromTo("#p2",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},9.83);
tl.fromTo("#ad2",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},10.33);
tl.to("#ad2",{opacity:0,duration:.2},14.0);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},16.07);
tl.set("#pay",{opacity:0},18.0);
// B: соседний дом
tl.to(["#route","#car","#p1","#p2","#tg1"],{opacity:0,duration:.25},18.0);
tl.to("#tg2",{opacity:1,duration:.25},18.1);
tl.fromTo("#bA",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},18.05);
tl.fromTo("#bB",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},20.45);
tl.to("#dist",{opacity:1,duration:.2},21.51);
tl.fromTo("#pay2",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},22.03);
tl.set("#pay2",{opacity:0},23.45);
// C: метки по району
tl.to(["#bA","#bB","#dist","#tg2"],{opacity:0,duration:.25},23.5);
tl.to("#tg3",{opacity:1,duration:.25},23.6);
tl.fromTo("#m1",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},26.19);
tl.fromTo("#m2",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},27.87);
tl.fromTo("#m3",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},28.41);
tl.fromTo("#m4",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},29.19);
tl.fromTo("#pay3",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},30.37);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
