# index.html: Ошибка №2 на картах — реклама на неподготовленную карточку (выступление, блок «10 ошибок»).
import os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR=45.60
caps=[(0.05,"Ошибка №2 —"),(0.90,"реклама на неготовую карточку"),(3.60,"Очень частая ошибка"),(6.00,"Плохой рейтинг,"),(6.92,"неактуальная информация"),(9.34,"а реклама — на полный бюджет"),
(13.16,"Люди заходят — и уходят"),(15.82,"Высокий процент отказов"),(17.18,"Яндекс пессимизирует"),(18.18,"Клиентов нет —"),(19.74,"бюджет слит,"),(21.22,"карточка ниже"),
(23.74,"Оплаченная реклама"),(25.68,"— это ещё не клиенты"),(26.82,"Сначала — порядок в карточке"),(28.80,"Реклама — только после"),(30.96,"полной упаковки:"),(32.08,"все разделы, прайс,"),(34.38,"хорошая репутация"),
(36.88,"Можно и с 4,8–4,9"),(40.00,"смотря какая ниша"),(41.32,"Бьюти — только 5,0,"),(43.50,"без единого косяка")]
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
.badge{display:inline-block;background:#E5484D;color:#fff;font-weight:800;font-size:30px;padding:6px 16px;border-radius:10px;margin-bottom:10px}
.st{display:flex;align-items:center;gap:20px;font-weight:800;font-size:40px;color:var(--ink);padding:13px 0;border-top:2px solid #eee;opacity:0}
.st b{flex:none;width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;color:#fff;background:#E5484D}
.st.ok b{background:var(--ok)}
.rows{margin-top:16px}
.chip{display:inline-block;margin-top:14px;background:#2F6BFF;color:#fff;font-weight:800;font-size:34px;padding:10px 20px;border-radius:14px;opacity:0}
.flow{display:flex;flex-direction:column;gap:12px;margin-top:18px}
.fs{display:flex;align-items:center;gap:18px;font-weight:800;font-size:38px;color:var(--ink);background:#F3F4F6;border-radius:16px;padding:12px 20px;opacity:0}
.fs i{font-style:normal;flex:none;width:48px;height:48px;border-radius:50%;background:var(--ink);color:var(--y);display:flex;align-items:center;justify-content:center;font-size:28px}
.fs.bad{background:#FDECEC;color:#8a2a2d} .fs.bad i{background:#E5484D;color:#fff}
.rt{display:flex;gap:20px;margin-top:18px}
.rb{flex:1;border-radius:18px;padding:16px 20px;opacity:0}
.rb .v{font-weight:800;font-size:64px;line-height:1} .rb .k{font-weight:700;font-size:26px;margin-top:6px}
#rg1{background:#E7F6EC;color:var(--ok)} #rg2{background:#FFF6DD;color:#8a6d00}
#pay,#pay2,#pay3{position:absolute;left:0;right:0;top:800px;display:flex;justify-content:center;opacity:0}
#pay div{background:#E5484D;color:#fff;font-weight:800;font-size:44px;padding:12px 26px;border:4px solid #fff;white-space:nowrap}
#pay2 div{background:var(--ink);color:var(--y);font-weight:800;font-size:44px;padding:12px 28px;border:4px solid var(--y);white-space:nowrap}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="DURX" data-width="1080" data-height="1920">
<video id="base" data-start="0" data-duration="DURX" data-track-index="0" src="assets/base.mp4" muted playsinline></video>
<audio id="voice" data-start="0" data-duration="DURX" data-track-index="1" src="assets/voice.wav" data-volume="1"></audio>
<div id="ov" class="clip" data-start="0" data-duration="DURX" data-track-index="2">
 <div id="lbl">Моё выступление · <b>10 ошибок на картах</b></div>
 <div id="h">Ошибка №2:<br><span>реклама на пустую карточку</span></div>
 <div class="card" id="cd1"><div class="badge">ОШИБКА №2</div><div class="t">Реклама на неготовую карточку</div>
  <div class="rows"><div class="st" id="a1"><b>✕</b>Плохой рейтинг</div><div class="st" id="a2"><b>✕</b>Неактуальная информация</div></div>
  <div class="chip" id="a3">Реклама: полный бюджет</div></div>
 <div class="card" id="cd2"><div class="t">Что происходит</div>
  <div class="flow"><div class="fs" id="f1"><i>1</i>Люди заходят по рекламе</div><div class="fs bad" id="f2"><i>2</i>И уходят — много отказов</div>
  <div class="fs bad" id="f3"><i>3</i>Яндекс опускает карточку</div><div class="fs bad" id="f4"><i>4</i>Бюджет слит</div></div></div>
 <div class="card" id="cd3"><div class="t">Сначала — упаковка</div>
  <div class="rows"><div class="st ok" id="b1"><b>✓</b>Все разделы заполнены</div><div class="st ok" id="b2"><b>✓</b>Прайс</div><div class="st ok" id="b3"><b>✓</b>Хорошая репутация</div></div>
  <div class="rt"><div class="rb" id="rg1"><div class="v">4,8–4,9</div><div class="k">можно запускать — смотря какая ниша</div></div><div class="rb" id="rg2"><div class="v">5,0</div><div class="k">бьюти — без единого косяка</div></div></div></div>
 <div id="pay"><div>ПЛАТИШЬ, ЧТОБЫ ТЕБЯ ОПУСТИЛИ</div></div>
 <div id="pay2"><div>СНАЧАЛА КАРТОЧКА — ПОТОМ РЕКЛАМА</div></div>
 CHX
</div></div>
<script src="assets/gsap.min.js"></script><script>
window.__timelines=window.__timelines||{};
const tl=gsap.timeline({paused:true});
tl.fromTo("#lbl",{opacity:0,y:-20},{opacity:1,y:0,duration:.3,ease:"power2.out"},0.05);
tl.fromTo("#h",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:.35,ease:"expo.out",transformOrigin:"0 0"},0.05);
const card=(id,a,b)=>{tl.fromTo(id,{opacity:0,scale:.92},{opacity:1,scale:1,duration:.3,ease:"power3.out"},a);if(b)tl.to(id,{opacity:0,duration:.2},b);};
const pop=(id,t)=>tl.fromTo(id,{opacity:0,x:-30},{opacity:1,x:0,duration:.25,ease:"power2.out"},t);
card("#cd1",0.15,13.05); pop("#a1",6.00); pop("#a2",7.18);
tl.fromTo("#a3",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},11.16);
card("#cd2",13.10,28.70); pop("#f1",13.66); pop("#f2",16.46); pop("#f3",17.48); pop("#f4",20.46);
tl.fromTo("#pay",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},21.22);
tl.set("#pay",{opacity:0},23.65);
card("#cd3",28.80,null);
tl.fromTo("#pay2",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},26.82);
tl.set("#pay2",{opacity:0},30.90);
pop("#b1",30.96); pop("#b2",33.88); pop("#b3",34.38);
tl.fromTo("#rg1",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},38.90);
tl.fromTo("#rg2",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},41.56);
JSX
window.__timelines["main"]=tl;
</script></body></html>'''
html=html.replace('DURX',str(DUR)).replace('CHX',''.join(CH)).replace('JSX',chr(10).join(JS))
open(os.path.join(P,'index.html'),'w',encoding='utf-8').write(html)
