# index.html: Ошибка №1 на картах — не заниматься репутацией (выступление, блок «10 ошибок»).
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=44.20
caps=[(0.05,"Ошибка №1 —"),(1.10,"не заниматься репутацией"),(2.76,"Не просите отзывы —"),(4.74,"падает рейтинг,"),(6.56,"уходят клиенты"),(8.50,"Как правильно?"),(9.42,"Собирать отзывы системно"),
(12.16,"Не пишите нигде"),(13.42,"«скидка за отзыв»"),(15.38,"Это нарушение правил Яндекса"),(18.76,"Мы не пишем нигде —"),(21.30,"мы просим:"),(22.12,"админ, официант"),
(24.00,"У Яндекса есть «ходоки»"),(26.98,"как в «Игре престолов»"),(28.58,"Они всё мониторят"),(31.48,"Отвечайте сразу"),(33.64,"и конструктивно на негатив"),(36.40,"Такие карточки выше"),
(38.04,"Не обязательно:"),(39.00,"«Спасибо, приходите ещё»"),(41.26,"Ответьте интересно")]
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
/*@font-face{font-family:Play;font-style:italic;font-weight:800;src:url(assets/fonts/playfair-display-cyrillic-800-italic.woff2)}*/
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

.card{position:absolute;left:30px;top:282px;width:1020px;height:590px;background:#fff;border-radius:28px;box-shadow:0 0 0 40px var(--ink);overflow:hidden;opacity:0;box-sizing:border-box;padding:28px 40px}
.card .t{font-weight:800;font-size:40px;color:var(--ink)}
.card .s{font-weight:500;font-size:23px;color:#888;margin-top:2px}
.badge{display:inline-block;background:#E5484D;color:#fff;font-weight:800;font-size:30px;padding:6px 16px;border-radius:10px;margin-bottom:10px}
.st{display:flex;align-items:center;gap:20px;font-weight:800;font-size:40px;color:var(--ink);padding:13px 0;border-top:2px solid #eee;opacity:0}
.st b{flex:none;width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;color:#fff;background:#E5484D}
.st.ok b{background:var(--ok)}
.rows{margin-top:16px}
.ad{position:relative;display:inline-block;margin:14px 0 6px;background:#FFF6DD;border:3px dashed #c9a227;border-radius:16px;padding:12px 22px;font-weight:800;font-size:34px;color:var(--ink);opacity:0}
.ad i{position:absolute;left:-10px;right:-10px;top:50%;height:7px;background:#E5484D;transform:rotate(-4deg) scaleX(0);transform-origin:left;border-radius:4px}
#stN{position:absolute;left:420px;top:290px;border:7px solid #E5484D;color:#E5484D;font-weight:800;font-size:40px;padding:6px 18px;border-radius:12px;background:rgba(255,255,255,.92);transform:rotate(-7deg);opacity:0;white-space:nowrap}
#watch{position:absolute;left:30px;top:282px;width:1020px;height:590px;background:var(--ink);border:4px solid var(--y);border-radius:28px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;padding:0 54px;opacity:0}
#watch .a{font-weight:800;font-size:84px;line-height:1.02;color:#fff}
#watch .a span{color:var(--y)}
#watch .b{margin-top:26px;font-weight:700;font-size:36px;color:#c9c9d1}
.rep{border-radius:18px;padding:16px 22px;margin-top:16px;font-weight:700;font-size:32px;line-height:1.25;opacity:0}
.rep small{display:block;font-size:22px;font-weight:800;margin-bottom:6px}
#r1{background:#FDECEC;color:#8a2a2d} #r1 small{color:#E5484D}
#r2{background:#E7F6EC;color:#14532d} #r2 small{color:var(--ok)}
#pay,#pay2,#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:#E5484D;color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay2 div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay3 div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>10 ошибок на картах</b></div>
 <div id="h">Ошибка №1:<br><span>не заниматься репутацией</span></div>
 <div class="card" id="cd1"><div class="badge">ОШИБКА №1</div><div class="t">Не заниматься репутацией</div>
  <div class="rows"><div class="st" id="a1"><b>✕</b>Не просить отзывы</div><div class="st" id="a2"><b>✕</b>Рейтинг падает</div><div class="st" id="a3"><b>✕</b>Клиенты уходят к соседям</div></div></div>
 <div class="card" id="cd2"><div class="t">Как правильно</div>
  <div class="rows"><div class="st ok" id="b1"><b>✓</b>Собирать отзывы системно</div></div>
  <div class="ad" id="adv">«Напиши отзыв — получи скидку»<i id="strike"></i></div>
  <div id="stN">НАРУШЕНИЕ ПРАВИЛ</div>
  <div class="rows"><div class="st ok" id="b2"><b>✓</b>Просить лично: админ, официант</div></div></div>
 <div id="watch"><div class="a">У Яндекса есть<br><span>«ходоки»</span></div><div class="b">ходят, мониторят, анализируют</div></div>
 <div class="card" id="cd4"><div class="t">Отвечайте на отзывы</div>
  <div class="rows"><div class="st ok" id="d1"><b>✓</b>Сразу</div><div class="st ok" id="d2"><b>✓</b>Конструктивно — даже на негатив</div></div></div>
 <div class="card" id="cd5"><div class="t">Как отвечать</div>
  <div class="rep" id="r1"><small>✕ ШАБЛОН</small>«Спасибо, приходите к нам ещё»</div>
  <div class="rep" id="r2"><small>✓ ОТВЕТ САЛОНА СО СЛАЙДА</small>«Ё, краш, сэнк за эмбу в комментах! Пикни другую стрижку — сделаем без кринжа»</div></div>
 <div id="pay"><div>ОТЗЫВ ЗА СКИДКУ — НЕЛЬЗЯ</div></div>
 <div id="pay2"><div>ТАКИЕ КАРТОЧКИ ВЫШЕ В ВЫДАЧЕ</div></div>
 <div id="pay3"><div>ОТВЕЧАЙ ПО-ЧЕЛОВЕЧЕСКИ</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
const card=(id,a,b)=>{tl.fromTo(id,{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},a);tl.to(id,{opacity:0,duration:.2},b);};
const pop=(id,t)=>tl.fromTo(id,{opacity:0,x:-30},{opacity:1,x:0,duration:.25,ease:"power2.out"},t);
card("#cd1",0.15,8.40); pop("#a1",2.76); pop("#a2",4.74); pop("#a3",6.56);
card("#cd2",8.50,23.90); pop("#b1",9.42);
tl.fromTo("#adv",{opacity:0,y:20},{opacity:1,y:0,duration:.25},12.16);
tl.to("#strike",{scaleX:1,duration:.35,ease:"power2.out"},15.38);
tl.fromTo("#stN",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},16.06);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},16.34);
tl.set("#pay",{opacity:0},18.70);
pop("#b2",21.30);
card("#watch",24.00,31.30);
card("#cd4",31.40,37.95); pop("#d1",32.34); pop("#d2",34.02);
tl.fromTo("#pay2",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},36.40);
tl.set("#pay2",{opacity:0},37.95);
tl.fromTo("#cd5",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},38.04);
tl.fromTo("#r1",{opacity:0,y:20},{opacity:1,y:0,duration:.25},39.00);
tl.fromTo("#r2",{opacity:0,y:20},{opacity:1,y:0,duration:.25,ease:"back.out(2)"},41.26);
tl.fromTo("#pay3",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},42.36);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
