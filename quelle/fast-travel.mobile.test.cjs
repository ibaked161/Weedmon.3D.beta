'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(14000);
  const errors=[];p.on('pageerror',err=>{errors.push(err);console.error(err)});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  const snap=async n=>{if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/fast-'+n+'.jpg',quality:92})};
  const advance=()=>p.evaluate(()=>{
   for(let i=0;i<5000;i++){
    move(.05);
    if(!next&&!route.length&&!rooms.moving)break;
   }
   for(let j=0;j<20;j++)move(.05);
   draw(6);
   if(land.count>40)throw Error('Patch cache overflow');
  });
  const reload=async()=>{await p.reload();await p.waitForSelector('#load.hide')};
  await p.goto('https://beta.test/');
  await tap('.creator .main');
  const menu=async()=>{await tap('#phone');await tap('#app-fast')};
  const talk=async()=>{await tap('#interact');await advance();await p.waitForSelector('#fastTravel')};
  const walk=async key=>{
   await tap('[data-walk-healer="'+key+'"]');await tap('#travel');await advance();
   await p.waitForFunction(()=>rooms.active);assert.equal((await state()).inside[0],0);
  };
  await menu();assert.equal(await p.locator('[data-fly-to]').count(),0);
  await tap('#walkToHealer');await tap('#travel');await advance();await p.waitForFunction(()=>rooms.active);
  await talk();await snap('lina');await tap('#fastTravel');await snap('first');
  await walk('s4,1');await talk();await snap('mara');
  await tap('#fastTravel');await snap('list');
  assert.deepEqual((await state()).healers,['home','s4,1']);
  assert.equal(await p.locator('[data-fly-to]').count(),1);
  // Capture the switch in the same event as departure to avoid timer races.
  const atStart=await p.evaluate(()=>{
   document.querySelector('[data-fly-to="home"]').click();
   window.dispatchEvent(new KeyboardEvent('keydown',{key:'ArrowDown',cancelable:true}));
   return [gameplay.fast.active,$('warp').open,rooms.active,JSON.parse(localStorage.getItem(Adventure.key)).position,rooms.moving];
  });
  assert.deepEqual(atStart,[true,true,true,[291,106],false]);
  await p.waitForTimeout(140);await snap('transition');
  await p.waitForFunction(()=>!gameplay.fast.active);
  const a=await state();
  assert.deepEqual(a.position,[107,122]);assert.equal(a.inside,null);
  assert.equal(a.gold,30);assert.equal(a.waypoint,undefined);await snap('home');
  await reload();await p.waitForFunction(()=>S&&hero.x===107.5);
  await p.setViewportSize({width:320,height:568});
  await menu();await snap('tiny');
  await p.emulateMedia({reducedMotion:'reduce'});
  const instant=await p.evaluate(()=>{
   document.querySelector('[data-fly-to="s4,1"]').click();
   return [gameplay.fast.active,$('warp').open,hero.x,hero.y];
  });
  assert.deepEqual(instant,[false,false,291.5,106.5]);
  await p.emulateMedia({reducedMotion:'no-preference'});
  await reload();assert.deepEqual((await state()).position,[291,106]);
  // Visit an outdoor healer with an old save and an interrupted route.
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));
   delete s.healers;s.waypoint=[111,126];s.name='Alt';s.gold=579;
   localStorage.setItem(Adventure.key,JSON.stringify(s));
  });
  await reload();await p.waitForFunction(()=>land.people.some(m=>m.local.role==='healer'&&m.hit));
  const xy=await p.evaluate(()=>land.people.find(m=>m.local.role==='healer').hit.slice(0,2));
  await p.touchscreen.tap(...xy);await tap('#fastTravel');
  assert.deepEqual((await state()).healers,['home','s4,1']);
  await p.evaluate(()=>{
   document.querySelector('[data-fly-to="home"]').click();
   window.dispatchEvent(new Event('pagehide'));
  });
  const end=await state();
  assert.deepEqual(end.position,[107,122]);assert.equal(end.gold,579);assert.equal(end.name,'Alt');
  assert.equal(end.waypoint,undefined);assert(await p.isHidden('#warp'));
  await reload();assert.deepEqual((await state()).position,[107,122]);
  assert.deepEqual(errors,[]);
  console.log('Lina, first unlock, Mara, return, door shortcut, save, interrupted trip and reduced motion OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
