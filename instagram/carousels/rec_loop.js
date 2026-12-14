// Бесшовная петля: слайд сразу в готовом виде + фоновое движение с периодом T (последний кадр плавно переходит в первый).
// node rec_loop.js <anim.html> <outdir> <slides,через,запятую> <T сек> <framesdir>
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [,,html,out,slides,T,fr]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+html);await p.waitForTimeout(2500);const secs=await p.$$('section.s');const fps=30;fs.mkdirSync(out,{recursive:true});
for(const n of slides.split(',').map(Number)){const dir=`${fr}/loop${n}`;fs.mkdirSync(dir,{recursive:true});
 for(let f=0;f<T*fps;f++){await secs[n-1].evaluate((el,[t,T])=>window.setLoop(el,t,T),[f/fps,+T]);await secs[n-1].screenshot({path:`${dir}/${String(f).padStart(4,'0')}.png`});}
 execSync(`ffmpeg -y -loglevel error -framerate ${fps} -i ${dir}/%04d.png -f lavfi -t ${T} -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -g ${fps} -movflags +faststart -c:a aac ${out}/${String(n).padStart(2,'0')}.mp4`);
 console.log('loop',n);}
await b.close();})();
