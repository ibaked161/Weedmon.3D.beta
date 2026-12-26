'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.goto('https://beta.test/');await p.tap('.creator .main');await p.waitForSelector('#load.hide');
  // Count every route request, whether or not the target would be walkable.
  await p.evaluate(()=>{window.calls=0;const old=go;go=(...a)=>{calls++;return old(...a)}});
  const tap=async(x,y)=>{const n=await p.evaluate(()=>calls);await p.touchscreen.tap(x,y);return await p.evaluate(()=>calls)-n};
  const bar=await p.locator('.toolbar:visible').boundingBox();
  for(const [x,y] of [[195,840],[8,840],[8,bar.y+20],[383,bar.y+20]])assert.equal(await tap(x,y),0,x+','+y);
  assert.equal(await tap(195,520),1);
  await p.tap('#walk');assert(await p.evaluate(()=>calls)>1||await p.evaluate(()=>!tour));
  console.log('No walk from the bottom strip, taps above it and the bar itself still work OK');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
