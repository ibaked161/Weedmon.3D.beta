'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(9200);
  const errors=[];p.on('pageerror',err=>{errors.push(err);console.error(err)});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.addInitScript(()=>{Math.random=()=>0});
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  const snap=async n=>{if(process.env.PREVIEW_DIR){await p.waitForTimeout(330);await p.screenshot({path:process.env.PREVIEW_DIR+'/travel'+n+'.jpg',quality:94})}};
  const reload=async()=>{await p.reload();await p.waitForSelector('#load.hide');await p.waitForFunction(()=>!!gameplay&&!!S)};
  const advance=async (x,y)=>{
   assert(await p.evaluate(([x,y])=>{
    if(!go(x,y))return false;
    for(let i=0;i<3200&&(next||route.length);i++)move(.05);
    for(let i=0;i<35;i++)move(.05);draw(1);return true;
   },[x,y]));
   assert.deepEqual((await state()).position,[x,y]);
  };
  const frame=async (page,speed)=>{
   await p.waitForFunction(n=>new URL(gameplay.travel.frame(1)?.sheet.src||'/',location.href).pathname==='/mount'+n+'.webp',page);
   assert.equal(await p.evaluate(()=>gameplay.travel.speed()),speed);
  };
  const encounter=async expr=>{
   const hit=await p.evaluate(expr);
   await p.touchscreen.tap(hit[0],hit[1]);await tap('#challenge');await tap('button:text("Fangstein")');await tap('#leave');
  };
  await p.goto('https://beta.test/');await tap('.creator .main');
  await p.waitForFunction(()=>wild[0].hit);await encounter('wild[0].hit');
  await tap('#team');await tap('#riders');await snap('menu');
  assert(await p.isDisabled('[data-ride="fly-glutdrak"]'));
  await tap('[data-ride="land-glutdrak"]');await frame(1,1.8);await snap('ride');
  await reload();await frame(1,1.8);
  const start=await state();
  assert.equal(start.guide.glutdrak.caught,1);assert.equal(start.guide.glutling.caught,0);
  await advance(101,143);await snap('wild');
  await encounter('land.mons.find(m=>m.homeX===101.5&&m.homeY===143.5).hit');
  assert.equal((await state()).team.at(-1).id,'sturmfalke');
  await tap('#phone');await tap('#app-guide');await tap('[data-species="sturmfalke"]');
  assert.match(await p.innerText('#content'),/Bergland/);await snap('guide');await tap('#leave');
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));
   for(const id of ['blubbon','gletscherrobbe','mx0975'])s.team.push({id,hp:50,xp:0,level:15});
   s.badges=[[1,-1],[4,1],[5,1],[5,0]].map(([x,y])=>Adventure.arenaFor(MW.settlement(x,y),MW.hash));s.look=3;
   localStorage.setItem(Adventure.key,JSON.stringify(s));
  });
  await reload();await advance(135,120);await advance(139,120);await frame(3,1.4);await snap('water');
  await reload();await frame(3,1.4);assert.deepEqual((await state()).position,[139,120]);
  await tap('#team');await tap('#riders');await tap('[data-ride="swim-gletscherrobbe"]');await frame(4,1.4);
  await advance(143,120);await frame(1,1.8);
  await tap('#team');await tap('#riders');await tap('[data-ride="land-mx0975"]');await frame(2,1.8);
  await tap('#team');await tap('#riders');await tap('[data-ride="fly-glutdrak"]');await frame(6,2.4);
  await advance(135,123);await reload();await frame(6,2.4);await snap('wings');
  await tap('#team');await tap('#riders');await tap('#dismount');assert.match(await p.innerText('#content'),/zum Landen/);
  await tap('[data-ride="fly-sturmfalke"]');await frame(5,2.4);await snap('falcon');
  await advance(137,123);await tap('#team');await tap('#riders');await tap('#dismount');assert.equal((await state()).ride,null);
  // The paw rides at once: first Mon of the team, then flight, then back on foot.
  const lead=async id=>{
   await p.evaluate(id=>{
    const s=JSON.parse(localStorage.getItem(Adventure.key)),i=s.team.findIndex(m=>m.id===id);
    s.team.unshift(...s.team.splice(i,1));const raw=JSON.stringify(s);
    addEventListener('pagehide',()=>localStorage.setItem(Adventure.key,raw));
   },id);
   await reload();
  };
  const open=()=>p.evaluate(()=>document.querySelector('#play').open);
  await lead('mx0975');await tap('#mount');assert.equal(await open(),false);await frame(2,1.8);
  await tap('#mount');assert.equal((await state()).ride,'fly');
  await advance(135,123);await tap('#mount');assert.equal((await state()).ride,'fly');
  assert.match(await p.innerText('#tip'),/nicht landen/);
  await advance(137,123);await tap('#mount');assert.equal((await state()).ride,null);
  await lead('glutdrak');await tap('#mount');await frame(1,1.8);await tap('#mount');await frame(6,2.4);await tap('#mount');
  // A first Mon that cannot carry anyone leaves the ride to the next one.
  await lead('leafenn');await tap('#mount');assert.equal((await state()).ride,'land');await tap('#mount');await tap('#mount');
  assert.equal((await state()).ride,null);
  await advance(140,123);
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));s.team=s.team.slice(0,3);
   localStorage.setItem(Adventure.key,JSON.stringify(s));
  });
  await reload();assert.deepEqual((await state()).position,[137,123]);
  assert.deepEqual(errors,[]);
  console.log('Touch capture, rider unlocks, river crossing, safe landing, four badges, restored flight and return to shore OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
