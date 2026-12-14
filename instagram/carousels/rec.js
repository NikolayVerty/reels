const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [,,html,out,slides,dur]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+html);await p.waitForTimeout(2500);
const secs=await p.$$('section.s');const fps=30;
for(const n of slides.split(',').map(Number)){const sec=secs[n-1];const dir=`/tmp/claude-0/s/321379807627/scratchpad/fr${n}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 for(let f=0;f<dur*fps;f++){await sec.evaluate((el,t)=>window.setT(el,t),f/fps);await sec.screenshot({path:`${dir}/${String(f).padStart(4,'0')}.png`});}
 execSync(`ffmpeg -y -loglevel error -framerate ${fps} -i ${dir}/%04d.png -f lavfi -t ${dur} -i anullsrc=r=44100:cl=stereo -shortest -c:v libx264 -pix_fmt yuv420p -crf 18 -c:a aac ${out}/${String(n).padStart(2,'0')}.mp4`);
 console.log('done',n);}
await b.close();})();
