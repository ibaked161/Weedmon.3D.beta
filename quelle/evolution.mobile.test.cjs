'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(7500);
  const errors=[];p.on('pageerror',err=>errors.push(err));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.addInitScript(()=>{Math.random=()=>0});
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  await p.goto('https://beta.test/');
  await tap('.creator .main');
  // Simulate the last beta's seven-entry guide just before level nine.
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));
   Object.assign(s.team[0],{level:8,xp:91,hp:66});
   s.reserve=[{id:'honigwirr',level:13,xp:15,hp:60}];
   s.guide.honigwirr={fought:5,caught:1,defeated:2};
   for(const id of Adventure.ids.slice(7))delete s.guide[id];
   localStorage.setItem(Adventure.key,JSON.stringify(s));
  });
  await p.reload();await p.waitForFunction(()=>wild[1].hit);
  const [x,y]=await p.evaluate(()=>wild[1].hit);
  await p.touchscreen.tap(x,y);await tap('#challenge');
  await tap('.grid .main');if((await state()).battle)await tap('.grid .main');
  await p.waitForSelector('.evolveButton');
  assert.match(await p.innerText('#content'),/Level 9/);
  await tap('.evolveButton');await tap('button:text("Später")');
  assert.equal((await state()).team[0].id,'leafenn');
  await tap('button:text("Laubfenn entwickeln")');await tap('#confirmEvo');
  assert.deepEqual((await state()).team[0],{id:'hainfenn',level:9,hp:73,xp:19});
  await p.waitForFunction(()=>document.getElementById('evoNext')?.textContent==='Zum Team');
  assert.match(await p.innerText('#content'),/Hainsturm/);
  await p.reload();await p.waitForFunction(()=>fox.hit);
  assert.equal(await p.evaluate(()=>partnerKind),7);
  const [fx,fy]=await p.evaluate(()=>fox.hit);
  await p.touchscreen.tap(fx,fy);
  assert.equal(await p.innerText('#monName'),'Hainfenn');await tap('#close');
  await tap('#phone');await tap('#app-guide');await tap('[data-species="hainfenn"]');
  assert.match(await p.innerText('#content'),/1× entwickelt/);await tap('#leave');
  const before=await state();
  assert.equal(await p.locator('#browse').count(),0);
  await tap('#phone');await tap('#app-guide');await tap('[data-species="hainfenn"]');await tap('#watchEvo');
  await tap('#evoNext');assert.equal(await p.innerText('#heading'),'Hainfenn');
  await tap('#evoNext');assert.match(await p.innerText('#content'),/1× entwickelt/);await tap('#leave');assert.deepEqual(await state(),before);
  await p.emulateMedia({reducedMotion:'reduce'});await p.setViewportSize({width:320,height:568});
  await p.reload();await p.waitForSelector('#load.hide');
  await tap('#team');await tap('.evolveButton');await tap('#confirmEvo');
  assert.equal(await p.innerText('#heading'),'Honigfürstin ist da!');
  await p.reload();await p.waitForSelector('#load.hide');
  const s=await state();
  assert.equal(s.reserve[0].id,'honigfuerstin');assert.equal(s.guide.honigwirr.fought,5);
  assert.equal(s.guide.honigfuerstin.evolved,1);assert.equal(s.guide.hainfenn.evolved,1);
  assert.deepEqual(errors,[]);
  console.log('Touch evolution after battle, deferred choice, preview, companion, guide, reserve and reduced motion OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
