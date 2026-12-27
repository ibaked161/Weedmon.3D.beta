// Run with Playwright and Chromium. All requests are served from the beta directory.
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM || undefined});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(4000);
  const errors=[];p.on('pageerror',err=>errors.push(err));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.addInitScript(()=>{Math.random=()=>0;localStorage.setItem('test-original','unverändert')});
  await p.goto('https://beta.test/');
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=async expr=>{
   const [x,y]=await p.evaluate(expr);
   await p.touchscreen.tap(x,y);
  };
  await p.tap('.creator .main');await p.waitForFunction(()=>npcs[0].hit);
  await tap('[npcs[0].hit[0],npcs[0].hit[1]-npcs[0].hit[3]-10]');
  assert.equal(await p.textContent('#heading'),'Ältester Ruben');await p.tap('#leave');
  await p.tap('#team');await p.tap('#editHero');await p.fill('#play input','baked');await p.tap('#play form .main');
  assert.equal((await state()).name,'baked');await p.tap('#leave');
  await tap('wild[1].hit');await p.tap('#challenge');await p.tap('.grid .main');
  const mid=await state();assert(mid.battle.enemy.hp<38);
  await p.reload();await p.waitForSelector('#play[open]');assert.deepEqual(await state(),mid);
  await p.tap('button:text("Fangstein")');assert.equal((await state()).team.length,2);
  await p.tap('#leave');await p.waitForFunction(()=>npcs[1].hit&&!wild[1].hit);
  await tap('npcs[1].hit');await p.tap('button:text("Team heilen")');
  assert.equal((await state()).team[0].hp,41);
  await p.tap('#phone');await p.tap('#app-settings');await p.tap('#zoomOut');await p.tap('#leave');await p.waitForFunction(()=>zoom<.69);
  await tap('npcs[2].hit');await p.tap('button:text("12 Taler")');
  assert.equal((await state()).gold,18);await p.tap('#leave');
  for(const id of [3,5,2]){
   await tap('wild['+id+'].hit');await p.tap('#challenge');
   for(let j=0;j<10&&(await state()).battle;j++)await p.tap('button:text("Ansturm")');
   await p.waitForSelector('#leave:visible');
   assert.match(await p.textContent('#heading'),/Sieg/);await p.tap('#leave');
   await tap('npcs[1].hit');await p.tap('button:text("Team heilen")');
  }
  await tap('npcs[0].hit');await p.tap('button:text("Belohnung abholen")');
  assert.equal((await state()).quest,1);await p.tap('#leave');
  await p.evaluate(()=>go(141,127,true));
  await p.evaluate(()=>{for(let i=0;i<400;i++)move(.05);draw(5)});
  assert.deepEqual((await state()).position,[141,127]);
  await p.reload();await p.waitForFunction(()=>S&&hero.x===141.5);
  assert.deepEqual(await p.evaluate(()=>Object.keys(localStorage).sort()),['test-original','weedmon.3d.beta.sonnenruh.v1']);
  assert.equal(await p.evaluate(()=>localStorage.getItem('test-original')),'unverändert');
  assert.deepEqual(errors,[]);
  console.log('Touch, trainer, reload in battle, capture, healing, shop, 3 wins, quest and saved position OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
