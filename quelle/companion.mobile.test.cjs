'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROMIUM||undefined,args:['--disable-gpu']});
 try{
  const p=await browser.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true});
  p.setDefaultTimeout(14000);const errors=[];p.on('pageerror',e=>errors.push(e));
  await p.route('**/*',r=>r.fulfill({path:path.join(__dirname,'..',new URL(r.request().url()).pathname.slice(1)||'index.html')}));
  const partner=()=>p.evaluate(()=>Adventure.ids[partnerKind]);
  const load=async team=>{
   await p.evaluate(team=>{
    const s=Adventure.fresh();s.team=team.map(([id,level])=>{const m={id,level,xp:0};return {...m,hp:Adventure.max(m)}});
    Adventure.prepare(s);const raw=JSON.stringify(s);
    addEventListener('pagehide',()=>localStorage.setItem(Adventure.key,raw));
   },team);
   await p.reload();await p.waitForSelector('#load.hide');
  };
  await p.goto('https://beta.test/');await p.tap('.creator .main');assert.equal(await partner(),'leafenn');
  await load([['hainfenn',12],['blubbi',5],['sturmfalke',9]]);assert.equal(await partner(),'hainfenn');
  await p.tap('#team');await p.tap('button:text("Einsetzen") >> nth=0');assert.equal(await partner(),'blubbi');
  await p.tap('#leave');await p.reload();await p.waitForSelector('#load.hide');assert.equal(await partner(),'blubbi');
  // Tapping the companion opens its own entry.
  const hit=await p.evaluate(()=>{hero.x=follow.x=111.5;fox.x=112.9;fox.y=hero.y;trail=[{x:fox.x,y:fox.y}];draw(1);return fox.hit});
  await p.touchscreen.tap(hit[0],hit[1]);assert.equal(await p.textContent('#monName'),'Blubbi');await p.tap('#close');
  // Every form can be drawn in every direction, by day and in front of scenery.
  // Files of the newer forms are fetched on demand; until then nothing is drawn.
  const lazy=await p.evaluate(async()=>{
   const id='kaiserpingeis',k=Adventure.ids.indexOf(id),before=rests.has(id);
   const g=document.createElement('canvas').getContext('2d');g.canvas.width=g.canvas.height=120;
   let done;const ready=new Promise(r=>done=r);g.canvas.onpaint=done;
   paintMon(g,k,0,0,0,120);const inked=()=>g.getImageData(0,0,120,120).data.some(v=>v);const early=inked();
   if(!early)await ready;
   return [before,early,inked()];
  });
  assert.deepEqual(lazy,[false,false,true]);
  const bad=await p.evaluate(async()=>{
   const out=[];
   for(let k=0;k<species.length;k++)for(const dir of [0,1,2,-1]){
    if(!dir&&Adventure.extra[Adventure.ids[k]]?.[1]===null)await restImage(Adventure.ids[k]).decode();
    if(rests.size>36)out.push('memory');
    partnerKind=k;fox.dir=dir;draw(1);
    const c=companion();if(!fox.hit||c&&!c.sheet.naturalWidth)out.push(species[k][0]+dir);
   }
   return out;
  });
  assert.deepEqual(bad,[]);
  // Walk cycles: every file loads, is used while moving, and gives way to the resting pose.
  const walks=await p.evaluate(async()=>{
   const out=[];
   for(let k=0;k<species.length;k++){
    partnerKind=k;fox.rest=9;const rest=companion();
    try{await walkSheet().decode()}catch{out.push('missing '+Adventure.ids[k]);continue}
    const img=walkSheet();fox.rest=0;fox.dir=2;const go=companion();
    if(img.naturalWidth!==1920||img.naturalHeight!==720||go.sheet!==img||go.row!==2||rest.sheet===img||walks.size>14)out.push(Adventure.ids[k]);
   }
   return out;
  });
  assert.deepEqual(walks,[]);
  // Wild Mons walk in their own direction, pause in between and stay close to home.
  const roam=await p.evaluate(()=>{
   const seen=new Set(),out=[];
   for(let t=0;t<40;t+=.1){
    animateMons(t);
    for(const [i,m] of wild.entries()){
     if(Math.hypot(m.x-m.homeX,m.y-m.homeY)>1)out.push('far '+i);
     if(!m.step)continue;
     if(!MW.walk(Math.floor(m.homeX+m.step[0]),Math.floor(m.homeY+m.step[1])))out.push('blocked '+i);
     seen.add(i+(m.moving?' walk':' rest'));
    }
   }
   return [out,seen.size,wild.filter(m=>m.step).length];
  });
  // Safari shows outdated masks after putImageData, so drawing must do without it. No
  // scratch canvas may serve two actors within one frame either.
  const reused=await p.evaluate(()=>{
   hero.x=follow.x=111.5;hero.y=133.9;follow.y=hero.y-.96;fox.x=111.5;fox.y=135.6;fox.rest=9;partnerKind=0;
   const proto=CanvasRenderingContext2D.prototype,put=proto.putImageData,paint=proto.drawImage,read=new Set(),bad=[];
   proto.putImageData=function(){bad.push('putImageData')};
   proto.drawImage=function(src,...a){
    if(this===ctx&&src instanceof HTMLCanvasElement&&[240,352].includes(src.width)){if(read.has(src))bad.push('shared');read.add(src)}
    return paint.call(this,src,...a);
   };
   draw(9);proto.putImageData=put;proto.drawImage=paint;
   return [bad,read.size];
  });
  assert.deepEqual(reused[0],[]);assert(reused[1]>=4);
  // The canopy opens above the hero and the companion, and closes again in the open.
  const opening=await p.evaluate(async()=>{
   const at=async(x,y)=>{
    hero.x=follow.x=x+.5;hero.y=y+.5;follow.y=hero.y-.96;fox.x=hero.x+1.3;fox.y=hero.y;
    for(let i=0;i<8;i++){draw(9);await new Promise(r=>setTimeout(r,150))}
    return peeks.map(p=>p.open);
   };
   return [await at(127,123),await at(111,129)];
  });
  assert.deepEqual(opening,[[1,1],[0,0]]);
  assert.deepEqual(roam[0],[]);assert.equal(roam[1],roam[2]*2);assert(roam[2]>=7);
  if(process.env.PREVIEW_DIR)for(const [id,dir] of [['glutdrak',1],['blubbon',-1],['sturmfalke',1],['honigfuerstin',-1],['pilzmeister',1],['mx1705',-1]]){
   await p.evaluate(([id,dir])=>{requestAnimationFrame=()=>0;partnerKind=Adventure.ids.indexOf(id);hero.dir=fox.dir=dir;hero.x=111.5;hero.y=follow.y=126.9;fox.x=hero.x-1.25*dir;fox.y=hero.y;wild.forEach(m=>m.homeX=m.x=m.homeX+(m.homeX<1000?1000:0));draw(1)},[id,dir]);
   await p.waitForTimeout(60);await p.evaluate(()=>draw(1));
   await p.screenshot({path:process.env.PREVIEW_DIR+'/pal-'+id+'.png',clip:{x:60,y:300,width:270,height:240}});
  }
  assert.deepEqual(errors,[]);
  console.log('Active Mon follows after swap, reload and tap, all forms drawn OK');
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
