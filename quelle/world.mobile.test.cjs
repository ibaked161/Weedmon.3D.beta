'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(7500);
  const errors=[];p.on('pageerror',err=>{errors.push(err);console.error(err)});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  const snap=async n=>{if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/'+n+'.jpg',quality:92})};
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
  await tap('#phone');await tap('#app-map');await snap('localMap');await tap('#worldMap');
  await tap('button:text("Bärenburg")');await snap('region');
  await tap('#travel');
  assert(await p.evaluate(()=>route.some(d=>d.x===141.5)));
  await p.evaluate(()=>{for(let i=0;i<370;i++)move(.05);draw(1)});
  await p.evaluate(()=>go(Math.floor(hero.x),Math.floor(hero.y)));await reload();
  assert((await state()).position[0]>152);
  await tap('#resume');await advance();
  assert.deepEqual((await state()).position,[297,109]);await snap('there');
  assert.match(await p.innerText('#place'),/Bärenburg/);
  await tap('#phone');await tap('#app-map');await snap('detail');
  await tap('.atlasStops button:text("Laden")');await tap('#travel');await advance();
  await p.waitForFunction(()=>rooms.active);await reload();await p.waitForFunction(()=>rooms.active);
  await tap('#interact');await advance();await tap('button:text("12 Taler")');
  assert.equal((await state()).stones,11);
  await tap('#leave');await tap('#exitHouse');await advance();
  assert.deepEqual((await state()).position,[302,106]);
  await tap('#phone');await tap('#app-map');await tap('button:text("Silberbrück")');await tap('#travel');await advance();
  await reload();assert.deepEqual((await state()).position,[88,-18]);
  assert.equal(await p.evaluate(()=>hero.y),-17.5);
  await tap('#phone');await tap('#app-map');await tap('.atlasStops button:text("Sonnenruh")');await tap('#travel');await advance();
  assert.deepEqual((await state()).position,[111,126]);
  console.log('Crossing, route pause, reload, Bärenburg, shop, negative coordinates, return OK');
  await locate(197,127);
  const encounter=await p.evaluate(()=>land.mons.find(m=>m.hit&&m.hit[0]>40&&m.hit[0]<350&&m.hit[1]>150&&m.hit[1]<650));
  await p.touchscreen.tap(...encounter.hit.slice(0,2));await tap('#challenge');await reload();
  assert.equal((await state()).battle.slot,encounter.slot);
  await tap('button:text("Fliehen")');
  if(await p.isVisible('#leave'))await tap('#leave');
  const portal=async what=>{
   const hit=await p.evaluate(what=>{
    const d=land.objects.find(d=>d.c.object===what&&Math.abs(d.x-hero.x)<4&&Math.abs(d.y-hero.y)<5);
    if(!d)throw Error('Portal missing '+what);
    return [X+d.x*S,Y+(d.y*sy-.39)*S];
   },what);
   await p.touchscreen.tap(...hit);await advance();
  };
  await locate(-373,-154);await snap('cave');await portal('cave');
  assert(await p.evaluate(()=>MW.isCave(hero.x,hero.y)));
  await reload();await snap('insideCave');
  const floor=()=>p.evaluate(()=>MW.caveFromPoint(Math.floor(hero.x),Math.floor(hero.y)).L);
  const walkTo=async label=>{await tap('#phone');await tap('#app-map');await tap('.atlasStops button:text("'+label+'")');await tap('#travel');await advance()};
  for(let i=1;i<=2;i++){await walkTo('Treppe nach unten');await portal('down');assert.equal(await floor(),i)}
  await walkTo('Schatz');const gold=(await state()).gold;await portal('chest');await portal('chest');
  assert.equal((await state()).gold,gold+35);
  for(let i=1;i>=0;i--){await walkTo('Treppe nach oben');await portal('up');assert.equal(await floor(),i)}
  await walkTo('Ausgang');await portal('exit');
  assert.deepEqual((await state()).position,[-373,-154]);
  await p.setViewportSize({width:844,height:390});
  const locations=[[-262,-238],[-210,-139],[193,-568],[-600,-700],[-288,-95],[310,-29],[-236,-150],[193,-524],[141,-469],[557,-700]];
  for(const [i,[x,y]] of locations.entries()){
   await locate(x,y);
   assert(await p.evaluate(i=>{
    const {x,y}=hero;
    const g=document.getElementById('terrain').getContext('2d');
    const data=g.getImageData(0,0,g.canvas.width,g.canvas.height).data;
    for(let n=0;n<data.length;n+=200)if(!(data[n]+data[n+1]+data[n+2]))return false;
    return MW.cell(Math.floor(x),Math.floor(y)).biome===MW.BIOMES[i]&&land.count<=40;
   },i),'Biome '+i);
   await snap('biome'+i);
  }
  console.log('Ten biomes rendered in landscape mode with bounded ground cache');
  assert.deepEqual(errors,[]);
  console.log('Wild encounter, battle reload, cave entry, three floors, one-time loot and exit OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
