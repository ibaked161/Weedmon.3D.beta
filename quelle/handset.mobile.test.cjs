'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(14000);
  const errors=[];p.on('pageerror',err=>{errors.push(err);console.error(err)});
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.route('https://*.supabase.co/**',r=>r.abort());
  const state=()=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
  const tap=sel=>p.tap(sel);
  const snap=async n=>{if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/handset-'+n+'.jpg',quality:92})};
  await p.goto('https://beta.test/');
  await tap('.creator .main');
  const reload=async()=>{await p.reload();await p.waitForSelector('#load.hide');await tap('#phone')};
  const fits=async()=>assert.equal(await p.evaluate(()=>$('content').scrollWidth<=$('content').clientWidth),true);
  await tap('#phone');await snap('home');
  const ids=await p.locator('.app-icon').evaluateAll(nodes=>nodes.map(b=>b.id));
  assert.equal(ids.length,17);
  for(const id of ids){
   await tap('#'+id);await p.waitForSelector('#appBack');await fits();
   if(['app-settings','app-map','app-cam','app-radar','app-guide','app-skins','app-bag'].includes(id))await snap(id);
   if(id==='app-cam')assert.match(await p.getAttribute('.photo-save','href'),/^data:image\/jpeg/);
   if(id==='app-radar'){
    await tap('#content button');await p.waitForSelector('#areaMap');await tap('#appBack');
   }
   await tap('#appBack');await p.waitForSelector('#app-settings');
  }
  await tap('#app-settings');
  assert.equal(await p.locator('.design-tile').count(),36);
  const design=id=>tap('[data-design="'+id+'"]');
  await design('cyber');assert(await p.isDisabled('#buyDesign'));await tap('#appBack');
  await design('nacht');await design('night');await tap('#phoneHome');await snap('night');
  await tap('#app-daily');await tap('#claimDaily');assert(await p.isDisabled('#claimDaily'));
  assert.equal((await state()).gold,330);
  await reload();
  assert.equal((await state()).phone.theme,'nacht');assert.equal((await state()).phone.wall,'night');
  await tap('#app-daily');assert(await p.isDisabled('#claimDaily'));await tap('#phoneHome');
  await tap('#app-guide');await snap('dark');await tap('#phoneBack');
  await p.setViewportSize({width:320,height:568});await snap('tiny');await fits();
  await tap('#app-settings');await snap('tiny-settings');await design('icon');await tap('#phoneHome');
  await p.waitForTimeout(300);await snap('fox');
  await tap('#app-skins');await tap('.creator .grid button:nth-child(2)');await tap('.creator .main');
  assert.equal((await state()).look,1);
  await tap('#leave');await tap('#team');assert.equal(await p.locator('.handset').count(),0);await tap('#leave');
  // Simulate an existing beta save with enough Taler. Only this test context changes.
  const old=await state();old.gold=4700;
  await p.addInitScript(data=>{
   if(!sessionStorage.funded){sessionStorage.funded='1';localStorage.setItem(data.key,JSON.stringify(data.s))}
  },{key:await p.evaluate(()=>Adventure.key),s:old});
  await reload();await tap('#app-settings');await design('cyber');await tap('#buyDesign');
  assert.equal((await state()).gold,200);await design('cyber');assert.equal((await state()).gold,200);
  await tap('#phoneHome');await p.setViewportSize({width:390,height:844});
  const middle=async selector=>{
   const r=await p.locator(selector).boundingBox();return {x:r.x+r.width/2,y:r.y+r.height/2};
  };
  const touch=await p.context().newCDPSession(p);
  const event=(type,pos)=>touch.send('Input.dispatchTouchEvent',{type,touchPoints:pos?[pos]:[]});
  const drag=async(a,b,offset=0)=>{
   const from=await middle(a),to=await middle(b);
   await event('touchStart',from);
   for(let i=1;i<=6;i++)await event('touchMove',{x:from.x+(to.x+offset-from.x)*i/6,y:from.y+(to.y-from.y)*i/6});
   await event('touchEnd');
  };
  await event('touchStart',await middle('#app-guide'));await p.waitForTimeout(600);await event('touchEnd');
  await p.waitForSelector('#editDone');await drag('#app-guide','#app-map');await tap('#editDone');
  await p.waitForSelector('.folder-face');await snap('folder');
  await tap('.folder-face');await tap('.folder-name');await p.fill('.inFolder input','Wildnis');await p.press('.inFolder input','Enter');
  await tap('#app-map');await tap('#phoneHome');
  await tap('button[aria-label="Wildnis"]');await tap('#app-guide');await tap('#phoneHome');
  assert.equal((await state()).phone.layout[0].name,'Wildnis');
  await reload();
  assert.equal((await state()).phone.theme,'cyber');
  assert.equal((await state()).phone.wall,'icon');
  await tap('button[aria-label="Wildnis"]');await tap('#app-map');await tap('#phoneHome');
  await tap('#app-settings');await tap('button:text("Apps anordnen")');await tap('.folder-face');
  await drag('#app-map','.folder-close');await tap('#editDone');
  assert.equal(await p.locator('.app-icon').count(),17);
  await tap('#app-settings');await tap('button:text("Apps anordnen")');
  await drag('#app-map','#app-guide',-28);await tap('#editDone');
  await reload();assert.equal(await p.locator('.app-icon').first().getAttribute('id'),'app-map');
  assert.deepEqual(errors,[]);
  console.log('17 apps, map and radar, 36 styles, purchase guard, daily reward, outfit, layout and folder OK');
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
