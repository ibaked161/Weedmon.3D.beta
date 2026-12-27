'use strict';
// Leaderboard and cloud save with two devices and a small stand-in for the
// server functions in quelle/supabase/online.sql. Nothing reaches the network.
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 const saves={},players=[{id:'x',name:'Mira99',caught:9,fights:40,species:7}];let down=false,calls=0;
 const api={
  w3_submit(b){
   let r=players.find(p=>p.id===b.p_player);
   if(!r){if(players.some(p=>p.name.toLowerCase()===b.p_name.toLowerCase()))throw 'Name schon vergeben';players.push(r={id:b.p_player,name:b.p_name})}
   Object.assign(r,{caught:b.p_caught,fights:b.p_fights,species:b.p_species});return null;
  },
  w3_top:b=>players.slice().sort((x,y)=>y[b.p_sort]-x[b.p_sort]),
  w3_rank:b=>api.w3_top(b).findIndex(p=>p.id===b.p_player)+1||null,
  w3_cloud_save(b){
   const r=saves[b.p_code];
   assert.equal(b.p_data.cloud,undefined);
   if(r&&!b.p_force&&r.dev!==b.p_dev&&r.rev>b.p_base)return {conflict:true,rev:r.rev,updated:r.updated};
   const n=saves[b.p_code]={data:b.p_data,dev:b.p_dev,rev:(r?.rev||0)+1,updated:new Date().toISOString()};return {rev:n.rev};
  },
  w3_cloud_info:b=>saves[b.p_code]||null,w3_cloud_load:b=>saves[b.p_code]||null
 };
 const errors=[];
 async function phone(){
  const ctx=await browser.newContext({viewport:{width:390,height:844},hasTouch:true,isMobile:true}),p=await ctx.newPage();
  p.setDefaultTimeout(14000);p.on('pageerror',e=>errors.push(e));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.route('https://*.supabase.co/**',r=>{
   calls++;const cors={'access-control-allow-origin':'*','access-control-allow-headers':'*'};
   if(r.request().method()==='OPTIONS')return r.fulfill({status:204,headers:cors});
   if(down)return r.abort();
   try{r.fulfill({headers:cors,json:api[r.request().url().split('/').pop()](r.request().postDataJSON())})}
   catch(e){r.fulfill({status:400,headers:cors,json:{message:String(e)}})}
  });
  await p.goto('https://beta.test/');await p.waitForSelector('.creator .main');return p;
 }
 const snap=async(p,n)=>{if(process.env.PREVIEW_DIR)await p.screenshot({path:process.env.PREVIEW_DIR+'/online-'+n+'.jpg',quality:92})};
 const state=p=>p.evaluate(()=>JSON.parse(localStorage.getItem(Adventure.key)));
 const says=(p,sel,text)=>p.waitForFunction(([sel,text])=>[...document.querySelectorAll(sel)].some(e=>e.textContent.includes(text)),[sel,text]);
 const app=async(p,id)=>{await p.tap('#phone');await p.tap('#app-'+id)};
 const give=(p,gold)=>p.evaluate(gold=>{const s=JSON.parse(localStorage.getItem(Adventure.key));s.gold=gold;const raw=JSON.stringify(s);addEventListener('pagehide',()=>localStorage.setItem(Adventure.key,raw))},gold);
 try{
  const a=await phone();await snap(a,'start');
  await a.tap('.creator .main');await a.waitForSelector('#load.hide');
  // Nothing goes online before the player asks for it.
  await a.waitForTimeout(3000);assert.equal(calls,0);
  await app(a,'rank');await a.waitForSelector('.rank-list li');await snap(a,'join');
  await a.fill('#rankName','a');await a.tap('.rank-join .main');await says(a,'.rank-join .status','mindestens 2');
  await a.fill('#rankName','mira99');await a.tap('.rank-join .main');await says(a,'.rank-join .status','vergeben');assert.equal((await state(a)).online,undefined);
  await a.fill('#rankName','Kiefer');await a.tap('.rank-join .main');await says(a,'.rank-me','Platz 2');
  assert.equal(await a.locator('.rank-list li.me .who').textContent(),'Kiefer');await snap(a,'rank');
  for(const k of ['caught','species']){await a.tap('[data-rank="'+k+'"]');await says(a,'.rank-me','Platz 2')}
  assert.equal((await state(a)).name,'Kiefer');
  // Offline: a message, no endless retries.
  down=true;await a.evaluate(()=>{$('leave').click()});await a.reload();await a.waitForSelector('#load.hide');await app(a,'rank');
  await says(a,'.status','nicht erreichbar');const n=calls;await a.waitForTimeout(800);assert.equal(calls,n);
  down=false;await a.tap('button:text("Erneut versuchen")');await says(a,'.rank-me','Platz 2');
  await a.tap('#appBack');
  // A failed first save must not leave a code that leads nowhere.
  await a.tap('#app-settings');await a.tap('#openCloud');await snap(a,'cloud-off');
  down=true;await a.tap('#cloudOn');await says(a,'#cloudNote','nicht erreichbar');assert.equal((await state(a)).cloud,undefined);down=false;
  await a.tap('#cloudOn');await a.waitForSelector('#cloudCode');await snap(a,'cloud');
  const code=await a.textContent('#cloudCode');assert.match(code,/^[A-HJ-NP-Z2-9]{4}(-[A-HJ-NP-Z2-9]{4}){3}$/);assert.equal(saves[code].rev,1);
  // Reopening without playing is no progress.
  await a.reload();await a.waitForSelector('#load.hide');await app(a,'settings');await a.tap('#openCloud');await a.tap('#cloudSave');await says(a,'#cloudNote','Gesichert');assert.equal(saves[code].rev,1);

  const b=await phone();await b.tap('button:text("Ich habe schon")');await snap(b,'load');
  await b.fill('#cloudInput','AAAA-BBBB-CCCC-DDDD');await b.tap('.cloud-load .row button');await says(b,'.cloud-load .status','keinen Spielstand');
  await b.fill('#cloudInput',code.toLowerCase().replaceAll('-',' '));await b.tap('.cloud-load .row button');await says(b,'.cloud-load .status','Kiefer');await snap(b,'found');
  await Promise.all([b.waitForNavigation(),b.tap('#cloudUse')]);await b.waitForSelector('#load.hide');
  const got=await state(b);assert.equal(got.cloud.code,code);assert.equal(got.online.name,'Kiefer');assert.equal(got.name,'Kiefer');
  await b.tap('#team');await b.tap('#editHero');assert.equal(await b.isDisabled('#heroName'),true);await b.tap('.creator .main');await b.tap('#leave');
  // Device B plays on and saves; device A must ask and must not overwrite.
  await give(b,777);await b.reload();await b.waitForSelector('#load.hide');await app(b,'settings');await b.tap('#openCloud');await b.tap('#cloudSave');await says(b,'#cloudNote','Gesichert');
  assert.equal(saves[code].data.gold,777);assert.equal(saves[code].rev,2);
  await give(a,55);await a.reload();await a.waitForSelector('#cloudAsk');await a.waitForTimeout(300);await snap(a,'conflict');
  await a.tap('#cloudAsk button:text("Später")');await a.waitForFunction(()=>!$('cloudAsk'));
  await app(a,'settings');await a.tap('#openCloud');await a.tap('#cloudSave');await says(a,'#cloudNote','entscheide');assert.equal(saves[code].data.gold,777);
  await a.tap('button:text("Entscheiden")');
  await Promise.all([a.waitForNavigation(),a.tap('#cloudAsk .main')]);await a.waitForSelector('#load.hide');assert.equal((await state(a)).gold,777);
  // The other choice: keep this device, after a second confirmation.
  await give(a,900);await a.reload();await a.waitForSelector('#load.hide');await app(a,'settings');await a.tap('#openCloud');await a.tap('#cloudSave');await says(a,'#cloudNote','Gesichert');
  await give(b,12);await b.reload();await b.waitForSelector('#cloudAsk');const keep=b.locator('#cloudAsk button').nth(1);
  await keep.tap();assert.equal(saves[code].data.gold,900);await keep.tap();await b.waitForFunction(()=>!$('cloudAsk'));assert.equal(saves[code].data.gold,12);
  // Moving the app to the background saves without a tap.
  await a.evaluate(()=>{$('cloudAsk')?.close()});await give(b,4321);await b.reload();await b.waitForSelector('#load.hide');
  await b.evaluate(()=>{Object.defineProperty(document,'hidden',{value:true});document.dispatchEvent(new Event('visibilitychange'))});
  await b.waitForTimeout(400);assert.equal(saves[code].data.gold,4321);
  assert.deepEqual(errors,[]);console.log('leaderboard, offline, cloud code, second device, conflict and background save OK');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
