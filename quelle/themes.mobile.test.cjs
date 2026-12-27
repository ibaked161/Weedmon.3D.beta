'use strict';
// Every design reaches the phone and all game menus, stays legible and is kept.
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(14000);const errors=[];p.on('pageerror',e=>errors.push(e));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  await p.goto('https://beta.test/');await p.tap('.creator .main');await p.waitForSelector('#load.hide');
  await p.evaluate(()=>{
   const s=JSON.parse(localStorage.getItem(Adventure.key));s.phone={...s.phone,owned:['gold','aurora','cyber','smaragd','marmor']};
   s.potions=2;s.team[0].hp=20;Adventure.start(s,20,1,1,4);const raw=JSON.stringify(s);addEventListener('pagehide',()=>localStorage.setItem(Adventure.key,raw));
  });
  await p.reload();await p.waitForSelector('#log');
  await p.addStyleTag({content:'*{transition:none!important;animation:none!important}'});
  // Lowest contrast of visible text against the nearest opaque background colour.
  const scan=()=>p.evaluate(()=>{
   const c=document.createElement('canvas').getContext('2d',{willReadFrequently:true});
   const rgba=color=>{c.clearRect(0,0,1,1);c.fillStyle=color;c.fillRect(0,0,1,1);const d=c.getImageData(0,0,1,1).data;return [d[0],d[1],d[2],d[3]/255]};
   const lum=v=>v.slice(0,3).map(x=>x/255).map(x=>x<=.04?x/12.92:((x+.055)/1.055)**2.4).reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0);
   const out=[];
   for(const e of document.querySelectorAll('.glass,.glass *,dialog[open],dialog[open] *')){
    if(!e.offsetParent||e.disabled||![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim())||e.closest('#phoneStatus,#phoneBar,.launcher,#type,#load,.hide'))continue;
    let layers=[],n=e;
    while(n){const s=getComputedStyle(n),b=rgba(s.backgroundColor);if(s.backgroundImage.includes('gradient')&&!b[3]&&n.matches('.main,.evolveButton')){layers=null;break}if(b[3])layers.push(b);if(b[3]>.9)break;n=n.parentElement}
    if(!layers||!layers.length)continue;
    const back=layers.reverse().reduce((a,b)=>[0,1,2].map(i=>a[i]*(1-b[3])+b[i]*b[3]),[128,128,128]);
    const s=getComputedStyle(e),f=rgba(s.color),o=f[3]*+s.opacity,front=[0,1,2].map(i=>f[i]*o+back[i]*(1-o)),[x,y]=[lum(front),lum(back)].sort((a,b)=>b-a);
    out.push([+((x+.05)/(y+.05)).toFixed(2),e.textContent.trim().slice(0,30)]);
   }
   return out.sort((a,b)=>a[0]-b[0]).slice(0,2);
  });
  const css=(sel,key)=>p.evaluate(([sel,key])=>getComputedStyle(document.querySelector(sel))[key],[sel,key]);
  const weak=[],note=async(id,where)=>{for(const [n,text] of await scan())if(n<3)weak.push([id,where,n,text])};
  const plain=[await css('#play','backgroundImage'),await css('.place','backgroundColor')];
  await p.tap('button:text("Fliehen")');if(await p.isVisible('#leave'))await p.tap('#leave');
  const open=async()=>{await p.tap('#phone');await p.tap('#app-settings')};
  await open();const ids=await p.locator('.design-tile').evaluateAll(b=>b.slice(0,17).map(x=>x.dataset.design));assert.equal(ids.length,17);
  for(const id of ids.slice(1)){
   await p.tap('[data-design="'+id+'"]');await note(id,'settings');
   const bg=await p.evaluate(()=>{const e=document.createElement('i');e.style.color='var(--bg)';document.body.append(e);const c=getComputedStyle(e).color;e.remove();return c});
   assert.equal(await css('#content','backgroundColor'),bg);
   await p.tap('#leave');assert.notEqual(await css('.place','backgroundColor'),plain[1]);
   await p.tap('#team');assert.equal(await css('#play','backgroundColor'),bg,id);assert.equal(await css('#play','backgroundImage'),'none');await note(id,'team');await p.tap('#leave');
   await p.evaluate(()=>showMon(selected));assert.equal(await css('#dex','backgroundColor'),bg,id);await note(id,'dex');await p.tap('#close');
   await open();
  }
  assert.deepEqual(weak,[]);
  await p.reload();await p.waitForSelector('#load.hide');assert.equal(await p.evaluate(()=>document.documentElement.classList.contains('themed')),true);
  await open();await p.tap('[data-design="hell"]');await p.tap('#leave');await p.tap('#team');await p.waitForTimeout(400);
  assert.deepEqual([await css('#play','backgroundImage'),await css('.place','backgroundColor')],plain);
  assert.deepEqual(errors,[]);console.log('17 designs in phone, buttons, team and Mons, legible, instant and kept OK');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
