// Анимация + бесшовный повтор: сборка (как в живой версии) → держим паузу под чтение (~3 слова/с, 4–12 с; блик, пульс) → разборка в обратном порядке 0,8 с → снова сборка.
// Последний кадр переходит в первый (пустой слайд) без рывка. node rec_cycle.js <anim.html> <outdir> <слайды> <framesdir>
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [,,html,out,slides,fr]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+html);await p.waitForTimeout(2500);const secs=await p.$$('section.s');const fps=30,R=0.8;fs.mkdirSync(out,{recursive:true});
for(const n of slides.split(',').map(Number)){const sec=secs[n-1];const B=await sec.evaluate(el=>window.buildEnd(el));
 // пауза под чтение: ~3 слова в секунду, от 4 до 12 с (без шапки и подвала)
 const words=await sec.evaluate(el=>{const c=el.cloneNode(true);c.querySelectorAll('.top,.foot').forEach(x=>x.remove());return c.innerText.split(/\s+/).filter(w=>/[A-Za-zА-Яа-яЁё0-9]/.test(w)).length;});
 const HOLD=Math.min(12,Math.max(4,words/3));
 const T=Math.round((B+HOLD+R)*fps)/fps;const dir=`${fr}/cyc${n}`;fs.mkdirSync(dir,{recursive:true});
 for(let f=0;f<Math.round(T*fps);f++){await sec.evaluate((el,[t,T,B,R])=>window.setCycle(el,t,T,B,R),[f/fps,T,B,R]);await sec.screenshot({path:`${dir}/${String(f).padStart(4,'0')}.png`});}
 execSync(`ffmpeg -y -loglevel error -framerate ${fps} -i ${dir}/%04d.png -f lavfi -t ${T} -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -g ${fps} -movflags +faststart -c:a aac ${out}/${String(n).padStart(2,'0')}.mp4`);
 console.log('cycle',n,'слов',words,'пауза',HOLD.toFixed(1),'T=',T.toFixed(2));}
await b.close();})();
