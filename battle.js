'use strict';
// BattleView replays a committed turn. No gameplay rolls or save writes in the animation loop.
const BattleView=(()=>{
 const A=Adventure, tau=2*Math.PI,clamp=x=>Math.min(1,Math.max(0,x));
 const colors={Natur:'#9bff65',Feuer:'#ff8033',Wasser:'#44cdff',Insekt:'#e1fd38',
  Stein:'#eda65e',Luft:'#a0fff0',Elektro:'#ffe82e',Eis:'#88edff',Neutral:'#ffdf9a'};
 const type=m=>A.stats[m.id][0];
 const symbols={
  Natur:'M4 20 16 9M6 17C0 6 14 6 21 3c0 11-2 19-15 14Z',
  Feuer:'M10 3c1 6-7 8-5 14 3 8 16 5 14-4l-3-6-1 5Z',
  Wasser:'M12 2C8 8 5 11 5 15a7 7 0 0 0 14 0c0-4-3-7-7-13ZM9 15q0 2 2 3',
  Insekt:'M7 10a5 5 0 0 1 10 0v5a5 5 0 0 1-10 0ZM9 6 7 3m8 3 2-3M4 9l3 2h10l3-2M3 14h4m10 0h4M4 20l3-3m10 0 3 3m-8-9v9',
  Stein:'M2 14 8 4h9l5 11-5 5H7ZM8 4l4 7 10 4M7 20l5-9',
  Luft:'M3 9h9a3 3 0 1 0-3-3M2 13h17a2.5 2.5 0 1 0-2-4M5 17h8a2 2 0 1 1-2 2',
  Elektro:'M14 2 4 14h7l-1 8 10-13h-7Z',
  Eis:'M12 2v20M3 7l18 10M3 17 21 7M9 4l3 3 3-3M9 20l3-3 3 3',
  basic:'M3 3l5 1 12 13-3 3L4 8ZM13 19l6-6M21 21l-2-2M4 20l5-5M4 15l4-4M12 7l5-4',
  stone:'M12 2 21 9l-3 10-6 3-6-3L3 9ZM3 9h18M8 9l4 13 4-13-4-7Z',
  heal:'M8 3h8v4h-1v2a7 7 0 1 1-6 0V7H8Zm1 4h6m-3 5v6m-3-3h6',
  swap:'M3 8h17l-5-5m6 13H4l5 5',run:'M10 3H4v18h6M9 12h12l-5-5m5 5-5 5',
  sound:'M3 9h4l5-5v16l-5-5H3Zm13-1a6 6 0 0 1 0 8m3-11a10 10 0 0 1 0 14',
  mute:'M3 9h4l5-5v16l-5-5H3Zm13 0 6 6m0-6-6 6'
 };
 function icon(node,key){
  const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg'),path=document.createElementNS(ns,'path');
  svg.setAttribute('viewBox','0 0 24 24');svg.setAttribute('aria-hidden','true');
  path.setAttribute('d',symbols[key]);svg.append(path);node.prepend(svg);
 }
 let audio,on=false;
 try{on=localStorage.getItem('weedmon.battleSound')==='on'}catch{}
 function unlock(){
  if(!on)return;
  try{audio??=new (window.AudioContext||window.webkitAudioContext)();if(audio.state==='suspended')audio.resume().catch(()=>{})}catch{on=false}
 }
 function sound(from,to,duration,wave='sine'){
  if(!on||audio?.state!=='running')return;
  const t=audio.currentTime,o=audio.createOscillator(),v=audio.createGain();
  o.type=wave;o.frequency.setValueAtTime(from,t);o.frequency.exponentialRampToValueAtTime(to,t+duration);
  v.gain.setValueAtTime(0,t);v.gain.linearRampToValueAtTime(.095,t+.009);v.gain.exponentialRampToValueAtTime(.001,t+duration);
  o.connect(v).connect(audio.destination);o.start();o.stop(t+duration);
 }
 const scenes=new Map();
 function background(b,biome,region){
  const key=b.arena?'stadium':biome==='Höhle'||region.startsWith('Höhle')?'crystal':
   /Schneefeld|Frosthang/.test(biome)?'snow':/Wüste|Vulkanland|Glutsenke/.test(biome)?'dunes':
   /See|Sumpf|Silberfluss/.test(biome)||(b.slot>=6&&b.slot<=8)?'shore':'meadow';
  if(!scenes.has(key)){
   const img=new Image();img.src='battle-'+key+'.webp';scenes.set(key,img);
  }
  return {key,img:scenes.get(key)};
 }
 function mount({s,name,el,box,button,act,chooseFighter,concede,log,biome,region,index,drawMon}){
  const b=s.battle,gym=b.arena,a={...s.team[0]},e={...b.enemy};
  const {key,img}=background(b,biome,region);
  const tools=box('battle-tools',$('play').querySelector('header'));
  const team=box('party',tools);
  team.setAttribute('aria-label',s.team.filter(m=>m.hp).length+' von '+s.team.length+' Mons kampfbereit');
  for(const mon of s.team)el('i',mon.hp?'ready':'','',team);
  const toggle=button('',()=>{
   on=!on;unlock();showSound();sound(290,530,.12);
   try{localStorage.setItem('weedmon.battleSound',on?'on':'off')}catch{}
  },'audio-toggle',tools);
  function showSound(){
   toggle.replaceChildren();icon(toggle,on?'sound':'mute');
   toggle.setAttribute('aria-label','Kampfton');toggle.setAttribute('aria-pressed',String(on));
  }
  showSound();
  const stage=box('arena'),canvas=el('canvas','','',stage);
  canvas.width=960;canvas.height=800;
  const g=canvas.getContext('2d',{alpha:false});
  const controls=box('controls'),bar=box('report',controls),status=el('p','',log,bar);
  status.id='log';status.setAttribute('role','status');
  const skip=button('Weiter ››',finish,'skip',bar);skip.hidden=true;
  const grid=box('grid',controls),factor=A.factor(a,e);
  function command(id,label,desc,symbol,color,disabled=false,fn=()=>act(id)){
   const btn=button('',fn,id==='special'?'main':id,grid,disabled);
   const pict=el('span','move-icon','',btn);icon(pict,symbol);pict.style.background=color;
   btn.append(label);
   if(desc)el('small','',desc,btn);
  }
  command('special',A.stats[a.id][4],type(a)+(factor>1?' · stark':factor<1?' · schwach':''),type(a),colors[type(a)]);
  command('basic','Ansturm','Neutral','basic',colors.Neutral);
  function stone(id,label){command(id,label+' × '+s[id],Math.round(A.odds(b,id==='super')*100)+' % Fangchance','stone',id==='super'?'#dca2ff':'#83dfff',!s[id])}
  if(!gym)stone('stones','Fangstein');
  command('potions','Heiltrank × '+s.potions,'+'+A.potion(a)+' KP','heal','#7df0b9',!s.potions||a.hp>=A.max(a));
  if(!gym&&s.super)stone('super','Superstein');
  if(s.superpotion)command('superpotion','Supertrank × '+s.superpotion,'Alle KP','heal','#ff9fb6',a.hp>=A.max(a));
  command('switch','Wechseln','','swap','#b9acff',!s.team.slice(1).some(m=>m.hp),chooseFighter);
  command('run',gym?'Aufgeben':'Fliehen','','run','#d1dce7',false,gym?concede:()=>act('run'));
  if(grid.childElementCount%2)grid.lastChild.style.gridColumn='1/-1';
  const ally={x:250,y:675,dir:1,node:box('plate ally',stage)},enemy={x:690,y:394,dir:-1,node:box('plate enemy',stage)};
  function enter(unit,m){
   const p=unit.node;p.replaceChildren();unit.m=m;unit.hp=-1;
   const row=box('mon-title',p);el('b','',name(m),row);el('span','','Lv. '+m.level,row);
   const stats=box('mon-meta',p),chip=el('span','element',type(m),stats);
   chip.style.background=colors[type(m)];icon(chip,type(m));
   unit.count=el('span','','',stats);unit.fill=el('i','','',box('hp',p));health(unit,m.hp);
   if(unit===ally){
    const xp=box('xp',p);unit.xp=el('i','','',xp);
    unit.xp.style.width=100*m.xp/A.threshold(m)+'%';
    xp.title=m.xp+' / '+A.threshold(m)+' EP';
   }else if(!gym){
    const info=s.guide?.[m.id];
    el('span','known',info?.caught||info?.evolved?'Gesammelt':'Neu',p);
   }
  }
  function health(unit,hp){
   hp=Math.round(hp);if(unit.hp===hp)return;
   unit.hp=hp;
   const max=A.max(unit.m),ratio=hp/max;
   unit.count.textContent=hp+' / '+max+' KP';
   unit.fill.style.width=100*ratio+'%';
   unit.fill.style.background=ratio>.5?'linear-gradient(90deg,#35d482,#adfa72)':ratio>.25?'#ffc546':'#ff655b';
  }
  enter(ally,a);enter(enemy,e);
  let timeline=null,lastFrame=-1,phase=-1;
  function play(r,entrant,done){
   unlock();
   const moves=[],active=entrant||a;
   if(entrant)moves.push({kind:'swap',duration:470,text:'Los, '+name(entrant)+'!',entrant});
   function strike(user,target,from,to,amount,special){
    const f=special?A.factor(from,to):1;
    const move=special?A.stats[from.id][4]:'Ansturm';
    moves.push({kind:'hit',duration:840,user,target,amount,start:to.hp+(target===ally?r.healed||0:0),element:special?type(from):'Neutral',
     text:name(from)+' setzt '+move+' ein!',impact:name(to)+' −'+amount+' KP'+(f>1?' · Sehr effektiv!':f<1?' · Wenig effektiv.':'')});
   }
   if(r.dealt)strike(ally,enemy,a,e,r.dealt,r.action==='special');
   if(r.healed)moves.push({kind:'heal',duration:640,text:name(a)+' heilt sich um '+r.healed+' KP.',amount:r.healed});
   if(['stones','super'].includes(r.action))moves.push({kind:'catch',duration:1280,
    text:r.action==='super'?'Du wirfst einen Superstein!':'Du wirfst einen Fangstein!',caught:r.result==='catch',super:r.action==='super'});
   if(r.taken)strike(enemy,ally,e,active,r.taken,r.enemySpecial);
   if(r.xp||r.switched||r.result==='loss')moves.push({kind:'end',duration:550,
    target:r.xp?enemy:ally,xp:r.xp,caught:r.result==='catch',level:r.levelUp,
    text:r.xp?(r.result==='catch'?'Gefangen!':'Besiegt!')+' +'+r.xp+' EP'+(r.levelUp?' · Level '+s.team[0].level+'!':''):name(active)+' ist erschöpft.'});
   for(const btn of grid.children)btn.disabled=true;
   grid.setAttribute('aria-busy','true');skip.hidden=false;
   stage.onclick=finish;stage.classList.add('playing');
   timeline={moves,start:performance.now(),done};draw(timeline.start);
  }
  function finish(){
   if(!timeline)return;
   const {done}=timeline;timeline=null;stage.onclick=null;done();
  }
  function draw(now){
   const frame=Math.floor(now/(timeline?24:60));
   if(lastFrame===(minimal&&!timeline?0:frame))return;
   lastFrame=img.naturalWidth&&monReady(index(ally.m))&&monReady(index(e))?(minimal&&!timeline?0:frame):-1;
   let move,t=0;
   if(timeline){
    let elapsed=Math.max(0,now-timeline.start)*(minimal?3:1),i=0;
    for(const step of timeline.moves){
     if(elapsed<step.duration){move=step;t=elapsed/step.duration;break}
     // A backgrounded tab may skip a phase entirely.
     if(i>=phase&&step.kind==='swap'&&ally.m!==step.entrant)enter(ally,step.entrant);
     if(i>=phase&&step.kind==='hit')health(step.target,step.start-step.amount);
     elapsed-=step.duration;i++;
    }
    if(!move){finish();return}
    if(i!==phase){
     phase=i;status.textContent=move.text;
     if(move.entrant)enter(ally,move.entrant);
     if(move.kind==='hit'){
      sound(move.element==='Neutral'?260:360,move.element==='Neutral'?65:1080,.25,'triangle');
     }else sound(move.kind==='end'?440:270,move.xp||move.kind==='heal'?910:120,.28);
    }
    if(move.kind==='hit'){
     const f=clamp((t-.45)*3.3);
     health(move.target,move.start-move.amount*f);
     if(t>=.45&&!move.hit){
      move.hit=true;status.textContent=move.impact;sound(168,35,.23,'triangle');
     }
    }else if(move.kind==='heal')health(ally,a.hp+move.amount*clamp(t*1.6));
    else if(move.kind==='catch'&&t>.78&&!move.hit){
     move.hit=true;status.textContent=name(e)+(move.caught?' gefangen!':' bricht aus!');
     sound(move.caught?510:280,move.caught?980:70,.23);
    }else if(move.kind==='end'&&move.xp)ally.xp.style.width=100*clamp((a.xp+move.xp*t)/A.threshold(a))+'%';
   }
   paint(g,key,img,minimal?0:now,ally,enemy,move,t,drawMon,index);
  }
  return {get busy(){return !!timeline},play,finish,draw};
 }
 // All positions use the 960 × 800 projection in quelle/battle.py.
 function ellipse(g,x,y,w,h,color){
  g.fillStyle=color;g.beginPath();g.ellipse(x,y,w,h,0,0,tau);g.fill();
 }
 function glow(g,x,y,r,color){
  const grad=g.createRadialGradient(x,y,0,x,y,r);
  grad.addColorStop(0,'#ffffff');grad.addColorStop(.24,color);grad.addColorStop(1,color+'00');
  ellipse(g,x,y,r,r,grad);
 }
 function ray(g,points,color,width){
  g.strokeStyle=color;g.lineWidth=width;g.lineCap='round';g.lineJoin='round';g.beginPath();
  points.forEach(([x,y])=>g.lineTo(x,y));g.stroke();
 }
 function star(g,x,y,r,c){
  g.fillStyle=c;g.beginPath();
  for(let i=0;i<8;i++){const a=i*tau/8,d=i%2?r*.25:r;g.lineTo(x+Math.cos(a)*d,y+Math.sin(a)*d)}
  g.closePath();g.fill();
 }
 function ring(g,x,y,r,color,w){
  g.strokeStyle=color;g.lineWidth=w;g.beginPath();g.arc(x,y,r,0,tau);g.stroke();
 }
 function burst(g,x,y,t,color){
  if(t<=0||t>=1||minimal)return;
  g.save();g.globalAlpha=1-t;
  const r=Math.sqrt(t)*176;
  glow(g,x,y,168,color);ring(g,x,y,r,'#ffffff',12*(1-t));
  for(let i=0;i<16;i++){
   const a=i*2.4,dx=Math.cos(a),dy=Math.sin(a),d=r*(.75+i%5*.16);
   if(i%3)star(g,x+dx*d,y+dy*d,10+i%6*4,i%2?color:'#ffffff');
   else ray(g,[[x+dx*d*.43,y+dy*d*.43],[x+dx*d,y+dy*d]],color,10);
  }
  g.restore();
 }
 function number(g,unit,n,t,color){
  const x=unit.x+unit.dir*56,y=unit.y-182-(minimal?0:100*Math.sqrt(t));
  g.save();g.font='1000 88px system-ui';g.textAlign='center';g.lineJoin='round';g.lineWidth=16;
  g.strokeStyle='#122333';g.strokeText(n,x,y);g.fillStyle=color;g.fillText(n,x,y);g.restore();
 }
 function missile(g,m,t){
  const {user:u,target:v,element:k}=m,c=colors[k],dx=v.x-u.x,dy=v.y-u.y;
  const x=u.x+u.dir*75,y=u.y-131;
  if(k==='Elektro'){
   const points=[[x,y]];
   for(let i=1;i<=9;i++){
    const q=t*i/9;
    points.push([x+(dx-u.dir*75)*q,y+dy*q+(i===9?0:Math.sin(i*17+t*14)*55)]);
   }
   ray(g,points,'#db7c00',28);ray(g,points,c,20);ray(g,points,'white',7);return;
  }
  for(let j=7;j>=0;j--){
   const q=t-j*.05;if(q<0)continue;
   const arc=Math.sin(q*Math.PI),ax=x+(dx-u.dir*75)*q,ay=y+dy*q-arc*(k==='Stein'?144:46);
   const r=39-3*j;
   g.save();g.translate(ax,ay);g.globalAlpha=1-j*.092;
   g.rotate(Math.atan2(dy,dx));glow(g,0,0,2*r,c);
   if(k==='Natur'){
    g.translate(0,Math.sin(j*4+q*7)*arc*55);g.rotate(q*5-j);
    ellipse(g,0,0,r*1.28,r*.55,'#108044');ellipse(g,2,-5,r*1.2,r*.46,c);
    ray(g,[[-r,0],[r,0]],'white',4);
   }else if(k==='Wasser'){
    ellipse(g,0,0,r,r,'#1685ed');ellipse(g,0,-r*.19,r*.86,r*.72,c);
    ellipse(g,-r*.3,-r*.45,r*.26,r*.23,'white');ring(g,0,0,r,'#ceffff',4);
   }else if(k==='Feuer'){
    ellipse(g,-r*.4,Math.sin(q*24)*12,r*1.52,r,'#ff5426');
    ellipse(g,0,0,r,r*.79,'#ffb113');ellipse(g,r*.39,0,r*.57,r*.47,'#ffffaf');
   }else if(k==='Stein'){
    g.rotate(t*7+j);g.fillStyle='#95614a';g.fillRect(-r,-r,r*2,r*2);
    ray(g,[[-r,-r],[r,-r],[r,r]],c,10);
   }else if(k==='Eis'){
    for(let i=0;i<3;i++){g.rotate(Math.PI/3);ray(g,[[-r,0],[r,0]],'white',9)}
   }else if(k==='Luft'){
    g.rotate(t*8);g.beginPath();g.arc(0,0,r*1.5,0,4.6);g.lineWidth=9;g.strokeStyle='white';g.stroke();
   }else{
    for(let i=-1;i<2;i++)ray(g,[[-r*2,i*39],[r,i*28]],i===0?'#ffffff':c,k==='Insekt'?10:20);
   }
   g.restore();
  }
 }
 function capture(g,t,e,m){
  const flight=clamp(t/.35),shake=t>.44&&t<.79&&!minimal?Math.sin(t*56)*.32:0;
  const x=minimal?e.x:250+(e.x-250)*flight,y=e.y-58+(minimal?0:210*(1-flight)-253*Math.sin(Math.PI*flight));
  const color=m.super?'#dc97ff':'#55e4ff';
  if(t<.78||m.caught){
   g.save();g.translate(x,y);g.rotate(shake+(minimal?0:flight*tau));
   glow(g,0,0,104,color);
   const gem=g.createLinearGradient(-34,-37,32,55);
   gem.addColorStop(0,'white');gem.addColorStop(.34,color);gem.addColorStop(1,'#153575');
   const p=[[0,-58],[45,-15],[30,35],[0,53],[-30,35],[-45,-15],[0,-58]];
   ray(g,p,'#193048',9);g.fillStyle=gem;g.fill();
   ray(g,[[-45,-15],[45,-15],[0,53],[-45,-15],[0,-58],[17,-15],[0,53]],'#ffffffab',4);
   star(g,-14,-19,20,'white');g.restore();
  }
  if(t>.78)burst(g,x,y,(t-.78)/.22,m.caught?'#ffdd52':color);
 }
 function paint(g,key,img,now,ally,enemy,m,t,drawMon,index){
  const attack=m?.kind==='hit',catching=m?.kind==='catch',end=m?.kind==='end';
  const hit=attack?clamp((t-.45)/.55):0,recoil=minimal?0:Math.sin(Math.PI*Math.sqrt(hit))*(1-hit);
  g.save();
  const sky=g.createLinearGradient(0,0,0,280);sky.addColorStop(0,'#58bff1');sky.addColorStop(1,'#fffed2');
  g.fillStyle=sky;g.fillRect(0,0,960,800);
  if(img.naturalWidth)g.drawImage(img,0,0,960,800);
  else{
   g.fillStyle='#629675';g.fillRect(0,280,960,520);
   for(const u of [enemy,ally])ellipse(g,u.x,u.y,192,64,'#accc7a');
  }
  const dark=key==='crystal'||key==='stadium'?0:night;
  if(dark){g.fillStyle='rgba(15,27,85,'+dark*.63+')';g.fillRect(0,0,960,800)}
  if(attack&&!minimal){
   g.fillStyle='rgba(9,24,44,'+Math.sin(Math.PI*t)*.26+')';g.fillRect(0,0,960,800);
  }
  if(now)for(let i=0;i<26;i++){
   const x=(i*401+now*.026)%960,y=(i*113+800+(key==='snow'?now*.071:-now*.019)%800)%800;
   g.globalAlpha=.42+.35*Math.sin(now*.004+i);
   star(g,x,y,i%4*2+4,key==='snow'?'#ffffff':key==='crystal'?'#dca9ff':'#fff79d');
  }
  g.globalAlpha=1;
  for(const u of [enemy,ally]){
   const k=index(u.m),col=now?Math.floor(now*(species[k]?.[3]||8)/1000)%8:0;
   let size=(u===ally?451:389)*({mw310:1.21,hagelhirsch:1.08,eisgeweih:1.18,donnerrabe:1.14,sonnenphoenix:1.18,nachtgalopp:1.08,mw300:1.1,narwalkoenig:1.12,brandungsmanta:1.15,schaumrochen:1.08,blitzkarpfen:1.08,punktgigant:1.1,bernsteinkoenig:1.08,reaktorkaefer:1.08,rindenbaer:1.1,schattenflaum:1.08,rankenkaiser:1.1,felsgigant:1.2,dornenkoloss:1.08,goldskorpion:1.18,eichelwacht:1.1,waldurbaer:1.12,gipfelbock:1.12,minenmaul:1.08,lavadrakon:1.12,bluetenkaiserin:1.12}[u.m.id]||1);
   let x=u.x,y=u.y,fade=1;
   if(attack&&u===m.user&&!minimal){
    const lunge=t<.18?-Math.sin(t/.18*Math.PI/2)*.24:t<.45?1.24*((t-.18)/.27)**2-.24:1-clamp(hit*1.9);
    const dist=m.element==='Neutral'?243:74;
    x+=u.dir*dist*lunge;y-=u.dir*dist*lunge*.59+Math.max(0,lunge)*13;
   }
   if(attack&&u===m.target){x-=u.dir*recoil*64;y-=recoil*33}
   if(m?.kind==='swap'&&u===ally)fade=clamp(t*2.7);
   if(catching&&u===enemy)fade=1-clamp((t-.33)*8)+(m.caught?0:clamp((t-.78)*7));
   if(end&&u===m.target)fade=m.caught?0:1-clamp(t*1.6);
   if(!fade)continue;
   g.save();g.globalAlpha=fade;
   if(!minimal)size*=.25+.75*fade;
   ellipse(g,x,y,size*.27,size*.054,'#13213438');ellipse(g,x,y,size*.18,size*.034,'#14231e42');
   if(hit>0&&hit<.23&&m.target===u&&!minimal)g.globalAlpha*=.45;
   drawMon(g,u.m,col,x-size*.5,y-size*.77,size,u===ally);
   g.restore();
  }
  if(attack){
   if(t<.45&&!minimal){
    if(t<.18)glow(g,m.user.x+m.user.dir*76,m.user.y-122,100*t/.18,colors[m.element]);
    else missile(g,m,(t-.18)/.27);
   }
   if(hit){
    burst(g,m.target.x,m.target.y-125,hit*1.32,colors[m.element]);
    number(g,m.target,'−'+m.amount,hit,'#ffefc0');
   }
  }else if(catching)capture(g,t,enemy,m);
  else if(m?.kind==='heal'||m?.kind==='swap'){
   burst(g,ally.x,ally.y-124,t,'#74ffb2');
   if(m.amount)number(g,ally,'+'+m.amount,t,'#9bff99');
  }else if(end&&m.xp)burst(g,ally.x,ally.y-150,t,'#ffdb68');
  g.restore();
 }
 return {mount};
})();
