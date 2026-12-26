'use strict';
// The four permanent roads around Sonnenruh are useful landmarks. Beyond the
// home region, query the generator again around the player's current cell.
function regionalStops(x,y){
 if(MW.isCave(x,y)){
  const cave=MW.caveFromPoint(x,y),info=MW.caveInfo(cave.entrance,cave.L);
  return [{...info.exit,label:cave.L?'Treppe nach oben':'Ausgang'},
   info.down?{...info.down,label:'Treppe nach unten'}:{x:info.chest.x-1,y:info.chest.y,label:'Schatz'}];
 }
 const stops=[],home={x:111,y:126,label:'Sonnenruh'};
 const nearby=Math.abs(x-127)<208&&Math.abs(y-127)<199;
 function add(s){
  if(s)stops.push({x:s.x,y:s.y+1,label:s.name,settlement:s});
 }
 if(nearby){
  for(const [i,j] of [[4,1],[-1,1],[1,-1],[1,4]])add(MW.settlement(i,j));
 }else{
  const a=Math.floor(x/MW.CELL),b=Math.floor(y/MW.CELL);
  for(let i=a-3;i<=a+3;i++)for(let j=b-3;j<=b+3;j++){
   const s=MW.settlement(i,j);
   if(s&&Math.abs(s.x-x)<216&&Math.abs(s.y-y)<172)add(s);
  }
  const dist=p=>Math.hypot(p.x-x,p.y-y);
  stops.sort((p,q)=>dist(p)-dist(q));stops.splice(6);
 }
 if(Math.abs(x-home.x)+Math.abs(y-home.y)<650)stops.push(home);
 // Expose an actual entrance rather than a random mountain tile.
 let nearest=null,distance=Infinity;
 const cx=nearby?127:x,cy=nearby?127:y;
 for(let i=Math.floor((cx-226)/32);i<=Math.floor((cx+226)/32);i++){
  for(let j=Math.floor((cy-176)/32);j<=Math.floor((cy+176)/32);j++){
   const e=MW.caveEntrance(i,j);
   if(!e||Math.abs(e.x-cx)>226||Math.abs(e.y-cy)>176)continue;
   const d=Math.hypot(x-e.x,y-e.y);
   if(d<distance&&MW.cell(e.x,e.y).object==='cave'){
    nearest={x:e.x,y:e.y,label:'Höhleneingang',entrance:true};distance=d;
   }
  }
 }
 if(nearest)stops.push(nearest);
 return stops;
}
function drawAtlas({page,home,el,box,button,art,initial,plan,navigate,local,clear,hasWaypoint}){
 const hx=Math.floor(hero.x),hy=Math.floor(hero.y),cave=MW.isCave(hx,hy);
 const stops=regionalStops(hx,hy),center=!cave&&Math.abs(hx-127)<208&&Math.abs(hy-127)<199;
 const town=MW.settlementAt(hx,hy);
 let chosen=initial,zoom=cave||!!town&&!initial,view;
 page(cave?'Höhlenkarte':'Weltkarte',home,locationName());
 const filters=box('mapFilters atlasFilters'),controls=[];
 if(!cave){
  const area=button('Region',()=>{zoom=false;paint()},'',filters);
  const close=button('Umgebung',()=>{zoom=true;paint()},'',filters);
  controls.push(area,close);
  if(center)button('Dorfplan',()=>local(),'',filters);
  else filters.style.gridTemplateColumns='1fr 1fr';
 }
 const g=art($('content'),960),c=g.canvas;c.id='areaMap';c.height=756;
 c.setAttribute('aria-label','Karte der Umgebung. Tippe auf einen Ort oder Weg.');
 const info=el('div','mapInfo');info.setAttribute('role','status');
 const start=button('Loslaufen',()=>navigate(chosen),'main wide');start.id='travel';
 const list=box('destinations atlasStops'),buttons=[];
 function option(d,detail){
  const btn=button(d.label,()=>{chosen=d;zoom=detail;paint()},'',list);
  buttons.push([btn,d]);
 }
 if(town)for(const h of town.houses.filter(h=>h.kind))option({...h.door,label:h.name,house:h},true);
 for(const d of stops)option(d,cave);
 if(hasWaypoint)button('Wegpunkt entfernen',clear,'wide');
 const paper=document.createElement('canvas');paper.width=c.width;paper.height=c.height;
 const bg=paper.getContext('2d');
 function project(){
  let cx=zoom||!center?hx:127,cy=zoom||!center?hy:127,width=zoom?52:520;
  if(!zoom&&initial&&(Math.abs(initial.x-cx)>240||Math.abs(initial.y-cy)>185)){
   cx=(hx+initial.x)/2;cy=(hy+initial.y)/2;
   width=Math.max(width,Math.abs(initial.x-hx)+48,(Math.abs(initial.y-hy)+48)*c.width/c.height);
  }
  if(cave){
   const {origin}=MW.caveFromPoint(hx,hy);cx=origin.x+32;cy=origin.y+24;width=70;
  }
  const step=zoom?1:3,k=c.width/width;
  const x0=Math.floor(cx-width/2),y0=Math.floor(cy-c.height/k/2);
  const px=x=>(x-x0+.5)*k,py=y=>(y-y0+.5)*k;
  for(let y=y0;py(y)<c.height+k;y+=step)for(let x=x0;px(x)<c.width+k;x+=step){
   const tile=MW.cell(x,y);
   bg.fillStyle=land.mapColor(tile);
   bg.fillRect((x-x0)*k,(y-y0)*k,k*step+1,k*step+1);
   if(zoom&&['cave','chest','up','down','exit'].includes(tile.object)){
    bg.fillStyle='#ffce52';bg.fillRect((x-x0)*k,(y-y0)*k,k,k);
   }
  }
  return {x0,y0,k,px,py,zoom};
 }
 function paint(){
  if(!view||view.zoom!==zoom)view=project();
  const {px,py}=view;
  g.drawImage(paper,0,0);
  const path=chosen&&plan(chosen);
  if(path){
   g.beginPath();g.moveTo(px(hx),py(hy));
   for(const p of path)g.lineTo(px(p.x),py(p.y));
   g.lineJoin='round';g.lineCap='round';g.strokeStyle='#193c35';g.lineWidth=19;g.stroke();
   g.strokeStyle='#ffe18a';g.lineWidth=10;g.stroke();
  }
  function dot(x,y,r,color){
   g.beginPath();g.arc(px(x),py(y),r,0,2*PI);g.fillStyle=color;g.fill();g.strokeStyle='#fff4cc';g.lineWidth=5;g.stroke();
  }
  if(!zoom||cave){
   g.textAlign='center';g.font='bold 34px system-ui';g.lineJoin='round';
   for(const d of stops){
    const x=px(d.x),y=py(d.y);
    if(x<0||y<0||x>c.width||y>c.height)continue;
    if(d.entrance){
     g.beginPath();g.moveTo(x,y-23);g.lineTo(x-22,y+16);g.lineTo(x+22,y+16);g.closePath();
     g.fillStyle='#403052';g.fill();g.lineWidth=5;g.strokeStyle='#ffdd8a';g.stroke();continue;
    }
    dot(d.x,d.y,16,'#174637');
    const space=g.measureText(d.label).width/2+12;
    const crowded=stops.some(p=>p.entrance&&Math.abs(px(p.x)-x)<space&&y-py(p.y)>0&&y-py(p.y)<85);
    const tx=clamp(x,space,c.width-space),ty=y<65||crowded?y+55:y-30;
    g.strokeStyle='#173e39';g.lineWidth=12;g.strokeText(d.label,tx,ty);g.fillStyle='#fff8de';g.fillText(d.label,tx,ty);
   }
  }else if(town){
   for(const h of town.houses)if(h.kind)dot(h.door.x,h.door.y,12,h.roof);
  }
  if(chosen)dot(chosen.x,chosen.y,22,'#dd4535');
  dot(hx,hy,16,'#09cbd8');
  controls.forEach((b,i)=>b.setAttribute('aria-pressed',zoom===!!i));
  for(const [b,d] of buttons)b.setAttribute('aria-pressed',d.x===chosen?.x&&d.y===chosen?.y);
  info.textContent=chosen?chosen.label+' · '+(path?path.length+(path.length===1?' Schritt':' Schritte'):'Kein Weg gefunden'):cave?'Wähle ein Ziel. Tippe vor Ort auf die Treppe oder Truhe.':'Türkis zeigt dich. Wähle einen Ort oder tippe auf die Karte.';
  start.hidden=!chosen;start.disabled=!path;start.textContent=rooms.active?'Haus verlassen und loslaufen':chosen?.house?'Zum Haus und hinein':'Loslaufen';
 }
 c.onclick=e=>{
  const r=c.getBoundingClientRect(),{x0,y0,k}=view;
  const x=Math.floor(x0+(e.clientX-r.left)*c.width/r.width/k),y=Math.floor(y0+(e.clientY-r.top)*c.height/r.height/k);
  const townHouse=zoom&&town?.houses.find(h=>x>=h.x&&x<h.x+h.w&&y>=h.y&&y<=h.door.y);
  const dist=d=>Math.hypot(x-d.x,y-d.y)*k;
  const stop=stops.filter(d=>dist(d)<45).sort((a,b)=>dist(a)-dist(b))[0];
  if(townHouse)chosen={...townHouse.door,label:townHouse.name||'Wohnhaus',house:townHouse};
  else if(stop)chosen=stop;
  else{
   const path=plan({x,y});
   chosen=path?{...(path.at(-1)||{x:hx,y:hy}),label:'Wegpunkt'}:null;
  }
  paint();if(!chosen)info.textContent='Kein Weg gefunden. Tippe auf ein anderes Feld.';
 };
 paint();
}
