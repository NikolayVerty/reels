# index.html для ролика из выступления: кейсы — сколько стоит заявка с карт (цифры со слайда выступления).
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=38.20
caps=[(0.05,"Показатели наших клиентов"),(3.82,"до 400 ₽ за лид —"),(5.66,"автосервис в Москве"),(7.06,"Land Rover"),(7.90,"Ещё кейс —"),(10.00,"МРТ-центр:"),(10.66,"747 заявок в месяц"),
(12.34,"Заявка — это обращение:"),(14.92,"звонок или заявка на сайте"),(16.66,"Цена лида — 129 ₽"),(18.98,"Салон тайского массажа:"),(20.86,"343 заявки в месяц"),(24.06,"по 148 ₽"),
(25.68,"Фитнес-клуб,"),(26.82,"премиальный:"),(28.20,"90 заявок в месяц"),(29.32,"по 770 ₽"),(30.38,"По сравнению"),(32.16,"с контекстом и таргетом"),(35.18,"геосервисы — лучший"),(36.54,"показатель")]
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
table{width:100%;margin-top:14px;border-collapse:collapse;font-variant-numeric:tabular-nums}
th{font-size:24px;color:#888;font-weight:700;text-align:right;padding:4px 0}
th:first-child,td:first-child{text-align:left}
td{font-size:38px;font-weight:800;color:var(--ink);text-align:right;height:78px;border-top:2px solid #eee;white-space:nowrap}
td small{display:block;font-size:22px;color:#888;font-weight:700}
td.pr{color:var(--ok)}
tr.r td{opacity:0} .v{opacity:0}
tr.hl td{background:#FFF6DD}
#pay{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:var(--ok);color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>Суровый Питерский форум</b></div>
 <div id="h">Сколько стоит<br><span>заявка с карт</span></div>
 <div class="card" id="cd1"><div class="t">Кейсы наших клиентов</div><div class="s">в среднем за месяц · данные со слайда выступления</div>
  <table><tr><th></th><th>заявок в месяц</th><th>цена заявки</th></tr><tr class="r" id="r1"><td>Автосервис<small>Land Rover, Москва</small></td><td><span class="v" id="r1n">98</span></td><td class="pr"><span class="v" id="r1p">387 ₽</span></td></tr><tr class="r" id="r2"><td>МРТ-центр<small>&nbsp;</small></td><td><span class="v" id="r2n">747</span></td><td class="pr"><span class="v" id="r2p">129 ₽</span></td></tr><tr class="r" id="r3"><td>Тайский массаж<small>салон</small></td><td><span class="v" id="r3n">343</span></td><td class="pr"><span class="v" id="r3p">148 ₽</span></td></tr><tr class="r" id="r4"><td>Фитнес-клуб<small>премиальный</small></td><td><span class="v" id="r4n">90</span></td><td class="pr"><span class="v" id="r4p">770 ₽</span></td></tr></table>
 </div>
 <div id="pay"><div>ГЕОСЕРВИСЫ — ЛУЧШИЙ ПОКАЗАТЕЛЬ</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
tl.fromTo("#cd1",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},0.30);
const R={r1:[3.18,6.0,3.82],r2:[10.00,10.66,16.66],r3:[18.98,20.86,24.06],r4:[25.68,28.20,29.32]};
for(const k in R){const [a,n,p]=R[k];
 tl.fromTo("#"+k+" td",{opacity:0,x:-30},{opacity:1,x:0,duration:.25,ease:"power2.out"},a);
 tl.fromTo("#"+k+"n",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},n);
 tl.fromTo("#"+k+"p",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:.25,ease:"back.out(2)"},p);}
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},35.38);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
