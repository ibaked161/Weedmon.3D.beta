'use strict';
// The phone shares the team's dialog. The map projects the same orthographic
// image as preview.js, including the vertical foreshortening of the ground.
function createPhone({s,fast,save,screen,close,el,box,button,art,drawMon,health,vitals,name,objective,titles,resting}){
 const A=Adventure,back=$('appBack'),trip=$('trip'),resume=$('resume');
 const places=MW.houses.map((h,i)=>({...h.door,house:i,label:['Heilhaus','Laden','Westhaus','Bei Theo','Südhaus','Ankauf'][i]}));
 const ruben={x:112,y:125,label:'Ruben'},bridge={x:141,y:127,label:'Silberflussbrücke'};
 places.push(ruben,bridge);
 const insideMap=(x,y)=>Number.isInteger(x)&&Number.isInteger(y)&&x>=96&&x<=151&&y>=112&&y<=142;
 function at(x,y){
  const stop=places.find(d=>d.x===x&&d.y===y);
  if(stop)return stop;
  if(MW.cell(x,y).object==='cave')return {x,y,label:'Höhleneingang',entrance:true};
  const h=MW.settlementAt(x,y)?.houses.find(h=>h.door.x===x&&h.door.y===y);
  if(h)return {x,y,label:h.name||'Wohnhaus',house:h};
  return regionalStops(Math.floor(hero.x),Math.floor(hero.y)).find(d=>d.x===x&&d.y===y)||{x,y,label:'Wegpunkt'};
 }
 const owned=id=>id==='leafenn'||s.guide[id].caught>0||s.guide[id].evolved>0;
 const known=id=>owned(id)||s.guide[id].fought>0;
 const found=()=>A.ids.filter(known).length;
 let target=null,walking=false,afterExit=false;
 if(Array.isArray(s.waypoint)&&s.waypoint.length===2&&s.waypoint.every(Number.isSafeInteger)&&MW.passable(...s.waypoint,s.ride==='fly'?'fly':s.team.some(m=>m.hp&&skills(m.id).includes('swim'))?'swim':'walk'))target=at(...s.waypoint);
 else delete s.waypoint;
 function page(title,parent=home,kicker='Mein Handy'){
  screen(kicker,title);
  back.hidden=!parent;back.onclick=parent;
 }
 const glyphs={
  fast:'M5 6h14m-5-4 5 4-5 4M19 18H5m5-4-5 4 5 4',
  treasure:'M3 11V8a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4v3M3 11v9h18v-9h-7m-4 0H3m7-2h4v5h-4zm-4-4v6m12-6v6',
  medals:'M7 3h10v6a5 5 0 0 1-10 0ZM7 5H3v2q0 5 5 5M17 5h4v2q0 5-5 5M12 14v5M7 21h10',
  map:'M2 5l7-3 6 3 7-3v17l-7 3-6-3-7 3ZM9 2v17M15 5v17',
  guide:'M12 6Q7 2 2 4v15q5-2 10 2 5-4 10-2V4q-5-2-10 2Zm0 0v15M5 8l4 1M5 12l4 1M15 9l4-1M15 13l4-1',
  bag:'M5 10V7a7 5 0 0 1 14 0v3M4 10q0-3 4-3h8q4 0 4 3v9q0 3-3 3H7q-3 0-3-3ZM8 18v-4h8v4M10 10h4',
  tasks:'M5 3h14q2 0 2 2v11q0 2-2 2h-7l-6 4v-4H5q-2 0-2-2V5q0-2 2-2Zm3 7 3 3 5-6'
 };
 function icon(parent,id){
  const svg=document.createElementNS('http://www.w3.org/2000/svg','svg');
  const path=document.createElementNS(svg.namespaceURI,'path');
  svg.setAttribute('viewBox','0 0 24 24');svg.setAttribute('aria-hidden','true');
  path.setAttribute('d',glyphs[id]);svg.append(path);parent.append(svg);
 }
 function badge(){
  const due=s.quest<2&&A.progress(s)>=3+s.quest;
  $('phone').classList.toggle('reward',due);
  $('phone').setAttribute('aria-label',due?'Handy · Belohnung verfügbar':'Handy');
 }
 const hunt=createHunt({s,page,world,save,close,art,button,box,el,name,drawMon,vitals,bag});
 const medals=arenaBook({s,page,box,el,art,button,map});
 function home(){
  page('Mein Handy',null,locationName());
  const card=box('phoneCard'),g=art(card,720);g.canvas.height=238;
  const bg=night>.5&&dark.naturalWidth?dark:day;
  if(onSquare())g.drawImage(bg,hero.x>134?2260:460,390,1360,450,0,0,720,238);
  else{
   const tile=$('terrain'),h=Math.min(tile.height,tile.width/3);
   g.drawImage(tile,0,(tile.height-h)/2,tile.width,h,0,0,720,238);
  }
  const info=box('phoneUser',card),portrait=art(info,150),[sheet,row]=costume(look,0);
  portrait.drawImage(sheet,2,240*row+2,236,236,-49,-10,248,248);
  const copy=box('',info);el('b','',s.name||(look%2?'Trainerin':'Trainer'),copy);
  el('small','',s.gold+' Taler · '+s.wins+(s.wins===1?' Sieg':' Siege'),copy);
  const apps=box('apps');
  function app(key,title,desc,fn){
   const b=button('',fn,'app '+key,apps);b.id='app-'+key;
   icon(box('appIcon',b),key);el('b','',title,b);el('small','',desc,b);
  }
  app('map','Karte',target?.label||'Weltkarte & Ziele',()=>map());
  app('guide','Bestiarium',found()+' / '+A.ids.length+' entdeckt',guide);
  app('bag','Tasche',s.potions+(s.potions===1?' Heiltrank':' Heiltränke'),()=>bag());
  app('tasks','Aufgaben',s.quest+' / 2 erledigt',()=>tasks());
  app('medals','Orden',s.badges.length+' gewonnen',medals);
  app('treasure','Schatzsuche',hunt.count()+' geöffnet',()=>hunt.list());
  app('fast','Schnellreise',s.healers.length+(s.healers.length===1?' Heilhaus':' Heilhäuser'),()=>fast.menu(undefined,home));
  const task=button('',()=>tasks(),'wide phoneTask');
  const face=art(task);face.drawImage(actors,2,1442,236,236,-24,-17,168,168);
  const detail=box('',task);el('b','',titles[s.quest],detail);el('small','',objective(),detail);el('span','','›',task);
 }
 $('phone').onclick=home;

 function tasks(note=''){
  page('Aufgaben',home,'Ältester Ruben');
  if(note)el('p','status',note);
  const goals=['Gewinne drei Kämpfe gegen wilde Mons. Ein Fang zählt für die nächste Aufgabe.','Sammle vier verschiedene Arten in Team und Reserve. Dein Begleiter zählt mit.'];
  const prizes=['60 Taler und 2 Heiltränke','40 Taler und 3 Supersteine'];
  for(let i=0;i<2;i++){
   const done=i<s.quest,active=i===s.quest,q=box('box questCard');
   el('small','',done?'✓ Abgeschlossen':active?'Aktuell':'Danach',q);el('h3','',titles[i],q);
   el('p','',goals[i],q);
   if(active){
    const count=Math.min(A.progress(s),3+i),bar=box('hp',q);
    el('i','','',bar).style.width=(count/(3+i)*100)+'%';
    el('div','status',count+' / '+(3+i),q);
   }
   el('small','',prizes[i],q);
   if(active&&A.progress(s)>=3+i){
    button('Belohnung abholen',()=>{if(s.quest===i&&A.claim(s)){save();tasks('Erhalten · '+prizes[i])}},'wide main',q);
   }
  }
  button('Ruben auf der Karte zeigen',()=>map(ruben,()=>tasks()));
 }
 function pause(){walking=false;afterExit=false}
 function forgetRoute(){
  pause();target=null;delete s.waypoint;trip.hidden=true;
 }
 function clear(stop){
  if(stop&&walking){route=[];marker=null;tour=false;rooms.cancel()}
  forgetRoute();save();
 }
 function walk(){
  if(!target)return;
  afterExit=false;
  const ok=target.house!==undefined?rooms.enter(target.house,true):go(target.x,target.y,true);
  walking=!!ok;
  if(!ok)clear(false);
 }
 function navigate(dest){
  close();target=dest;s.waypoint=[dest.x,dest.y];save();
  if(rooms.active){afterExit=true;rooms.exit()}else walk();
 }
 function onExit(){if(afterExit)walk()}
 function arrived(){
  if(!target||hero.x!==target.x+.5||hero.y!==target.y+.5)return;
  const secret=target.secret,label=target.label,entrance=target.entrance,entering=target.house!==undefined&&walking;
  clear(false);
  if(secret){message('Tippe auf '+(field.cleared(s,secret)?'die Truhe':'das Hindernis')+'.');return}
  if(!entering)message(entrance?'Tippe auf den Höhleneingang':label+' erreicht');
 }
 $('clearTrip').onclick=()=>clear(true);
 resume.onclick=()=>{if(walking)map(target);else walk()};
 const tripText=resume.querySelector('span'),arrow=resume.querySelector('svg');
 function draw(t){
  if(!target){if(!trip.hidden)trip.hidden=true;return}
  trip.hidden=false;
  const x=target.x+.5,y=target.y+.5,dx=x-hero.x,dy=(y-hero.y)*sy;
  const count=route.length+(next?1:0);
  const title=target.label+' · '+(walking?count+(count===1?' Schritt':' Schritte'):'Weiter');
  if(tripText.textContent!==title)tripText.textContent=title;
  arrow.style.transform='rotate('+(Math.atan2(dy,dx)+PI/2)+'rad)';
  const cx=X+x*S,cy=Y+y*S*sy;
  ctx.save();
  if(walking){
   for(const p of route.slice(0,12)){
    ellipse(X+p.x*S,Y+p.y*S*sy,3.8,2.9,'#43291ea6');
    ellipse(X+p.x*S,Y+p.y*S*sy-1,2.8,2.1,'#ffec9b');
   }
  }
  if(cx>=0&&cx<=W&&cy>=0&&cy<=H){
   ctx.translate(cx,cy-13+2*sin(4*t));ctx.beginPath();ctx.moveTo(-8,-9);ctx.lineTo(8,-9);ctx.lineTo(0,1);ctx.closePath();
   ctx.fillStyle='#ffbc50';ctx.fill();ctx.strokeStyle='#553e24';ctx.lineWidth=2;ctx.stroke();
  }
  ctx.restore();
 }
 function plan(dest){
  const path=pathTo(dest.x,dest.y);
  if(!path)return null;
  return next?[{x:Math.floor(next.x),y:Math.floor(next.y)},...path]:path;
 }
 function world(initial=target,parent=home){
  drawAtlas({page,home:parent,el,box,button,art,initial,plan,navigate,hasWaypoint:!!target,
   local:()=>localMap(null,parent),clear:()=>{clear(true);world(null,parent)}});
 }
 function map(initial=target,parent=home){
  if(!onSquare()||initial&&!insideMap(initial.x,initial.y))return world(initial,parent);
  localMap(initial,parent);
 }
 function localMap(initial,parent){
  page('Karte',parent,'Sonnenruh · Silberfluss');
  let chosen=initial,view=initial?(initial.x<125?1:2):0;
  const views=[[93,62,'Alle'],[95,32,'Dorf'],[122,32,'Fluss']];
  const filters=box('mapFilters');
  const tabs=views.map((v,i)=>button(v[2],()=>{view=i;paint()},'',filters));
  filters.classList.add('localTabs');
  button('Weltkarte',()=>world(target,parent),'atlasLink',filters).id='worldMap';
  const g=art($('content'),960),c=g.canvas;c.id='areaMap';
  c.setAttribute('aria-label','Auf die Karte tippen oder unten ein Ziel wählen');
  const info=el('div','mapInfo');info.setAttribute('role','status');
  const start=button('Loslaufen',()=>navigate(chosen),'main wide');start.id='travel';
  const list=box('destinations');
  const controls=places.map(d=>button(d.label,()=>{chosen=d;view=d.x<125?1:2;paint()},'',list));
  if(target)button('Wegpunkt entfernen',()=>{clear(true);map(null,parent)},'wide');
  function paint(){
   const [x0,width]=views[view],k=c.width/width;c.height=Math.round(28*k);
   const px=x=>(x-x0)*k,py=y=>((y-127)*sy+14)*k;
   g.drawImage(day,(x0-93)*64,0,width*64,1792,0,0,c.width,c.height);
   const path=chosen?plan(chosen):null;
   if(path){
    g.beginPath();g.moveTo(px(hero.x),py(hero.y));
    for(const p of path)g.lineTo(px(p.x+.5),py(p.y+.5));
    g.strokeStyle='#34251ddb';g.lineJoin='round';g.lineWidth=14;g.stroke();
    g.strokeStyle='#ffe289';g.lineWidth=8;g.stroke();
   }
   function dot(x,y,r,fill,border='#fff8e0'){
    g.beginPath();g.arc(px(x),py(y),r,0,2*PI);g.fillStyle=fill;g.fill();g.strokeStyle=border;g.lineWidth=4;g.stroke();
   }
   for(const d of places)dot(d.x+.5,d.y+.5,view?13:9,'#183c33');
   dot(hero.x,hero.y,view?18:14,'#24bdda');
   if(chosen){
    const x=px(chosen.x+.5),y=py(chosen.y+.5);
    g.strokeStyle='#fff9de';g.fillStyle='#da4837';g.lineWidth=5;
    g.beginPath();g.moveTo(x,y);g.lineTo(x-23,y-38);g.arc(x,y-48,25,PI*.88,PI*2.12);g.closePath();g.fill();g.stroke();
    g.beginPath();g.arc(x,y-48,8,0,PI*2);g.fillStyle='#fff6d8';g.fill();
   }
   tabs.forEach((b,i)=>b.setAttribute('aria-pressed',i===view));
   controls.forEach((b,i)=>b.setAttribute('aria-pressed',places[i]===chosen));
   info.textContent=chosen?chosen.label+' · '+(path?path.length+(path.length===1?' Schritt':' Schritte'):'Kein Weg'):'Türkis zeigt deinen Standort. Tippe auf ein Ziel.';
   start.hidden=!chosen;start.disabled=!path;
   start.textContent=rooms.active?'Haus verlassen und loslaufen':chosen?.house!==undefined?'Zum Haus und hinein':'Loslaufen';
  }
  c.onclick=e=>{
   const rect=c.getBoundingClientRect(),[x0,width]=views[view];
   const u=x0+(e.clientX-rect.left)*width/rect.width,v=127+((e.clientY-rect.top)*28/rect.height-14)/sy;
   const near=places.find(d=>d.house!==undefined&&Math.abs(u-d.x-.5)<2.65&&v<=d.y+1&&v>d.y-6);
   const pin=places.find(d=>Math.hypot(u-d.x-.5,(v-d.y-.5)*sy)<1.55);
   if(near||pin)chosen=near||pin;
   else{
    const x=clamp(Math.floor(u),96,151),y=clamp(Math.floor(v),112,142);
    const path=plan({x,y});
    if(!path){info.textContent='Kein Weg dorthin. Tippe auf einen Weg.';chosen=null;start.hidden=true;return}
    const p=path.at(-1)||{x:Math.floor(hero.x),y:Math.floor(hero.y)};
    if(!insideMap(p.x,p.y)){chosen=null;paint();return}
    chosen=at(p.x,p.y);
   }
   paint();
  };
  paint();
 }
 function guide(){
  page('Bestiarium',home,found()+' / '+A.ids.length+' entdeckt');
  const bar=box('hp');el('i','','',bar).style.width=(found()/A.ids.length*100)+'%';
  el('p','guideHint',found()===A.ids.length?'Alle Formen entdeckt!':'Kämpfe gegen wilde Mons oder entwickle dein Team, um Einträge freizuschalten.');
  const grid=box('guideGrid');
  [...A.ids].sort((a,b)=>Number(known(b))-Number(known(a))).forEach(id=>{
   const m={id},b=button('',()=>detail(id),'',grid,!known(id));
   b.dataset.species=id;
   if(known(id)){
    drawMon(art(b,160),m,0,0,0,160);
    el('b','',name(m),b);el('small','',s.guide[id].evolved?'Entwickelt':id==='leafenn'?'Starter':owned(id)?'Gefangen':'Entdeckt',b);
   }else{
    const silhouette=art(b,160);
    drawMon(silhouette,m,0,0,0,160);
    silhouette.globalCompositeOperation='source-in';silhouette.fillStyle='#92b6a7';silhouette.fillRect(0,0,160,160);
    el('b','','???',b);el('small','','Unbekannt',b);
   }
  });
 }
 function detail(id){
  const m={id},k=A.ids.indexOf(id),[type,hp,atk,def,move,power]=A.stats[id];
  const entry=s.guide[id];
  page(name(m),guide,'Bestiarium · '+type);
  const stage=box('heroStage monDetail');
  drawMon(art(stage,240),m,0,0,0,240);
  el('p','guideHint',species[k][2]);
  const counts=box('dexStats');
  for(const [key,label] of [['fought','Kämpfe'],['defeated','Besiegt'],['caught','Gefangen']]){
   const cell=box('',counts);el('b','',entry[key],cell);el('small','',label,cell);
  }
  const stats=box('box');
  el('b','',move+' · Stärke '+power,stats);el('small','','Ansturm · Neutral · Stärke 9',stats);
  el('small','','KP-Bonus +'+hp+' · Angriff '+atk+' · Abwehr '+def,stats);
  const types=fn=>[...new Set(A.ids.filter(other=>fn({id:other})).map(other=>A.stats[other][0]))].join(', ')||'–';
  el('small','','Stark gegen '+types(other=>A.factor(m,other)>1),stats);
  el('small','','Anfällig für '+types(other=>A.factor(other,m)>1),stats);
  if(skills(id).length)el('small','',skills(id).map(k=>travelNames[k]).join(' · '),stats);
  const line=A.lines[id],base=A.previous[id];
  if(line){
   if(known(line.into))button('Ab Level '+line.level+' → '+name({id:line.into}),()=>detail(line.into),'wide');
   else el('p','guideHint','Entwicklung ab Level '+line.level);
  }
  if(base&&known(base)){
   el('p','guideHint','Entwickelt aus '+name({id:base})+' · '+(entry.evolved||0)+'× entwickelt');
   button('Zur Grundform',()=>detail(base),'wide');if(!A.areas(id).length)return;
  }
  if(id==='leafenn'){el('p','guideHint','Dein erstes Mon in Sonnenruh.');return}
  el('div','caption','Fundorte');
  el('p','guideHint',A.areas(id).join(' · '));
  for(const spawn of wild.filter(w=>w.kind===k)){
   const x=Math.floor(spawn.homeX),y=Math.floor(spawn.homeY);
   const area=x<120?'Sonnenplatz':x<130?'Dorfweg':x<137?'Flussufer':'Silberflussbrücke';
   button(area+(resting(spawn)?' · kehrt bald zurück':'')+'  ›',()=>map({x,y,label:area},()=>detail(id)),'wide');
  }
 }
 function bag(notice=''){
  const scroll=$('play').scrollTop;
  page('Tasche',home,s.gold+' Taler');
  const supplies=box('supplies');
  for(const [key,label,symbol] of [['stones','Fangsteine','◆'],['super','Supersteine','◈'],['potions','Heiltränke','✚']]){
   const cell=box('supply '+key,supplies);el('span','',symbol,cell);el('b','',s[key],cell);el('small','',label,cell);
  }
  el('p','guideHint','Steine kannst du im Kampf werfen. Ein Heiltrank stellt 40 % der KP wieder her, mindestens 25.');
  const status=el('div','status',notice||(!s.potions?'Keine Heiltränke mehr. Mira verkauft Nachschub.':''));status.setAttribute('role','status');
  hunt.inventory();
  for(const [label,list] of [['Team',s.team],['Reserve',s.reserve]]){
   if(!list.length)continue;
   el('div','caption',label);
   for(const m of list){
    const row=box('box row member');drawMon(art(row),m);
    const info=box('',row);el('b','',name(m),info);el('small','',vitals(m),info);health(m,info);
    const missing=A.max(m)-m.hp;
    button(!m.hp?'K. o.':!missing?'Fit':'+'+Math.min(A.potion(m),missing)+' KP',()=>{
     const amount=A.usePotion(s,m);
     if(amount){save();bag(name(m)+' erhält '+amount+' KP.')}
    },'dose',row,!m.hp||!missing||!s.potions);
   }
  }
  if(!MW.isCave(hero.x,hero.y)){
   const h=MW.nearestHeal(Math.floor(hero.x),Math.floor(hero.y));
   const town=MW.settlementAt(h.door.x,h.door.y);
   for(const [i,title] of ['Zum Heilhaus','Zum Laden'].entries()){
    const d=town?at(town.houses[i].door.x,town.houses[i].door.y):places[i];
    button(title,()=>map(d,()=>bag()),'wide');
   }
  }
  if(notice)$('play').scrollTop=scroll;
 }
 return {draw,arrived,pause,forgetRoute,onExit,badge,world,clear,medals,inspect:hunt.inspect};
}
