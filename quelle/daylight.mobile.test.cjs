'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:395,height:858},deviceScaleFactor:2,hasTouch:true,isMobile:true});
  p.setDefaultTimeout(14000);const errors=[];p.on('pageerror',e=>errors.push(e));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.goto('https://beta.test/');await p.tap('.creator .main');await p.waitForSelector('#load.hide');
  for(const id of ['day','night','tune','panel'])assert.equal(await p.locator('#'+id).count(),0);
  assert.deepEqual(await p.evaluate(()=>[12,17.9,19.5,22,2,5.5,7].map(h=>darkness(h))),[0,0,.5,1,1,.5,0]);
  // The light follows the clock without any button.
  await p.evaluate(()=>{window.hour=12;gameHour=()=>hour});
  const reach=async(h,n)=>{await p.evaluate(h=>{hour=h},h);await p.waitForFunction(n=>Math.abs(night-n)<.02,n);if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/light-'+h+'.png'})};
  await reach(12,0);await reach(19.5,.5);await reach(23,1);await reach(9,0);
  // Graphics live in the phone settings and survive a restart.
  await p.tap('#phone');await p.tap('#app-settings');assert.equal(await p.getAttribute('[data-mode="1"]','aria-pressed'),'true');
  await p.tap('[data-mode="0"]');assert.equal(await p.getAttribute('[data-mode="0"]','aria-pressed'),'true');
  if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/light-settings.png'});
  await p.reload();await p.waitForSelector('#load.hide');assert.equal(await p.evaluate(()=>mode),0);
  await p.tap('#phone');await p.tap('#app-settings');await p.tap('[data-mode="2"]');assert.equal(await p.evaluate(()=>mode),2);
  // Zoom is adjusted there as well, stops at its limits and is kept.
  await p.tap('#zoomIn');assert.equal(await p.textContent('.quality output'),'125 %');
  for(let i=0;i<4;i++)if(await p.isEnabled('#zoomIn'))await p.tap('#zoomIn');
  assert(await p.isDisabled('#zoomIn'));await p.tap('#zoomOut');
  if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/light-settings.png'});
  const kept=await p.evaluate(()=>goalZoom);await p.reload();await p.waitForSelector('#load.hide');
  assert.equal(await p.evaluate(()=>zoom),kept);
  await p.tap('#phone');await p.tap('#app-map');await p.tap('.destinations button:text("Silberflussbrücke")');await p.tap('#travel');
  await p.waitForSelector('#trip');await p.waitForTimeout(900);if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/light-trip.png'});
  await p.tap('#clearTrip');assert.equal(await p.evaluate(()=>tour),false);
  assert.deepEqual(errors,[]);console.log('Automatic day and night, tidy screen and stored graphics mode OK');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
