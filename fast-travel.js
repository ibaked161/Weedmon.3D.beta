'use strict';
// Store stable settlement IDs. Rebuild the label and door from the same
// generator as the map, never teleport to coordinates supplied by a save.
function healerNetwork(s,w){
 function place(town){
  const house=(town?town.houses:w.houses).find(h=>h.kind==='heal');
  const npc=(town?town.npcs:w.npcs).find(n=>n.role==='healer');
  return {key:town?.key||'home',name:town?.name||'Sonnenruh',healer:npc.name,house,...house.door};
 }
 const sites=new Map([['home',place(null)]]);
 function add(town){
  if(!town||sites.has(town.key))return false;
  const h=place(town);
  if(!w.walk(h.x,h.y))return false;
  sites.set(h.key,h);return true;
 }
 if(Array.isArray(s.healers))for(const id of s.healers){
  const match=typeof id==='string'&&/^s(-?\d{1,6}),(-?\d{1,6})$/.exec(id);
  if(match)add(w.settlement(+match[1],+match[2]));
 }
 s.healers=[...sites.keys()];
 function learn(town){
  if(!add(town))return false;
  s.healers.push(town.key);return true;
 }
 function sorted(x,y){
  return [...sites.values()].map(h=>({...h,d:Math.round(Math.hypot(x-h.x,y-h.y))})).sort((a,b)=>a.d-b.d);
 }
 return {place,learn,sorted,get:key=>sites.get(key)};
}
if(typeof module!=='undefined')module.exports=healerNetwork;

function createFastTravel({s,network,save,screen,close,button,el,box}){
 const shield=$('warp'),layer=shield.querySelector('canvas'),g=layer.getContext('2d');
 let trip=null;
 shield.oncancel=e=>e.preventDefault();
 function atDoor(){
  if(rooms.active&&s.inside?.[0]!==0)return null;
  const x=Math.floor(hero.x),y=Math.floor(hero.y);
  const h=network.place(MW.settlementAt(x,y));
  return h.x===x&&h.y===y?network.get(h.key):null;
 }
 function menu(here=atDoor(),back=null){
  screen(here?'Heilhaus · '+here.name:'Heilhäuser · '+s.healers.length+' bekannt','Schnellreise',false,!!back);
  $('appBack').hidden=!back;$('appBack').onclick=back;
  if(MW.isCave(hero.x,hero.y)){
   el('p','guideHint','Verlasse die Höhle und besuche ein Heilhaus, um zu reisen.');return;
  }
  const x=Math.floor(hero.x),y=Math.floor(hero.y);
  const options=network.sorted(x,y).filter(h=>h.key!==here?.key);
  const hint=here?(options.length?'Wähle ein Ziel. Die Reise ist kostenlos.':'Besuche ein weiteres Heilhaus, um die erste Verbindung freizuschalten.'):'Die Schnellreise startet bei einem Heiler. Betritt ein Heilhaus oder sprich draußen mit dem Heiler.';
  el('p','guideHint',hint);
  function walk(h){
   gameplay.phone.world({x:h.x,y:h.y,house:h.house,label:'Heilhaus · '+h.name},()=>menu(here,back));
  }
  if(!here){
   const {x:u,y:v}=MW.nearestHeal(x,y).door;
   const near=network.place(MW.settlementAt(u,v));
   button('Zum Heilhaus in '+near.name,()=>walk(near),'wide main').id='walkToHealer';
  }
  if(options.length)el('div','caption',here?'Freigeschaltete Ziele':'Bekannte Heilhäuser');
  for(const h of options){
   const b=box('box row fastRow'),info=box('',b);
   el('b','',h.name,info);
   el('small','',h.healer+' · '+h.d+' Felder',info);
   if(here){
    const go=button('Reisen',()=>start(here.key,h.key),'main',b);
    go.dataset.flyTo=h.key;go.setAttribute('aria-label','Reisen nach '+h.name);
   }
  }
  const choices=regionalStops(x,y).map(d=>d.settlement).filter(t=>t&&!network.get(t.key));
  if(choices.length){
   el('div','caption','Neue Ziele zu Fuß entdecken');
   for(const t of choices){
    const h=network.place(t);
    const b=button(h.name,()=>walk(h),'wide gymRoute',undefined,false,'Weg anzeigen  ›');
    b.dataset.walkHealer=h.key;
   }
  }
 }
 function start(from,to){
  const h=network.get(to);
  if(trip||s.battle||!network.get(from)||!h||from===to||!MW.walk(h.x,h.y))return;
  trip={h,time:performance.now(),arrived:false};
  close();quiet();
  if(minimal||matchMedia('(prefers-reduced-motion: reduce)').matches){finish();return}
  shield.setAttribute('aria-label','Schnellreise nach '+h.name);
  shield.showModal();paint(0);
 }
 function arrive(){
  if(trip.arrived)return;
  trip.arrived=true;
  const {x,y}=trip.h;
  route=[];next=null;tour=false;marker=null;arrival=null;
  gameplay.phone.forgetRoute();
  if(s.ride==='fly')s.ride=null;
  hero.x=x+.5;hero.y=y+.5;hero.walk=0;
  rooms.resetOutside();
  save();move(0);draw(minimal?0:performance.now()/1000);
 }
 function finish(){
  if(!trip)return;
  arrive();
  const name=trip.h.name;trip=null;
  if(shield.open)shield.close();
  last=0;message('Angekommen · '+name,3200);
 }
 function paint(ms){
  const ratio=Math.min(2,dpr);
  if(layer.width!==Math.round(W*ratio)||layer.height!==Math.round(H*ratio)){
   layer.width=Math.round(W*ratio);layer.height=Math.round(H*ratio);
  }
  g.setTransform(ratio,0,0,ratio,0,0);g.clearRect(0,0,W,H);
  const leaving=ms<360,p=leaving?ms/360:clamp((ms-410)/390,0,1);
  const ease=p*p*(3-2*p),power=sin(PI*p);
  g.fillStyle='rgba(10,31,42,'+(leaving?ease:1-ease)+')';g.fillRect(0,0,W,H);
  if(power<.001)return;
  const [x,y,size]=rooms.active?rooms.anchor():[X+hero.x*S,Y+hero.y*S*sy,S];
  g.save();g.translate(x,y);g.scale(size,size);
  const light=g.createRadialGradient(0,-.55,0,0,-.55,1.9);
  light.addColorStop(0,'#c0ffefaa');light.addColorStop(.48,'#45e7c86b');light.addColorStop(1,'#29cdb000');
  g.fillStyle=light;g.globalAlpha=power;g.fillRect(-2,-2.6,4,4);
  for(let i=0;i<2;i++){
   const r=.51+.98*p+.27*i;
   g.strokeStyle=i?'#9fffe666':'#9fffe6';g.lineWidth=.066;
   g.beginPath();g.ellipse(0,0,r,r*.34,0,0,2*PI);g.stroke();
  }
  for(let i=0;i<15;i++){
   const a=i*2.39996+p*2.7,r=.5+i%4*.19+p*.39;
   g.fillStyle=i%3?'#86f3d9':'#efffff';
   g.beginPath();g.arc(cos(a)*r,-.15-i%5*.19-p*1.7+sin(a)*r*.24,i%4?.043:.079,0,2*PI);g.fill();
  }
  g.restore();
 }
 function tick(now){
  if(!trip)return;
  const ms=Math.max(0,now-trip.time);
  if(ms>=800){finish();return}
  if(ms>=360&&!trip.arrived){paint(360);arrive();return}
  paint(ms);
 }
 return {menu,tick,finish,get active(){return !!trip}};
}
