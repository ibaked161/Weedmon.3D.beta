'use strict';
// The level of a wild Mon depends on its home, in caves on the cave's entrance.
function encounterLevel(x,y){
 const cave=MW.isCave(x,y)?MW.caveFromPoint(x,y).entrance:null;
 return Adventure.wildLevel(cave?.x??x,cave?.y??y,MW.hash(x,y,75),!!cave);
}
// The same projection and units as town.py. Ground and static shadows are
// cached in 8x8 patches. Tall objects share the moving actors' depth order.
function createLandscape(){
 const kit=photo('landscape'),tiles=photo('ground'),surface=$('terrain');
 const g=surface.getContext('2d',{alpha:false}),patches=new Map();
 const N=8,P=50,Q=38.5,hash=MW.hash,cell=MW.cell;
 const fringe=(x,y)=>Math.min(x-93,155-x,14-Math.abs(y-127)*sy);
 const mod=(a,n)=>((a%n)+n)%n;
 const colors=['#9abe59','#578750','#327665','#e1eef5','#efc282','#9c5447','#658c65','#c4ce71','#a3a181','#e9d39b','#625778','#e2b580','#3b9eb6','#33868c','#ed6637','#bd864c'];
 const objectTypes={deadtree:7,swamptree:8,cactus:6,rock:9,flower:13,reed:16,crystal:17,well:18,cave:19,chest:20,up:22,exit:22,down:22,bones:23};
 const buildingTypes={heal:24,shop:25,collector:26,arena:28};
 const localZones={Frosthang:'Schneefeld',Glutsenke:'Vulkanland',Silberfluss:'See',Südwald:'Wald',Mooswald:'Wald'};
  const groundObjects=new Set([13,14,15,16,23,29,30]);
 const special=new Set(['cave','up','down','exit','chest','obst']);
 const outside=(x,y)=>fringe(x,y)<2.1;
 let interactive=[],waterTiles=[],prev='',localMons=[],people=[];
 const nightKit=photo('dusk');
 const ready=Promise.all([treasureArt.decode(),kit.decode(),tiles.decode(),nightKit.decode()]);
 function material(c){
  if(c.t===1)return c.biome==='Höhle'?10:11;
  if(c.t===2)return c.biome==='Sumpf'||c.biome==='Höhle'?13:12;
  if(c.t===3)return 9;
  if(c.t===4)return 15;
  if(c.t===6)return 14;
  return Math.max(0,MW.BIOMES.indexOf(c.biome));
 }
 function mapColor(c){
  if(c.t===5)return '#63586a';
  if(c.house)return c.house.roof;
  if(c.object==='tree'||c.object==='pine')return '#407657';
  return colors[material(c)];
 }
 function decor(x,y,c){
  const k=hash(x,y,82),r=hash(x,y,83),o=c.object;
  let id=objectTypes[o],scale=.85+r*.32,cx=x+.5,cy=y+.5,w=1;
  if(o==='house'){
   const h=c.house;
   if(h.x!==x||h.y!==y||MW.houses.includes(h))return;
   id=buildingTypes[h.kind]??27;cx=x+h.w/2;cy=y+h.h;w=h.w/5;scale=1;
  }else if(c.t===5){
   id=c.biome==='Schneefeld'?12:c.biome==='Vulkanland'||c.biome==='Höhle'?11:10;
   if(k>.31)id+=k>.69?25:22;
   scale=.93+r*.38;cx+=.21*(hash(x,y,74)-.5);cy+=.28*(hash(x,y,75)-.5);
  }else if(o==='tree')id=k<(c.biome==='Blütenwiese'?.7:.09)?2:k<.42?0:k<.72?1:3;
  else if(o==='pine')id=c.biome==='Schneefeld'?5:4;
  else if(o==='obst'){id=40;scale=.91+r*.16}
  else if(o==='flower')id=k<.5?13:14;
  else if(o==='cave'||o==='chest'||o==='well'||id===22)scale=1;
  else if(c.t===4){
   if(cell(x,y-1).t!==4&&cell(x,y-1).t===2)cy=y+.08;
   else if(cell(x,y+1).t!==4&&cell(x,y+1).t===2)cy=y+.92;
   else return;
   id=31;scale=1;
  }else if(id===undefined){
   if(c.t===3&&k<.42)id=29;
   else if(!c.t&&!o&&!['Vulkanland','Wüste','Höhle','Schneefeld'].includes(c.biome)){
    if([cell(x-1,y),cell(x+1,y),cell(x,y-1),cell(x,y+1)].some(v=>v.t===1)&&k<.72)id=k<.27?15:k<.5?14:13;
    else if(k<.18)id=30;
   }
   if(id===undefined)return;
  }
  if(id<=5||id===8){
   if(hash(x,y,84)<.2&&cell(x+1,y).blocked&&cell(x,y+1).blocked)id=15;
   else if(c.biome==='Wald'||c.biome==='Tannenwald')scale*=.87;
  }
  return {id,x:cx,y:cy,scale,w,c,decoration:true};
 }
 function stamp(p,img,d,x,y,u){
  const f=img===nightKit?.5:1,k=u*d.scale/48;
  const [l,t,w,h]=d.c.house?[1,5,310,294]:d.id<=8?[48,96,212,212]:d.id===19?[64,188,192,123]:[94,153,124,155];
  p.drawImage(img,(d.id%8*312+l)*f,(Math.floor(d.id/8)*312+t)*f,w*f,h*f,
   x+(l-156)*k*d.w,y+(t-260)*k,w*k*d.w,h*k);
 }
 function shadow(p,d,x,y){
  if(d.id===30||d.id===13||d.id===14||d.id===29)return;
  const large=d.id<=8||d.id>=24&&d.id<29,house=!!d.c.house;
  const r=(house?2.75*d.w:large?1.19:d.id===19?1.48:.52)*d.scale;
  p.save();p.translate(x,y);
  if(large){
   p.save();p.transform(.85,.05,-.65,.43,0,0);p.globalAlpha=.31;
   stamp(p,nightKit,d,0,0,P);p.restore();
  }
  p.scale(r*P,r*P*.54);
  const a=p.createRadialGradient(0,0,0,0,0,1.38);
  a.addColorStop(0,'#1c152d91');a.addColorStop(.64,'#21193444');a.addColorStop(1,'#0e273100');
  p.fillStyle=a;p.fillRect(-1.4,-1.4,2.8,2.8);p.restore();
 }
 function wildAt(x,y,c){
  if(!outside(x,y)||c.blocked||c.settlement||c.object&&c.object!=='flower'||c.t===4)return;
  if(hash(x,y,938)>(c.t===1?.036:.021))return;
  const area=c.biome||localZones[MW.region(x,y)]||'Wiese';
  const kind=Adventure.wildKind(area,hash(x,y,940),encounterLevel(x,y)),phase=hash(x,y,942)*PI*2;
  const step=[[1,0],[0,1],[-1,0],[0,-1]].find(([i,j])=>MW.walk(x+i,y+j)&&outside(x+i,y+j))||[0,0];
  return {kind,x:x+.5,y:y+.5,homeX:x+.5,homeY:y+.5,phase,dir:1,size:formSize(kind),
   slot:(x+12000000)*24000000+y+12000009,step};
 }
 function patch(x0,y0){
  const img=document.createElement('canvas');img.width=N*P;img.height=N*Q;
  const p=img.getContext('2d',{alpha:false}),objects=[],mons=[],water=[];
  for(let y=y0;y<y0+N;y++)for(let x=x0;x<x0+N;x++){
   const c=cell(x,y),k=material(c),u=(x-x0)*P,v=(y-y0)*Q;
   p.drawImage(tiles,k%4*200+mod(x,4)*P+1,Math.floor(k/4)*154+mod(y,4)*Q+1,P-2,Q-2,u,v,P+1,Q+1);
   if(c.t===2||c.t===6)water.push([x,y,c.t===6]);
   const mon=wildAt(x,y,c);if(mon)mons.push(mon);
  }
  // Bank highlights and subtle transitions where the grass meets paving.
  for(let y=y0;y<y0+N;y++)for(let x=x0;x<x0+N;x++){
   const c=cell(x,y),liquid=c.t===2||c.t===6;
   if(!c.t){
    // A soft colour ramp connects dry, wet, snowy and grassy materials.
    const k=material(c);
    for(const [a,b] of [[1,0],[0,1],[-1,0],[0,-1]]){
     const n=cell(x+a,y+b),m=material(n);
     if(n.t||k===m)continue;
     const u=(x-x0+.5+a*.5)*P,v=(y-y0+.5+b*.5)*Q;
     const fade=p.createLinearGradient(u,v,u-a*P*.77,v-b*Q*.77);
     fade.addColorStop(0,colors[m]+'80');fade.addColorStop(1,colors[m]+'00');
     p.fillStyle=fade;p.fillRect((x-x0)*P,(y-y0)*Q,P,Q);
    }
    continue;
   }
   if(!liquid&&c.t!==1&&c.t!==3)continue;
   for(const [a,b] of [[1,0],[0,1],[-1,0],[0,-1]]){
    const t=cell(x+a,y+b).t;
    if(t===c.t||t===4||!liquid&&t!==0)continue;
    const u=(x-x0+.5+a*.5)*P,v=(y-y0+.5+b*.5)*Q;
    const fade=p.createLinearGradient(u,v,u-a*14,v-b*14);
    fade.addColorStop(0,liquid?'#fff5babb':'#6f743565');
    fade.addColorStop(.25,liquid?'#83e6ba73':'#77613934');fade.addColorStop(1,'#486f5400');
    p.fillStyle=fade;p.fillRect((x-x0)*P,(y-y0)*Q,P,Q);
   }
  }
  // Include casters rooted in neighboring patches so their shadows never end at a seam.
  for(let y=y0-6;y<y0+N+3;y++)for(let x=x0-9;x<x0+N+4;x++){
   const c=cell(x,y),d=decor(x,y,c);
   if(!d)continue;
   const u=(d.x-x0)*P,v=(d.y-y0)*Q;
   if(u<-5*P||u>img.width+5*P||v<-2*Q||v>img.height+6*Q)continue;
   shadow(p,d,u,v);
   if(groundObjects.has(d.id)&&!special.has(c.object)){
    if(u>=-P&&u<=img.width+P&&v>=-Q&&v<=img.height+2*Q)stamp(p,kit,d,u,v,P);
    continue;
   }
   if(x>=x0&&y>=y0&&x<x0+N&&y<y0+N&&outside(d.x,d.y))objects.push(d);
  }
  return {img,objects,mons,water};
 }
 function get(i,j){
  const key=i+','+j;
  let p=patches.get(key);
  if(!p)p=patch(i*N,j*N);
  else patches.delete(key);
  patches.set(key,p);
  if(patches.size>40){
   const first=patches.keys().next().value;
   patches.get(first).img.width=1;patches.delete(first);
  }
  return p;
 }
 // Ground and cast shadows without the objects, in world units.
 function ground(p,x,y,w,h){
  for(let j=Math.floor(y/sy/N);j*N*sy<y+h;j++)for(let i=Math.floor(x/N);i*N<x+w;i++)
   p.drawImage(get(i,j).img,i*N,j*N*sy,N+.02,N*sy+.02);
 }
 let props=[],focus=[],ease=1,clock=0;
 // Keep the hero, the route ahead, treasure and Mons visible through the canopy.
 // Each entry: x, y, half width, depth, opacity of the scenery in front of it.
 function spotlight(){
  const now=performance.now();
  ease=minimal?1:1-Math.exp(-Math.min(1000,now-clock)/130);clock=now;
  focus=[[hero.x,hero.y,2.3,5.6,.1]];
  if(next)focus.push([next.x,next.y,2,5,.13]);
  for(let i=1;i<Math.min(route.length,18);i+=2)focus.push([route[i].x,route[i].y,1.7,4.7,.16]);
  if(marker)focus.push([marker.x,marker.y,2,5,.13]);
  for(const d of interactive)focus.push([d.x,d.y,2.5,5.2,.13]);
  for(const m of localMons)focus.push([m.x,m.y,1.3,3.9,.3]);
 }
 function canopy(d){
  let a=1;
  for(const [x,y,w,h,o] of focus){
   const depth=d.y-y;
   if(depth<=0||depth>=h)continue;
   const side=Math.abs(d.x-x);
   if(side<w+.6)a=Math.min(a,o+(1-o)*clamp((side-w)/.6,0,1));
  }
  d.alpha=d.alpha===undefined?a:d.alpha+(a-d.alpha)*ease;
  return d.alpha;
 }
 function prepare(){
  spotlight();
  const l=-X/S,r=(W-X)/S,t=-Y/S/sy,b=(H-Y)/S/sy;
  const dark=MW.isCave(hero.x,hero.y)?Math.max(.35,night):night;
  const key=[X,Y,S,W,H,dpr,dark].join('|');
  if(key===prev)return;
  prev=key;props=[];waterTiles=[];localMons=[];interactive=[];people=[];
  if(surface.width!==canvas.width||surface.height!==canvas.height){surface.width=canvas.width;surface.height=canvas.height}
  const px=x=>Math.round((X+x*S)*dpr),py=y=>Math.round((Y+y*S*sy)*dpr);
  if(fringe(l,t)>2.1&&fringe(r,b)>2.1&&fringe(l,b)>2.1&&fringe(r,t)>2.1)return;
  for(let j=Math.floor((t-2)/N);j<=Math.floor((b+7)/N);j++)
   for(let i=Math.floor((l-5)/N);i<=Math.floor((r+5)/N);i++){
    const p=get(i,j),x=px(i*N),y=py(j*N);
    const w=px(i*N+N)-x,h=py(j*N+N)-y;
    if(x+w>0&&y+h>0&&x<surface.width&&y<surface.height)g.drawImage(p.img,x,y,w,h);
    for(const d of p.objects){
     const pad=d.c.house?5:2;
     if(d.x<l-pad||d.x>r+pad||d.y<t-2||d.y>b+(d.c.house?7:5))continue;
     props.push(d);if(special.has(d.c.object))interactive.push(d);
    }
    localMons.push(...p.mons);waterTiles.push(...p.water);
   }
  if(dark>0){g.fillStyle='rgba(10,20,64,'+dark*.63+')';g.fillRect(0,0,surface.width,surface.height)}
  if(!MW.isCave(hero.x,hero.y))people=MW.npcsIn(Math.floor(l)-2,Math.floor(t)-2,Math.ceil(r)+2,Math.ceil(b)+2)
   .filter(n=>n.home).map(n=>({x:n.x+.5,y:n.y+.5,dir:0,index:n.role==='healer'?1:n.role==='merchant'?2:n.role==='elder'?0:3+(n.seed||0)%3,small:n.small,local:n}));
 }
 let opened=new Set(),burst=null;
 function restoreLoot(keys){opened=new Set(keys)}
 function reveal(q){
  // Obstacles and their cast shadows may span multiple cached patches.
  for(const p of patches.values())p.img.width=1;
  patches.clear();prev='';
  if(!minimal)burst={q,start:performance.now()};
 }
 function openChest(q){opened.add('sec:'+q.id)}
 function effects(){
  if(!burst)return;
  const {q,start}=burst,t=(performance.now()-start)/840;
  if(t>1){burst=null;return}
  const colors=field.rules[q.kind].colors;
  ctx.save();ctx.globalAlpha=1-t*t;
  for(let i=0;i<8;i++){
   const a=i*Math.PI/4,b=Math.max(Math.abs(Math.cos(a)),Math.abs(Math.sin(a)));
   for(let j=0;j<6;j++){
    const u=j*2.39+i,r=t*(.46+.76*hash(i,j,731));
    const x=q.x+.5+cos(a)/b+cos(u)*r,y=(q.y+.5+sin(a)/b)*sy-.36+sin(u)*r*.69;
    const h=q.kind==='burn'?t*1.72:Math.sin(t*PI)*.74;
    ellipse(x,y-h,.064,.115,colors[j%3],u+t*5);
   }
  }
  ctx.restore();
 }
 function draw(d){
  const x=d.x,y=d.y*sy,id=d.id;
  const fade=clamp((2.12-fringe(x,d.y))/.95,0,1);
  if(d.c.secret){
   const chest=id===20,empty=opened.has(d.c.chest);
   const index=chest?(empty?5:4):field.rules[d.c.obst].icon+Math.floor(hash(Math.floor(x),Math.floor(d.y),56)*4);
   const size=(chest?2.45:2.08)*d.scale;
   ctx.save();ctx.globalAlpha=fade*(1-.28*night);
   ctx.drawImage(treasureArt,index%8*192+2,Math.floor(index/8)*192+2,188,188,x-size*.5,y-size*.64,size,size);
   if(chest&&!empty){
    glow(x,y-1.11,.61,'#ffe784be');
    for(let i=0;i<4;i++){
     const a=i*PI/2;ellipse(x+.17*cos(a),y-1.11+.17*sin(a),.105,.043,'#fff5b4',a);
    }
   }
   ctx.restore();return;
  }
  const near=Math.abs(hero.x-x)<(d.c.house?d.w*2.9:2.08)&&hero.y<d.y&&d.y-hero.y<(d.c.house?6.7:2.9);
  const veil=id<=8?canopy(d):near&&(d.c.house||id===19||id>=32||id>=10&&id<=12)?(d.c.house?.38:.13):1;
  ctx.save();ctx.globalAlpha=fade*veil;
  stamp(ctx,kit,d,x,y,1);
  if(night>.01){ctx.globalAlpha*=night;stamp(ctx,nightKit,d,x,y,1)}
  if(d.c.house&&night>.1){
   for(const a of [-1,1])glow(x+a*d.w*1.38,y-.79,.68,'rgba(255,172,46,'+night*.78+')');
   glow(x-2.5*d.w,y-.9,1.16,'#ffc450ac');
  }
  if(special.has(d.c.object)&&d.c.object!=='obst'){
   const ry=y-(id===19?2.08:1.22);
   glow(x,ry,.44,'#ffec85bd');ellipse(x,ry,.105,.105,'#fff5a2');
  }
  ctx.restore();
 }
 function ripples(t){
  for(const [x,y,lava] of waterTiles){
   if(!outside(x,y)||x<-X/S-1||x>(W-X)/S||y*sy<-Y/S-1||y*sy>(H-Y)/S)continue;
   const h=hash(x,y,794),a=sin(t*1.7+h*21);
   if(a>.16)ellipse(x+.48+.22*cos(t+h*14),(y+.1+.8*h)*sy,.13*a,.021,lava?'#ffde7f':'#befaf8ab');
   if(lava&&a>.63)glow(x+.5,y*sy,.63,'#ff661988');
  }
 }
 function hit(x,y){
  return interactive.find(d=>Math.abs(x-d.x)<(d.id===19?1.35:.63)&&y<=d.y*sy+.42&&y>=d.y*sy-(d.id===19?1.9:1.18));
 }
 return {ready,ground,prepare,draw,reveal,restoreLoot,openChest,effects,ripples,hit,mapColor,outside,get count(){return patches.size},
  get objects(){return props},get mons(){return localMons},get people(){return people}};
}
