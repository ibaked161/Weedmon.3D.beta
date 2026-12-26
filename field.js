'use strict';
// The authoritative coordinate and obstacle kind always come from the world generator.
function createField(A,W){
 const level=12;
 const rules={
  cut:{title:'Dickicht',move:'Zerschneiden',types:['Natur','Insekt'],icon:0,colors:['#a4e757','#307e3a','#fff490']},
  smash:{title:'Rissiger Fels',move:'Zertrümmern',types:['Stein','Eis'],icon:8,colors:['#cbbecf','#817893','#ffb759']},
  burn:{title:'Dornenranken',move:'Verbrennen',types:['Feuer','Elektro'],icon:16,colors:['#ff622a','#ffe24c','#faad44']}
 };
 const items={
  gold:['Taler',24],stones:['Fangstein',26],super:['Superstein',27],
  superpotion:['Supertrank',28,'Füllt alle KP auf.'],
  revive:['Beleber',29,'Weckt ein erschöpftes Mon mit der Hälfte seiner KP auf.'],
  sternbonbon:['Sternbonbon',30,'Erhöht das Level um eins und füllt alle KP auf.'],
  freundkeks:['Freundschaftskeks',31,'Erhöht die Freundschaft um 40 Punkte.']
 };
 const usable=Object.keys(items).filter(k=>items[k][2]);
 const key=q=>'sec:'+q.id;
 const opened=(s,q)=>s.treasure.includes(key(q));
 const cleared=(s,q)=>s.cleared.includes(q.id);
 function restore(s){
  if(!Array.isArray(s.treasure))s.treasure=[];
  const ids=new Set(Array.isArray(s.cleared)?s.cleared:[]);
  for(const k of s.treasure)if(typeof k==='string'&&k.startsWith('sec:'))ids.add(k.slice(4));
  s.cleared=[...ids].filter(k=>typeof k==='string'&&/^s-?\d+,-?\d+$/.test(k));
  W.setClearedSecrets(s.cleared);
  for(const k of usable)if(!Number.isInteger(s[k])||s[k]<0||s[k]>420)s[k]=0;
 }
 function helper(s,kind){
  const rule=rules[kind];
  if(!rule)return null;
  let best=null;
  for(const m of s.team)if(m.hp&&m.level>=level&&rule.types.includes(A.stats[m.id][0])&&(!best||m.level>best.level))best=m;
  return best;
 }
 function closeEnough(s,q,radius){
  const [x,y]=s.position,source=W.cell(q.x,q.y).secret;
  return !s.battle&&!s.inside&&source?.id===q.id&&source.kind===q.kind&&source.x===q.x&&source.y===q.y&&
   Math.max(Math.abs(x-q.x),Math.abs(y-q.y))<=radius&&W.passable(x,y,s.ride==='fly'?'fly':'walk');
 }
 function clear(s,q){
  if(cleared(s,q)||!closeEnough(s,q,2)||!helper(s,q.kind))return false;
  s.cleared.push(q.id);W.setClearedSecrets(s.cleared);return true;
 }
 function loot(q){
  const h=[...key(q)].reduce((a,c)=>Math.imul(a^c.charCodeAt(0),16777619)>>>0,2166136261);
  const pool=[['superpotion',2],['super',3],['revive',2],['freundkeks',1],['sternbonbon',1]];
  const reward={gold:150+(A.wildLevel(q.x,q.y,0)+4)*14+(h%7)*25,stones:3};
  for(let i=0;i<2;i++){
   const [id,n]=pool[(h>>>(i*5))%pool.length];reward[id]=(reward[id]||0)+n;
  }
  return reward;
 }
 function open(s,q){
  if(!cleared(s,q)||opened(s,q)||!closeEnough(s,q,1))return null;
  const reward=loot(q);
  for(const [id,n] of Object.entries(reward)){
   const add=id==='gold'?n:Math.min(n,Math.max(0,420-s[id]));
   s[id]+=add;reward[id]=add;
  }
  s.treasure.push(key(q));return reward;
 }
 const friend=m=>Math.max(0,Math.min(m.friend|0,255));
 function allowed(id,m){
  switch(id){
   case 'revive':return m.hp===0;
   case 'superpotion':return m.hp>0&&m.hp<A.max(m);
   case 'sternbonbon':return m.hp>0&&m.level<250;
   case 'freundkeks':return friend(m)<255;
   default:return false;
  }
 }
 function use(s,id,m){
  if(s.battle||!(s[id]>0)||!s.team.includes(m)&&!s.reserve.includes(m)||!allowed(id,m))return false;
  if(id==='freundkeks')m.friend=Math.min(255,friend(m)+40);
  else if(id==='revive')m.hp=Math.ceil(A.max(m)/2);
  else{
   // Collected EP stay below the higher threshold of the next level.
   if(id==='sternbonbon')m.level++;
   m.hp=A.max(m);
  }
  s[id]--;return true;
 }
 return {level,rules,items,usable,opened,cleared,restore,helper,clear,loot,open,allowed,use,friend};
}
if(typeof module!=='undefined')module.exports=createField;

function createHunt({s,page,world,save,close,art,button,box,el,name,drawMon,vitals,bag}){
 const F=field;
 const count=()=>s.treasure.filter(k=>typeof k==='string'&&k.startsWith('sec:')).length;
 const region=q=>MW.region(q.x,q.y);
 const needs=rule=>rule.types.join(' oder ')+' · ab Lv. '+F.level;
 function icon(parent,index){
  const g=art(parent,164);
  g.drawImage(treasureArt,index%8*192+14,Math.floor(index/8)*192+12,164,164,0,0,164,164);
 }
 function approach(q){
  // Aim for an unblocked tile beside the ring, or beside the chest after clearing it.
  const radius=F.cleared(s,q)?1:2,spots=[];
  for(let i=-radius;i<=radius;i++)for(let j=-radius;j<=radius;j++){
   if(Math.max(Math.abs(i),Math.abs(j))!==radius)continue;
   const x=q.x+i,y=q.y+j;
   if(MW.walk(x,y))spots.push({x,y,dist:Math.hypot(hero.x-x-.5,hero.y-y-.5)});
  }
  spots.sort((a,b)=>a.dist-b.dist);
  for(const spot of spots){
   const path=pathTo(spot.x,spot.y);
   if(path)return {...spot,label:'Schatz · '+region(q),secret:q};
  }
  return null;
 }
 function list(note=''){
  page('Schatzsuche',undefined,count()+(count()===1?' Truhe geöffnet':' Truhen geöffnet'));
  if(MW.isCave(hero.x,hero.y)){el('p','guideHint','Außerhalb der Höhle findest du versteckte Truhen.');return}
  el('p','guideHint',note||'Wähle einen Fundort und starte die Route. Tippe vor Ort auf das Hindernis und danach auf die Truhe.');
  const x=Math.floor(hero.x),y=Math.floor(hero.y),r=245;
  const near=MW.secretsIn(x-r,y-r,x+r,y+r).filter(q=>!F.opened(s,q));
  const dist=q=>Math.hypot(q.x-x,q.y-y);
  near.sort((a,b)=>dist(a)-dist(b));
  const picks=new Set(near.slice(0,3));
  for(const k in F.rules){
   const first=near.find(q=>q.kind===k&&!F.cleared(s,q));
   if(first)picks.add(first);
  }
  for(const q of near.filter(q=>picks.has(q)||F.cleared(s,q))){
   const rule=F.rules[q.kind],m=F.helper(s,q.kind),free=F.cleared(s,q);
   const b=button('',()=>{
    const dest=approach(q);
    if(dest)world(dest,list);
    else list('Von hier gibt es keinen direkten Weg. Probiere einen anderen Ausgangspunkt.');
   },'wide row findSpot');
   b.dataset.secret=q.id;icon(b,free?4:rule.icon);
   const text=box('',b);
   el('b','',region(q)+' · '+Math.round(dist(q))+' Felder',text);
   el('small','',free?'Weg frei · Truhe öffnen':rule.title+' · '+rule.move,text);
   el('small',m||free?'readySkill':'',free?'Schatz wartet':m?name(m)+' · Lv. '+m.level:needs(rule),text);
   el('span','','›',b);
  }
  if(!near.length)el('p','guideHint','Hier gibt es keine ungeöffneten Truhen mehr. Suche in einer anderen Region.');
 }
 function inspect(q){
  if(F.opened(s,q)){message('Diese Truhe ist leer.');return}
  const dest=approach(q);
  if(!dest){message('Kein freier Zugang zur Truhe.');return}
  go(dest.x,dest.y,false,()=>{
   save();
   if(F.cleared(s,q))return prize(q);
   const rule=F.rules[q.kind],m=F.helper(s,q.kind);
   page(rule.title,null,'Versteckte Truhe · '+region(q));
   const strip=box('fieldScene');
   if(m){drawMon(art(strip,180),m,0,0,0,180);el('span','','›',strip)}
   icon(strip,rule.icon);el('span','','›',strip);icon(strip,4);
   el('b','',needs(rule));
   if(m){
    el('p','guideHint',name(m)+' auf Level '+m.level+' kann den Weg zur Truhe freimachen.');
    button(rule.move,()=>{
     if(!F.clear(s,q))return;
     save();close();land.reveal(q);
     message('Weg frei! Tippe auf die Truhe.');
    },'wide main').id='clearField';
   }else{
    el('p','guideHint','Für „'+rule.move+'“ brauchst du ein gesundes Mon des passenden Typs im Team. Mons in der Reserve können hier nicht helfen.');
    button('Weitere Fundorte',()=>list(),'wide main');
   }
   button('Zurück zur Welt',close);
  });
 }
 function prize(q){
  const reward=F.open(s,q);
  if(!reward){message('Diese Truhe kann gerade nicht geöffnet werden.');return}
  save();land.openChest(q);
  page('Schatz gefunden!',null,region(q)+' · '+count()+'. Truhe');
  const top=box('fieldScene prizeArt');icon(top,5);
  const grid=box('lootGrid'),expected=F.loot(q);
  const plural={stones:'Fangsteine',super:'Supersteine',superpotion:'Supertränke',freundkeks:'Freundschaftskekse',sternbonbon:'Sternbonbons'};
  for(const [id,n] of Object.entries(reward)){
   const tile=box('box row',grid);icon(tile,F.items[id][1]);
   el('span','',n>1&&plural[id]||F.items[id][0],tile);
   el('b','',n?'+'+n:'Voll',tile);
  }
  if(Object.keys(reward).some(k=>reward[k]<expected[k]))el('p','guideHint','Deine Tasche fasst bis zu 420 Stück pro Gegenstand. Überschüsse verfallen.');
  button('Tasche öffnen',()=>bag(),'wide main');
  button('Weiter erkunden',close);
 }
 function inventory(){
  const found=F.usable.filter(id=>s[id]);
  if(!found.length)return;
  el('div','caption','Schatzfunde');
  for(const id of found){
   const b=button('',()=>choose(id),'wide row findSpot');
   b.dataset.item=id;icon(b,F.items[id][1]);
   const t=box('',b);el('b','',F.items[id][0]+' × '+s[id],t);el('small','',F.items[id][2],t);el('span','','›',b);
  }
 }
 function choose(id){
  page(F.items[id][0],()=>bag(),'Tasche · '+s[id]+' verfügbar');
  el('p','guideHint',F.items[id][2]+' Wähle ein Mon aus.');
  for(const [title,group] of [['Team',s.team],['Reserve',s.reserve]]){
   if(!group.length)continue;
   el('div','caption',title);
   for(const m of group){
    const row=box('box row member');drawMon(art(row),m);
    const copy=box('',row);el('b','',name(m),copy);el('small','',vitals(m),copy);
    if(id==='freundkeks')el('small','','Freundschaft · '+F.friend(m)+' / 255',copy);
    button('Geben',()=>{
     if(!F.use(s,id,m))return;
     save();
     const status=id==='freundkeks'?'Freundschaft '+m.friend+' / 255':vitals(m);
     bag(name(m)+' · '+status+(Adventure.canEvolve(m)?' · Entwicklung im Team möglich':''));
    },'dose',row,!F.allowed(id,m));
   }
  }
 }
 return {list,count,inspect,inventory};
}
