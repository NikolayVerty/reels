# index.html для ролика из выступления: показатель №2 подменный номер, №3 UTM-метки.
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=48.70
caps=[(0.05,"Показатель №2 —"),(0.83,"подменный номер"),(1.67,"Ставим его везде,"),(3.55,"где возможно"),(4.45,"Чтобы оценить,"),(6.05,"сколько трафика"),(8.77,"дают геосервисы"),
(10.55,"В подписке Яндекс Бизнеса"),(12.65,"подключается бесплатно"),(14.87,"Мы рекомендуем"),(15.81,"Или свой коллтрекинг,"),(17.79,"телефония — ставьте"),
(19.77,"Увидим номера звонивших"),(22.17,"Выгрузим базу в CRM"),(25.29,"и оценим работу"),(26.65,"администраторов"),
(28.65,"UTM-метки —"),(29.77,"метки в ссылках"),(31.57,"все знают, что это"),(33.87,"Маркируем рекламу:"),(37.21,"Яндекс Карты, 2ГИС,"),(38.17,"Google Maps —"),(38.75,"каждой своя метка"),
(40.33,"В Яндекс Метрике"),(41.85,"видим целевое действие:"),(46.09,"заявка, звонок"),(47.29,"или что-то ещё")]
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
.src{position:absolute;left:44px;width:430px;height:84px;border-radius:16px;background:#F3F4F6;display:flex;align-items:center;justify-content:space-between;padding:0 22px;box-sizing:border-box;opacity:0}
.src .n{font-weight:800;font-size:32px;color:var(--ink)}
.src .p{font-weight:800;font-size:28px;color:#2F6BFF;font-variant-numeric:tabular-nums}
#s1{top:140px} #s2{top:240px} #s3{top:340px}
#arr{position:absolute;left:490px;top:150px;opacity:0}
#phone{position:absolute;left:640px;top:220px;width:330px;height:120px;border-radius:20px;background:var(--ink);color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-weight:800;font-size:34px;opacity:0}
#phone small{font-size:22px;color:var(--y);margin-top:4px}
#free{position:absolute;left:44px;top:452px;background:var(--ok);color:#fff;font-weight:800;font-size:30px;padding:10px 18px;border-radius:12px;opacity:0}
#ct{position:absolute;left:560px;top:452px;background:#eee;color:var(--ink);font-weight:800;font-size:30px;padding:10px 18px;border-radius:12px;opacity:0}
.st{display:flex;align-items:center;gap:22px;font-weight:800;font-size:42px;color:var(--ink);padding:16px 0;border-top:2px solid #eee;opacity:0}
.st b{flex:none;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:32px;color:#fff;background:var(--ok)}
#rows2{margin-top:22px}
.lnk{position:absolute;left:44px;width:520px;height:70px;border-radius:14px;background:#F3F4F6;display:flex;align-items:center;padding:0 18px;box-sizing:border-box;font-weight:700;font-size:23px;color:#555;opacity:0;white-space:nowrap}
.lnk b{color:var(--ink);margin-right:10px;font-size:26px}
.lnk i{font-style:normal;color:#2F6BFF}
#u1{top:130px} #u2{top:215px} #u3{top:300px}
#arr2{position:absolute;left:592px;top:150px;opacity:0}
#met{position:absolute;left:722px;top:120px;width:255px;border-radius:18px;background:var(--ink);padding:18px 20px;box-sizing:border-box;opacity:0}
#met .h{font-weight:800;font-size:28px;color:var(--y);margin-bottom:10px}
#met .g{font-weight:800;font-size:30px;color:#fff;padding:8px 0;border-top:2px solid #333;opacity:0}
#met .g::before{content:"✓ ";color:#4ADE80}
#pay,#pay2,#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
#pay2 div,#pay3 div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>Суровый Питерский форум</b></div>
 <div id="h">Сколько клиентов<br><span>дают карты?</span></div>
 <div class="card" id="cd1"><div class="t">Показатель №2 — подменный номер</div><div class="s">схема: у каждой площадки свой номер</div>
  <div class="src" id="s1"><span class="n">Яндекс Карты</span><span class="p">номер 1</span></div>
  <div class="src" id="s2"><span class="n">2ГИС</span><span class="p">номер 2</span></div>
  <div class="src" id="s3"><span class="n">Google Maps</span><span class="p">номер 3</span></div>
  <div id="arr"><svg width="140" height="240" viewBox="0 0 140 240"><path d="M0 20 C70 20,70 120,130 120 M0 120 L130 120 M0 220 C70 220,70 120,130 120" stroke="#0F0F12" stroke-width="6" fill="none"/><path d="M118 108 L134 120 L118 132" stroke="#0F0F12" stroke-width="6" fill="none"/></svg></div>
  <div id="phone">Ваш телефон<small>звонки посчитаны</small></div>
  <div id="free">Бесплатно в подписке Яндекс Бизнеса</div><div id="ct">или свой коллтрекинг</div>
 </div>
 <div class="card" id="cd2"><div class="t">Что даёт подменный номер</div>
  <div id="rows2">
   <div class="st" id="w1"><b>✓</b>Номера звонивших</div>
   <div class="st" id="w2"><b>✓</b>Базу — в CRM</div>
   <div class="st" id="w3"><b>✓</b>Оценку работы администраторов</div>
  </div></div>
 <div class="card" id="cd3"><div class="t">Показатель №3 — UTM-метки</div><div class="s">своя метка в ссылке у каждой карты</div>
  <div class="lnk" id="u1"><b>Яндекс Карты</b>?utm_source=<i>yandex_maps</i></div>
  <div class="lnk" id="u2"><b>2ГИС</b>?utm_source=<i>2gis</i></div>
  <div class="lnk" id="u3"><b>Google Maps</b>?utm_source=<i>google_maps</i></div>
  <div id="arr2"><svg width="140" height="240" viewBox="0 0 140 240"><path d="M0 20 C70 20,70 120,130 120 M0 120 L130 120 M0 220 C70 220,70 120,130 120" stroke="#0F0F12" stroke-width="6" fill="none"/><path d="M118 108 L134 120 L118 132" stroke="#0F0F12" stroke-width="6" fill="none"/></svg></div>
  <div id="met"><div class="h">Яндекс Метрика</div><div class="g" id="g1">Заявка</div><div class="g" id="g2">Звонок</div><div class="g" id="g3">Другое</div></div>
 </div>
 <div id="pay"><div>СКОЛЬКО ДАЮТ КАРТЫ</div></div>
 <div id="pay2"><div>КАЖДЫЙ ЗВОНОК — НА ВИДУ</div></div>
 <div id="pay3"><div>ВИДНО, С КАКОЙ КАРТЫ ЗАЯВКА</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
tl.fromTo("#cd1",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},1.50);
tl.fromTo("#s1",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},2.29);
tl.fromTo("#s2",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},2.70);
tl.fromTo("#s3",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},3.10);
tl.to("#arr",{opacity:1,duration:.25},4.45);
tl.fromTo("#phone",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},4.81);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},6.05);
tl.set("#pay",{opacity:0},10.40);
tl.fromTo("#free",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},12.65);
tl.to("#free",{opacity:0,duration:.2},15.70);
tl.fromTo("#ct",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},15.81);
tl.to("#cd1",{opacity:0,duration:.2},19.60);
tl.fromTo("#cd2",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},19.70);
tl.fromTo("#w1",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},20.85);
tl.fromTo("#w2",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},22.17);
tl.fromTo("#w3",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},26.65);
tl.fromTo("#pay2",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},26.95);
tl.set("#pay2",{opacity:0},28.55);
tl.to("#cd2",{opacity:0,duration:.2},28.55);
tl.fromTo("#cd3",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},28.65);
tl.fromTo("#u1",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},30.55);
tl.fromTo("#u2",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},37.77);
tl.fromTo("#u3",{opacity:0,x:-30},{opacity:1,x:0,duration:.25},38.17);
tl.to("#arr2",{opacity:1,duration:.25},40.33);
tl.fromTo("#met",{opacity:0,scale:.85},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},40.57);
tl.fromTo("#g1",{opacity:0,x:-20},{opacity:1,x:0,duration:.25},46.09);
tl.fromTo("#g2",{opacity:0,x:-20},{opacity:1,x:0,duration:.25},46.81);
tl.fromTo("#g3",{opacity:0,x:-20},{opacity:1,x:0,duration:.25},47.43);
tl.fromTo("#pay3",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},43.11);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
