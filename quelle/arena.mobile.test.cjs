'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(9500);
  const errors=[];p.on('pageerror',err=>{errors.push(err);console.error(err)});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  const snap=async n=>{if(process.env.PREVIEW_DIR){await p.waitForTimeout(330);await p.screenshot({path:process.env.PREVIEW_DIR+'/gym'+n+'.jpg',quality:94})}};
  const advance=()=>p.evaluate(()=>{
   for(let i=0;i<3200;i++){
    move(.05);if(!next&&!route.length&&!rooms.moving)break;
   }
   for(let i=0;i<30;i++)move(.05);draw(1);
  });
  const challenge=async()=>{
   await tap('#interact');await advance();await p.waitForSelector('#challengeGym');
  };
  await p.goto('https://beta.test/');
  await tap('.creator .main');
  // Simulate an existing beta player with a trained team but no badge field.
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));delete s.badges;
   s.team.push({id:'hainfenn',level:26,hp:158,xp:2});localStorage.setItem(Adventure.key,JSON.stringify(s));
  });
  await p.reload();await p.waitForSelector('#load.hide');
  await tap('#phone');await snap('phone');await tap('#app-medals');await snap('book');
  await tap('[data-arena="a4,1"]');await snap('route');await tap('#travel');await advance();
  await p.waitForFunction(()=>rooms.active);assert.equal((await state()).inside[0],6);
  await snap('room');await challenge();await snap('smilla');
  assert.match(await p.innerText('#content'),/Basaltiron/);
  await tap('#challengeGym');assert.doesNotMatch(await p.innerText('#content'),/Fangstein/);
  await tap('button:text("Wechseln")');await tap('button:text("Einsetzen")');
  await snap('battle');
  for(let i=0;i<8&&(await state()).battle?.round===0;i++)await tap('.controls .main');
  const current=(await state()).battle;assert.equal(current.round,1);
  await p.reload();await p.waitForSelector('.controls .main');
  assert.deepEqual((await state()).battle,current);
  await tap('button:text("Aufgeben")');await tap('button:text("Weiterkämpfen")');
  for(let i=0;i<16&&(await state()).battle;i++)await tap('.controls .main');
  assert.equal((await state()).badges.length,1);await p.waitForTimeout(650);await snap('prize');
  await tap('button:text("Meine Orden")');await snap('badges');
  assert.match(await p.innerText('#content'),/Stein-Orden/);
  await tap('#leave');await challenge();
  assert.equal(await p.innerText('#challengeGym'),'Rückkampf');
  await tap('#challengeGym');await tap('button:text("Aufgeben")');await tap('button:text("Ja, aufgeben")');
  await tap('#exitHouse');await advance();assert.equal((await state()).inside,null);
  await p.setViewportSize({width:320,height:568});
  await tap('#phone');await tap('#app-medals');await tap('[data-arena="a1,-1"]');
  await tap('#travel');await advance();await p.waitForFunction(()=>rooms.active);
  await challenge();assert.match(await p.innerText('#heading'),/Juna/);await snap('juna');
  await p.reload();await p.waitForFunction(()=>rooms.active);
  assert.equal((await state()).badges[0].key,'a4,1');
  assert.deepEqual(errors,[]);
  console.log('Orden, travel to both arenas, leader teams, switch, battle restore, prize and rematch OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
