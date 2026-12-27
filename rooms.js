'use strict';
// Tile coordinates in the cutaway renders. The exterior position always
// remains at the threshold, including when a room is restored after a reload.
function createRooms(state,save,visit,drawMon,network){
 const plans=[
  ['Heilhaus','Lina',4,3],['Laden','Mira',4,3],
  ['Wohnhaus','Taler',5,5,'oak'],['Wohnhaus','Theo',3,4],
  ['Wohnhaus','Fangsteine',2,6,'south'],['Ankauf','Bodo',4,3],['Arena','',4,3]
 ];
 const images=[],indoor=$('indoors'),action=$('interact');
 let pending=null,id=-1,person=null,player=null,path=[],event=null,unit=1,left=0,top=0;
 const hasTarget=()=>person&&!state.gifts.includes(person.gift);
 function load(i){
  if(!images[i]){
   const img=images[i]=i===6?ArenaArt.image('room6'):photo('room'+i);
   if(i===6)ArenaArt.image('leaders');
   img.addEventListener('error',()=>{
    if(images[i]!==img)return;
    images[i]=null;
    if(pending?.id===i){cancel();message('Das Haus konnte nicht geladen werden. Tippe erneut darauf.')}
   });
  }
  return images[i];
 }
 function cancel(){pending=null}
 let local=null;
 function plan(h){
  const home=MW.houses.indexOf(h);
  return home>=0?home:({heal:0,shop:1,collector:5,arena:6})[h.kind]??3;
 }
 function outside(x,y){
  const u=(x-X)/S,v=(y-Y)/S;
  const h=MW.housesIn(Math.floor(u)-1,Math.floor(v/sy)-2,Math.ceil(u)+1,Math.ceil(v/sy)+7).find(h=>{
   const dx=Math.abs(u-h.x-h.w/2),dy=v-(h.y+h.h)*sy;
   return dx<h.w/2+.1&&dy>=-h.h*sy-2.22&&dy<.46;
  });
  if(!h)return false;
  enter(h);return true;
 }
 function enter(which,auto=false){
  const h=typeof which==='number'?MW.houses[which]:which;
  const i=plan(h),d=h.door;
  if(go(d.x,d.y,auto)){
   pending={id:i,h};load(i);if(!auto)message('Zum Haus · '+plans[i][0]);return true;
  }
  return false;
 }
 function restore(){
  const r=state.inside;
  if(!Array.isArray(r)||r.length!==3)return false;
  const [i,x,y]=r,u=Math.floor(hero.x),v=Math.floor(hero.y);
  const h=MW.housesIn(u,v-1,u,v).find(h=>h.door.x===u&&h.door.y===v);
  if(!h||i!==plan(h))return false;
  pending={id:i,x,y,h};load(i);return true;
 }
 function arrive(){
  if(!pending)return false;
  const i=pending.id,d=pending.h.door;
  if(hero.x!==d.x+.5||hero.y!==d.y+.5){cancel();return false}
  if(!images[i]?.naturalWidth)return false;
  id=i;
  const [label,defaultName,x,y,gift]=plans[id];
  const town=MW.settlementAt(d.x,d.y);
  const unlocked=id===0&&network.learn(town);
  local=id===6?town:town&&id!==5?town.npcs.find(n=>n.role===(id===0?'healer':id===1?'merchant':'villager')):null;
  const leader=id===6?Adventure.arenaFor(town,MW.hash):null;
  const name=leader?.leader||local?.name||defaultName;
  person={name,leader,x:x+.5,y:y+.5,gift};
  player={x:4.5,y:6.5,walk:0,dir:2};
  if(free(pending.x,pending.y)){player.x=pending.x+.5;player.y=pending.y+.5}
  cancel();quiet();
  document.body.classList.add('inside');indoor.hidden=false;
  $('place').textContent=label;
  canvas.setAttribute('aria-label',label+' erkunden. Zum Verlassen die Treppe antippen.');
  action.textContent=leader?'Mit '+name.split(' ').at(-1)+' reden':gift?'Einsammeln':'Mit '+name+' reden';
  updateActions();remember();
  if(unlocked)message('Schnellreise · '+town.name+' freigeschaltet');
  return true;
 }
 function updateActions(){
  action.hidden=!hasTarget();
  indoor.querySelector('.line').hidden=action.hidden;
 }
 function remember(){
  state.inside=[id,Math.floor(player.x),Math.floor(player.y)];save();
 }
 function resetOutside(){
  cancel();id=-1;path=[];event=null;state.inside=null;
  indoor.hidden=true;document.body.classList.remove('inside');
  $('place').textContent=locationName();canvas.setAttribute('aria-label',locationName()+' mit '+species[partnerKind][0]+' erkunden');
  hero.dir=0;follow.x=hero.x;follow.y=hero.y-.96;
  fox.x=hero.x;fox.y=hero.y+1;trail=[{x:fox.x,y:fox.y}];
  lastLight=-1;
 }
 function leaveRoom(){
  resetOutside();save();gameplay?.phone.onExit();
 }
 function free(x,y){
  if(!Number.isInteger(x)||!Number.isInteger(y))return false;
  if(x===4&&y===7)return true;
  if(y<3||y>6||x<1||x>7)return false;
  if(hasTarget()&&x===person.x-.5&&y===person.y-.5)return false;
  if(id===6)return x>=1&&x<=7;
  if(id===5)return y<5||x>=2&&x<=6;
  if(x===1||x===7)return false;
  if(id>=2&&(x===2&&(y===3||y===4)))return false;
  return true;
 }
 // Only orthogonal steps. Redirect a tap mid-stride at the next tile center.
 function walkTo(x,y,after=null){
  const target=after==='talk';
  if(!target&&!free(x,y))return;
  const start=path[0]||player;
  const q=[{x:Math.floor(start.x),y:Math.floor(start.y),steps:[]}],seen=new Set();
  for(let i=0;i<q.length;i++){
   const p=q[i],key=p.x+10*p.y;
   if(seen.has(key))continue;
   seen.add(key);
   const distance=Math.abs(p.x-x)+Math.abs(p.y-y);
   const facing=target&&!person.gift&&p.x===x&&p.y===y+2;
   if(facing||distance<=(target?1:0)){
    path=path.slice(0,1).concat(p.steps);event=after;
    if(!path.length)finish();
    return;
   }
   for(const [a,b] of [[0,1],[0,-1],[1,0],[-1,0]]){
    const u=p.x+a,v=p.y+b;
    if(free(u,v))q.push({x:u,y:v,steps:p.steps.concat({x:u+.5,y:v+.5})});
   }
  }
 }
 function finish(){
  const complete=event;event=null;
  if(complete==='exit'){leaveRoom();return}
  remember();
  if(complete==='talk'&&hasTarget()){
   player.dir=person.y<player.y?2:person.y>player.y?0:person.x<player.x?-1:1;
   visit(id,local);updateActions();
  }
 }
 function move(dt){
  let budget=dt*3.85;
  while(path.length&&budget>0){
   const dest=path[0];budget=step(player,dest,budget);
   if(Math.hypot(player.x-dest.x,player.y-dest.y)<.00001){
    path.shift();if(!path.length)finish();
   }
  }
 }
 function interact(){if(hasTarget())walkTo(person.x-.5,person.y-.5,'talk')}
 function exit(){walkTo(4,7,'exit')}
 action.onclick=interact;$('exitHouse').onclick=exit;
 function tap(x,y){
  const u=(x-left)/unit-.5,v=(y-top)/unit;
  if(v>=8.17&&Math.abs(u-4.5)<1.36){exit();return}
  const ground=(v-2.69)/sy;
  if(hasTarget()&&Math.abs(u-person.x)<.75&&ground>=person.y-(person.gift?1.42:2.08)&&ground<=person.y+.22){interact();return}
  if(id===5&&v>2.65&&v<4.55&&u>=.25&&u<8.75){interact();return}
  walkTo(Math.floor(u),Math.floor(ground));
 }
 function key(dir,key){
  if(key==='Escape')return exit();
  if(key==='Enter')return interact();
  const p=path[0]||player,x=Math.floor(p.x)+dir[0],y=Math.floor(p.y)+dir[1];
  if(x===4&&y===7)return exit();
  if(hasTarget()&&person.x===x+.5&&person.y===y+.5)return interact();
  walkTo(x,y);
 }
 function figure(m,human,t){
  const u=m.x+.5,v=2.69+sy*m.y;
  let sheet,row,col,size;
  if(human){
   [sheet,row]=costume(look,Math.abs(m.dir));col=path.length?Math.floor(m.walk*2)%8:0;size=2.83;
  }else if(local&&id!==6){
   [sheet,row,col]=npcFrame(id<2?id+1:3,local);size=local.name==='Kind'?1.83:2.42;
  }else if(id===6){
   sheet=ArenaArt.image('leaders');row=0;col=person.leader.portrait;size=2.68;
  }else{
   sheet=id<2?actors:wardrobe;row=id<2?6:9;col=[1,2,0,1,0,0][id];size=2.42;
  }
  ctx.save();ctx.translate(u,v);
  ellipse(0,0,size*.19,.14,'#29161855');
  if(human){
   ctx.strokeStyle='#ffecac';ctx.lineWidth=.043;ctx.beginPath();ctx.ellipse(0,0,.53,.225,0,0,2*PI);ctx.stroke();
  }
  if(m.dir===-1)ctx.scale(-1,1);
  const height=size*(1+.012*sin(t*3+u));
  if(sheet.naturalWidth)ctx.drawImage(sheet,col*240+2,row*240+2,236,236,-size*.5,-height*.766,size,height);
  ctx.restore();
 }
 function draw(t){
  unit=Math.min(W/10,H/(H<=460?10.4:11.6),89);
  left=(W-unit*10)/2;top=(H-unit*10)/2;
  ctx.clearRect(0,0,W,H);ctx.save();ctx.translate(left,top);ctx.scale(unit,unit);
  ctx.drawImage(images[id],0,0,10,10);
  if(!minimal&&mode!==0){
   for(const x of [3.69,6.31])glow(x,1.83,.77+.042*sin(t*4+x),'#ffbc4359');
   for(let j=0;j<14;j++){
    const u=rand(j+398),v=(rand(j+104)+t*.045)%1;
    ellipse(1+8*u+.21*sin(j+t),2+v*6,.024,.024,'rgba(255,244,183,'+(.55*sin(v*PI))+')');
   }
  }
  if(id===5)state.exhibits.forEach((m,j)=>{
   const x=[2.09,5,7.91][j>>1]+(j%2 ? .46 : -.46);
   drawMon(ctx,m,0,x-.68,2.38,1.36);
  });
  const dest=path.at(-1);
  if(dest)ellipse(dest.x+.5,2.69+sy*dest.y,.23,.12,'#fff5b4');
  if(hasTarget()&&person.gift){
   const x=person.x+.5,y=2.69+sy*person.y-.46+sin(t*3)*.07;
   glow(x,y,.76,'#ffe074aa');ellipse(x,y,.266,.29,'#905223');ellipse(x,y-.04,.24,.254,'#ffdf67');
   if(id===4){ctx.fillStyle='#459f8b';ctx.save();ctx.translate(x,y-.04);ctx.rotate(PI/4);ctx.fillRect(-.14,-.14,.28,.28);ctx.restore()}
   else ellipse(x,y-.04,.141,.161,'#e39628');
  }
  const figures=hasTarget()&&!person.gift?[player,person]:[player];
  figures.sort((a,b)=>a.y-b.y).forEach(f=>figure(f,f===player,t));
  ctx.strokeStyle='#fff9c6';ctx.lineWidth=.078;ctx.lineCap='round';ctx.beginPath();
  const y=9.16+.047*sin(3*t);ctx.moveTo(4.72,y);ctx.lineTo(5,y+.2);ctx.lineTo(5.28,y);ctx.stroke();
  ctx.restore();
 }
 function anchor(){return [left+(player.x+.5)*unit,top+(2.69+sy*player.y)*unit,unit]}
 return {resetOutside,anchor,get active(){return id>=0},get moving(){return path.length>0},restore,cancel,arrive,outside,enter,exit,move,draw,tap,key};
}
