import { chromium } from 'playwright';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
const out=path.join(here,'output');
fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const browser=await chromium.launch({headless:true,args:['--no-sandbox','--disable-dev-shm-usage']});
const page=await browser.newPage({viewport:{width:720,height:1280},deviceScaleFactor:1});
await page.goto('file://'+path.join(here,'renderer.html'));
const duration=await page.evaluate(()=>window.duration);
const fps=30,total=Math.round(duration*fps);
for(let i=0;i<total;i++){
 await page.evaluate(t=>window.renderFrame(t),i/fps);
 await page.screenshot({path:path.join(out,`frame-${String(i).padStart(5,'0')}.png`)});
}
await browser.close();
const ff=spawnSync('ffmpeg',['-y','-framerate',String(fps),'-i',path.join(out,'frame-%05d.png'),'-i',path.join(here,'narration.mp3'),'-vf','scale=720:1280:flags=lanczos,format=yuv420p','-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','160k','-af','apad','-shortest','-movflags','+faststart',path.join(out,'koi-anime2d-test.mp4')],{stdio:'inherit'});
if(ff.status!==0)process.exit(ff.status||1);
console.log('Created',path.join(out,'koi-anime2d-test.mp4'));
