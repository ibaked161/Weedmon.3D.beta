const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(5000);
  const errors=[];p.on('pageerror',err=>errors.push(err));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const advance=()=>p.evaluate(()=>{for(let i=0;i<200;i++)move(.05);draw(1)});
  await p.goto('https://beta.test/');
  await p.tap('button:text("Trainerin")');await p.tap('button:text("Nachtblau")');
  await p.fill('#heroName','Lilli');await p.tap('.creator .main');
  assert.equal((await state()).look,3);
  assert.equal(await p.evaluate(()=>look),3);
  await p.reload();await p.waitForFunction(()=>S&&look===3);
  const enter=async i=>{
   // Approach from a nearby walkable tile. Exercise the real house tap, outdoor
   // pathfinder, door arrival, room loading and return to the same threshold.
   const [x,y]=await p.evaluate(i=>{
    const d=MW.houses[i].door;
    let v=d.y+2;while(!MW.walk(d.x,v))v--;
    hero.x=follow.x=d.x+.5;hero.y=v+.5;follow.y=hero.y-.96;
    fox.x=hero.x-1;fox.y=hero.y;trail=[{x:fox.x,y:fox.y}];draw(1);
    return [X+(d.x+.5)*S,Y+(d.y*sy-.83)*S];
   },i);
   await p.touchscreen.tap(x,y);
   await advance();await p.waitForFunction(()=>rooms.active);
   assert.deepEqual((await state()).inside,[i,4,6]);
   if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/inside'+i+'.png'});
  };
  const exit=async()=>{
   await p.tap('#exitHouse');await advance();await p.waitForFunction(()=>!rooms.active);
   assert.equal((await state()).inside,null);
  };
  for(let i=0;i<6;i++){
   await enter(i);
   await p.touchscreen.tap(156,Math.round(227+(2.69+5.5*.77)*39));await advance();
   assert.deepEqual((await state()).inside,[i,3,5]);
   if(!i){await p.reload();await p.waitForFunction(()=>rooms.active);assert.deepEqual((await state()).inside,[0,3,5])}
   await p.tap('#interact');await advance();await p.waitForSelector('#play[open]');
   assert.equal(await p.textContent('#heading'),['Heilerin Lina','Händlerin Mira','Fundstück','Theo','Fundstück','Sammler Bodo'][i]);
   await p.tap('#leave');await exit();
  }
  assert.equal((await state()).gold,41);assert.equal((await state()).stones,12);
  await enter(2);assert(await p.isHidden('#interact'));await exit();
  const old=await p.evaluate(()=>{
   const s=Adventure.fresh();s.name='Alt';s.wins=4;s.gold=92;
   s.team[0].hp=21;s.team[0].xp=7;
   Adventure.start(s,1,1);localStorage.setItem(Adventure.key,JSON.stringify(s));return s;
  });
  await p.reload();await p.waitForSelector('#play.battle[open]');
  const restored=await state();
  for(const k of Object.keys(old))assert.deepEqual(restored[k],old[k]);
  assert.equal(restored.look,0);
  assert.deepEqual(errors,[]);
  console.log('Outfits, 6 doors, walking, services, loot, return and legacy battle restore OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
