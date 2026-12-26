'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(12000);
  const errors=[];p.on('pageerror',err=>{errors.push(err);console.error(err)});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  const snap=async n=>{if(process.env.PREVIEW_DIR){await p.waitForTimeout(360);await p.screenshot({path:process.env.PREVIEW_DIR+'/'+n+'.jpg',quality:92})}};
  const advance=()=>p.evaluate(()=>{
   for(let i=0;i<5000;i++){
    move(.05);
    if(i%75===0)draw(i/20);
    if(!next&&!route.length&&!rooms.moving)break;
   }
   for(let j=0;j<20;j++)move(.05);
   draw(6);
   if(land.count>40)throw Error('Patch cache overflow');
  });
  const locate=async(x,y)=>p.evaluate(([x,y])=>{
   if(!MW.walk(x,y))throw Error('Blocked point '+[x,y]);
   hero.x=follow.x=x+.5;hero.y=y+.5;follow.y=hero.y-.96;
   fox.x=hero.x-1;fox.y=hero.y;trail=[{x:fox.x,y:fox.y}];move(.05);draw(1);gameplay.save();
  },[x,y]);
  const reload=async()=>{await p.reload();await p.waitForSelector('#load.hide')};
  await p.goto('https://beta.test/');
  await tap('.creator .main');
  const touch=async type=>{
   const coords=await p.evaluate(type=>{
    const d=land.objects.find(d=>d.c.secret&&d.c.object===type&&Math.hypot(d.x-hero.x,d.y-hero.y)<4);
    if(!d)throw Error('Missing '+type);
    return [X+d.x*S,Y+(d.y*sy-.2)*S];
   },type);
   await p.touchscreen.tap(...coords);await advance();
  };
  await tap('#phone');await snap('phone');await tap('#app-treasure');await snap('hunt');
  await tap('[data-secret="s1,4"]');await snap('route');await tap('#travel');await advance();
  await snap('bush');await touch('obst');
  assert.match(await p.innerText('#content'),/ab Lv. 12/);
  assert.equal(await p.locator('#clearField').count(),0);
  await tap('#leave');
  // Simulate an existing beta save from before field skills and treasure items.
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));
   delete s.cleared;delete s.revive;delete s.freundkeks;
   s.team[0].level=12;s.team.push({id:'blubbi',level:4,hp:0,xp:0},{id:'mooskrabb',level:14,hp:44,xp:2},{id:'glutdrak',level:12,hp:40,xp:1});
   localStorage.setItem(Adventure.key,JSON.stringify(s));
  });
  const scene=async()=>{await reload();await p.waitForFunction(()=>land.objects.some(d=>d.c.secret))};
  await scene();await touch('obst');await snap('clear');await tap('#clearField');
  await p.waitForFunction(()=>!land.objects.some(d=>d.c.obst));await snap('effect');
  assert.deepEqual((await state()).cleared,['s1,4']);
  await scene();await snap('cleared');await touch('chest');await snap('prize');assert.match(await p.innerText('.lootGrid'),/3|Fangsteine/);
  const after=await state();
  assert.equal(after.gold,431);assert.equal(after.stones,13);
  assert.equal(after.revive,2);
  assert.equal(after.freundkeks,1);assert.deepEqual(after.treasure,['sec:s1,4']);
  await tap('button:text("Tasche öffnen")');await snap('bag');
  await tap('[data-item="revive"]');await tap('button.dose:enabled');assert.equal((await state()).team[1].hp,24);
  await tap('[data-item="freundkeks"]');await tap('button.dose:enabled >> nth=0');
  assert.equal((await state()).team[0].friend,40);await tap('#leave');
  await scene();await touch('chest');assert.equal((await state()).gold,431);await snap('empty');
  await p.setViewportSize({width:320,height:568});
  for(const [x,y,kind] of [[-17,21,'smash'],[247,174,'burn']]){
   const spot=await p.evaluate(([x,y])=>MW.path(111,126,x,y,'walk',18000,1.32).at(-1),[x,y]);
   await locate(spot.x,spot.y);await snap(kind);await touch('obst');await tap('#clearField');await advance();
   await touch('chest');await p.waitForSelector('.lootGrid');await snap(kind+'loot');await tap('#leave');
  }
  assert.equal((await state()).treasure.length,3);assert.equal((await state()).gold,1398);
  assert.deepEqual(errors,[]);
  console.log('Touch treasure hunt, level gate, all 3 skills, old save, reload, rewards, bag and double claim OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
