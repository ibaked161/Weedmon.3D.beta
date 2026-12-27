'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(14000);const errors=[];p.on('pageerror',e=>errors.push(e));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.goto('https://beta.test/');await p.tap('.creator .main');await p.waitForSelector('#load.hide');
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));
   s.team[0].hp=25;s.team.push({id:'hainfenn',hp:73,xp:0,level:9});s.super=1;s.superpotion=1;
   Adventure.start(s,1,1,1,4);
   addEventListener('pagehide',()=>localStorage.setItem(Adventure.key,JSON.stringify(s)));
  });
  await p.reload();await p.waitForSelector('#log');
  for(const [width,height] of [[320,568],[667,375],[390,844]]){
   await p.setViewportSize({width,height});
   assert(await p.locator('#play').evaluate(e=>e.scrollHeight<=e.clientHeight+1&&e.scrollWidth<=e.clientWidth));
  }
  await p.tap('.audio-toggle');assert.equal(await p.getAttribute('.audio-toggle','aria-pressed'),'true');
  // Advance only the battle view clock, independent of CPU speed.
  await p.evaluate(()=>{
   Math.random=()=>0;
   window.drawTest=gameplay.animate;gameplay.animate=()=>{};
   document.querySelector('.grid .main').click();window.t0=performance.now();
  });
  const move=ms=>p.evaluate(ms=>window.drawTest(window.t0+ms),ms);
  const mid=await state();
  assert(mid.battle.enemy.hp<48&&mid.team[0].hp<25);
  assert.match(await p.innerText('.enemy'),/48 \/ 48/);
  assert.equal(await p.locator('.grid button:enabled').count(),0);
  await move(700);
  assert.match(await p.innerText('#log'),/effektiv/);
  assert.match(await p.innerText('.ally'),/25 \/ 41/);
  await move(1020);assert.match(await p.innerText('#log'),/Wasserschlag/);
  await p.tap('.arena');assert.deepEqual(await state(),mid);
  await p.tap('.potions');const healed=await state();
  assert.equal(healed.potions,mid.potions-1);assert(healed.team[0].hp>mid.team[0].hp);
  await p.keyboard.press('Escape');assert.deepEqual(await state(),healed);
  await p.tap('.switch');await p.tap('button:text("Einsetzen")');
  const swapped=await state();assert.equal(swapped.team[0].id,'hainfenn');
  assert(swapped.team[0].hp<73);assert.deepEqual(swapped.team[1],healed.team[0]);
  await p.reload();await p.waitForSelector('#log');assert.deepEqual(await state(),swapped);
  assert.equal(await p.getAttribute('.audio-toggle','aria-pressed'),'true');
  await p.evaluate(()=>{Math.random=()=>.999});
  await p.tap('.stones');await p.tap('.skip');assert.equal((await state()).battle.fails,1);
  await p.emulateMedia({reducedMotion:'reduce'});await p.reload();await p.waitForSelector('#log');
  await p.evaluate(()=>{Math.random=()=>0});await p.tap('.stones');await p.waitForSelector('#leave:visible');
  assert.match(await p.innerText('#heading'),/gefangen/);assert.equal((await state()).team.length,3);
  assert.deepEqual(errors,[]);console.log('Wild fight timing, mobile layouts, skip, sound toggle, heal, swap, reload, breakout and catch OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
