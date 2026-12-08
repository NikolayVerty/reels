# index.html для ролика из выступления (вопрос из зала): топ по «атмосфере» — 2ГИС vs Яндекс, как просить отзыв.
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=44.30
caps=[(0.02,"В 2ГИС — только"),(2.00,"покупка мест"),(3.32,"Нельзя быть в топе"),(4.80,"по запросу"),(6.54,"«атмосфера» или «кухня»"),(8.42,"Все места продаются"),
(10.22,"В Яндексе — можно"),(11.70,"Замечали в карточке?"),(13.50,"Зелёным подсвечено:"),(15.58,"атмосфера, кухня, персонал"),(17.80,"Хвалят персонал —"),(21.44,"100% по персоналу"),
(23.12,"Плохая доставка —"),(24.62,"20% отзывов о доставке"),(27.70,"Это первый маркер,"),(29.16,"на что обратить внимание"),
(30.78,"Как просить?"),(33.10,"Просто словами:"),(34.56,"«Всё ли понравилось?»"),(35.52,"Понравилась кухня —"),(37.68,"«Оставьте отзыв о кухне»"),(40.44,"или об официантах")]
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
.q{margin-top:18px;background:#F3F4F6;border-radius:18px;padding:18px 24px;font-weight:700;font-size:34px;line-height:1.25;color:var(--ink)}
.q small{display:block;font-size:22px;color:#888;margin-bottom:6px}
.cols{display:flex;gap:24px;margin-top:22px}
.col{flex:1;border-radius:18px;padding:18px 22px;border:4px solid #eee;opacity:0}
.col .n{font-weight:800;font-size:34px;color:var(--ink)}
.col .d{font-weight:700;font-size:28px;margin-top:8px}
#g2 .d{color:#E5484D} #ya .d{color:var(--ok)}
#g2{border-color:#E5484D} #ya{border-color:var(--ok)}
#st1{position:absolute;left:110px;top:430px;border:7px solid #E5484D;color:#E5484D;font-weight:800;font-size:44px;padding:6px 18px;border-radius:12px;background:rgba(255,255,255,.92);transform:rotate(-6deg);opacity:0;white-space:nowrap}
.chips{display:flex;gap:14px;flex-wrap:wrap;margin-top:22px}
.chip{background:#E7F6EC;color:var(--ok);font-weight:800;font-size:32px;padding:10px 18px;border-radius:14px;opacity:0}
.bar{margin-top:22px;opacity:0}
.bar .l{display:flex;justify-content:space-between;font-weight:800;font-size:32px;color:var(--ink)}
.bar .tr{height:26px;border-radius:13px;background:#eee;margin-top:8px;overflow:hidden}
.bar .f{height:100%;border-radius:13px;width:0}
#b1 .f{background:var(--ok)} #b2 .f{background:#E5484D}
#b2 .l span{color:#E5484D} #b1 .l span{color:var(--ok)}
#ex{position:absolute;right:40px;top:36px;font-weight:700;font-size:22px;color:#999}
.bub{margin-top:18px;background:#fff;border:4px solid var(--ink);border-radius:30px 30px 30px 6px;padding:16px 24px;font-weight:700;font-size:36px;color:var(--ink);box-shadow:8px 8px 0 var(--y);opacity:0;display:inline-block}
#pay,#pay2,#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:#E5484D;color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay2 div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
#pay3 div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>вопрос из зала</b></div>
 <div id="h">Как попасть в топ<br><span>по «атмосфере»?</span></div>
 <div class="card" id="cd1"><div class="t">Вопрос из зала</div>
  <div class="q"><small>ресторан, Новосибирск, популярен 2ГИС</small>«Хотим быть в топе по атмосфере. Как писать отзывы?»</div>
  <div class="cols"><div class="col" id="g2"><div class="n">2ГИС</div><div class="d">✕ только покупка мест</div></div>
  <div class="col" id="ya"><div class="n">Яндекс Карты</div><div class="d">✓ отзывы по темам</div></div></div>
  <div id="st1">ВСЁ ПРОДАЁТСЯ</div>
 </div>
 <div class="card" id="cd2"><div class="t">Что говорят в отзывах</div><div class="s">Яндекс сам считает темы отзывов</div><div id="ex">пример</div>
  <div class="chips"><div class="chip" id="k1">Атмосфера</div><div class="chip" id="k2">Кухня</div><div class="chip" id="k3">Персонал</div></div>
  <div class="bar" id="b1"><div class="l">Персонал<span>100% хвалят</span></div><div class="tr"><div class="f"></div></div></div>
  <div class="bar" id="b2"><div class="l">Доставка<span>20% отзывов — жалобы</span></div><div class="tr"><div class="f"></div></div></div>
 </div>
 <div class="card" id="cd3"><div class="t">Как просить отзыв</div><div class="s">лично, словами — о конкретном</div>
  <div><div class="bub" id="u1">«Всё ли вам понравилось?»</div></div>
  <div><div class="bub" id="u2">«Оставьте отзыв о нашей кухне»</div></div>
  <div><div class="bub" id="u3">«…или о наших официантах»</div></div>
 </div>
 <div id="pay"><div>В 2ГИС МЕСТА ТОЛЬКО ПРОДАЮТСЯ</div></div>
 <div id="pay2"><div>СМОТРИ, НА ЧТО ЖАЛУЮТСЯ</div></div>
 <div id="pay3"><div>ПРОСИ ОТЗЫВ О КОНКРЕТНОМ</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
tl.fromTo("#cd1",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},0.10);
tl.fromTo("#g2",{opacity:0,y:20},{opacity:1,y:0,duration:.25},2.00);
tl.fromTo("#st1",{opacity:0,scale:1.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},8.42);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},8.60);
tl.set("#pay",{opacity:0},10.10);
tl.fromTo("#ya",{opacity:0,y:20},{opacity:1,y:0,duration:.25},10.22);
tl.to("#cd1",{opacity:0,duration:.2},11.60);
tl.fromTo("#cd2",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},11.70);
tl.fromTo("#k1",{opacity:0,scale:.7},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},15.58);
tl.fromTo("#k2",{opacity:0,scale:.7},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},16.32);
tl.fromTo("#k3",{opacity:0,scale:.7},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},17.08);
tl.to("#b1",{opacity:1,duration:.2},18.40);
tl.to("#b1 .f",{width:"100%",duration:.8,ease:"power2.out"},21.44);
tl.to("#b2",{opacity:1,duration:.2},23.56);
tl.to("#b2 .f",{width:"20%",duration:.6,ease:"power2.out"},24.68);
tl.fromTo("#pay2",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},28.10);
tl.set("#pay2",{opacity:0},30.70);
tl.to("#cd2",{opacity:0,duration:.2},30.70);
tl.fromTo("#cd3",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},30.78);
tl.fromTo("#u1",{opacity:0,y:20},{opacity:1,y:0,duration:.25,ease:"back.out(2)"},34.56);
tl.fromTo("#u2",{opacity:0,y:20},{opacity:1,y:0,duration:.25,ease:"back.out(2)"},37.68);
tl.fromTo("#u3",{opacity:0,y:20},{opacity:1,y:0,duration:.25,ease:"back.out(2)"},40.44);
tl.fromTo("#pay3",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},41.46);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
