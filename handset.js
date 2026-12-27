'use strict';
// Numbers for the leaderboard. Arena rounds count as fights, as every win does.
function onlineValues(s){
 const rows=Object.values(s.guide),sum=key=>rows.reduce((n,r)=>n+(r[key]||0),0);
 const species=Adventure.ids.filter(id=>id==='leafenn'||s.guide[id].caught||s.guide[id].evolved).length;
 return {fights:Math.max(sum('fought')+s.badges.length*3,s.wins),caught:sum('caught'),wins:s.wins,species};
}
// Visual catalog and prices from the original Weedmon phone. The beta stores
// its own layout, purchases and preferences with the current adventure.
function createHandset({s,save,close,screen,page,el,box,button,art,home,found,hunt,resting,objective,titles,actions,online}){
const THEMES=[
 {id:'hell',name:'Hell',text:'Standard',sw:['#f4f1ea','#2f6b55','#1d2420']},
 {id:'dunkel',name:'Dunkel',text:'Darkmode',sw:['#181d1b','#3f8f6a','#e8ece6']},
 {id:'nacht',name:'Mitternacht',text:'Dunkelblau',sw:['#141a2e','#4a6fc9','#e6eaf6']},
 {id:'retro',name:'Retro',text:'Wie ein alter Handheld',sw:['#9bbc0f','#306230','#0f380f']},
 {id:'sakura',name:'Sakura',text:'Rosa',sw:['#f6e9ee','#b5486f','#2d1d23']},
 {id:'ozean',name:'Ozean',text:'Blau',sw:['#e8f1f4','#2f7f9e','#1b2a30']},
 {id:'lavendel',name:'Lavendel',text:'Zartlila',sw:['#f1ecf7','#7a52b3','#251d2e']},
 {id:'sonne',name:'Sonnig',text:'Warmes Orange',sw:['#fbf1e2','#c9741e','#2b2118']},
 {id:'minze',name:'Minze',text:'Frisch',sw:['#e9f6f1','#2e9b7a','#1a2a25']},
 {id:'amethyst',name:'Amethyst',text:'Dunkel & Lila',sw:['#1a1424','#9a6ad6','#ece4f6']},
 {id:'glut',name:'Glut',text:'Dunkel & Feuerrot',sw:['#1c1412','#e0643a','#f6e6e0']},
 {id:'graphit',name:'Graphit',text:'Tiefschwarz',sw:['#121314','#4f8fc9','#e8eaec']},
 {id:'gold',name:'Goldrausch',text:'Schwarz & Gold',sw:['#16130d','#d4a53a','#f3e7c8']},
 {id:'aurora',name:'Polarlicht',text:'Nachtblau & Türkis',sw:['#0f1a20','#3cd6b0','#e2f4f0']},
 {id:'cyber',name:'Cyber',text:'Neon-Pink',sw:['#140c22','#ff3df0','#f1e6ff']},
 {id:'smaragd',name:'Smaragd',text:'Edles Grün',sw:['#0e1a14','#2fbf7a','#e3f2ea']},
 {id:'marmor',name:'Marmor',text:'Elegant & schlicht',sw:['#f3f3f2','#3d4654','#1d2026']}
];
const STARS='radial-gradient(1.5px 1.5px at 20% 15%,#fff,transparent),radial-gradient(1px 1px at 70% 25%,#fff,transparent),radial-gradient(1.5px 1.5px at 40% 40%,#fffbe0,transparent),radial-gradient(1px 1px at 85% 55%,#fff,transparent),radial-gradient(1px 1px at 12% 65%,#fff,transparent),radial-gradient(1.5px 1.5px at 55% 75%,#fff,transparent),radial-gradient(1px 1px at 30% 88%,#fff,transparent),radial-gradient(1px 1px at 90% 85%,#fff,transparent)';
const WALLS=[
 {id:'standard',name:'Standard',bg:'linear-gradient(160deg,#2f6b55,#1b3d4f 55%,#2a2350)'},
 {id:'icon',name:'Glutfuchs',bg:'linear-gradient(#0003,#0006),url(glutfuchs.png) center/cover'},
 {id:'sunrise',name:'Sonnenaufgang',bg:'radial-gradient(circle at 50% 78%,#ffe08a 0,#ffb35c 18%,transparent 40%),linear-gradient(180deg,#3d5a9e,#9a6fb0 45%,#f08a5d 75%,#3f6b3a 76%,#2e5230)'},
 {id:'night',name:'Sternennacht',bg:STARS+',radial-gradient(circle at 84% 9%,#fff7d0 0,#fff7d0 3.5%,#fff7d055 4.5%,transparent 6%),linear-gradient(180deg,#0b1030,#1c2a5e 60%,#2d3f6e)'},
 {id:'forest',name:'Wald',bg:'repeating-linear-gradient(100deg,transparent 0 22px,#0000001a 22px 30px),linear-gradient(180deg,#a8d8a0,#4f8f4f 50%,#1f4a2a)'},
 {id:'lava',name:'Vulkan',bg:'radial-gradient(ellipse at 50% 110%,#ffb03a 0,#e2502a 30%,transparent 60%),linear-gradient(180deg,#1a0f12,#4a1a18 55%,#7a2a18)'},
 {id:'ocean',name:'Meer',bg:'repeating-radial-gradient(ellipse at 50% 120%,#ffffff14 0 6px,transparent 6px 18px),linear-gradient(180deg,#7fd0f0,#2f8fc0 45%,#13405f)'},
 {id:'candy',name:'Bonbon',bg:'repeating-linear-gradient(45deg,#ff9fc5 0 18px,#ffd1e3 18px 36px)'},
 {id:'snow',name:'Schnee',bg:STARS.replace(/#fffbe0|#fff/g,'#ffffff')+',linear-gradient(180deg,#9fc3e8,#dfeefa 70%,#ffffff)'},
 {id:'neon',name:'Neon',bg:'linear-gradient(90deg,#ff2bd61f 1px,transparent 1px) 0 0/22px 22px,linear-gradient(#2bf0ff1f 1px,transparent 1px) 0 0/22px 22px,linear-gradient(180deg,#140a2e,#2a0f4a 60%,#4a1060)'},
 {id:'herbst',name:'Herbstlaub',bg:'radial-gradient(circle,#ffb347 0 5px,transparent 6px) 0 0/80px 110px,radial-gradient(circle,#e2572b 0 4px,transparent 5px) 40px 55px/80px 110px,radial-gradient(circle,#f5c242 0 3px,transparent 4px) 20px 80px/80px 110px,linear-gradient(180deg,#f3c27a,#c8642e 55%,#5a2a1a)'},
 {id:'wueste',name:'Wüste',bg:'radial-gradient(circle at 75% 22%,#fff3c4 0 7%,#ffd98a55 9%,transparent 14%),radial-gradient(ellipse 90% 30% at 20% 85%,#d99a4e 60%,transparent 61%),radial-gradient(ellipse 80% 25% at 85% 95%,#c4803c 60%,transparent 61%),linear-gradient(180deg,#f7b267,#f4845f 45%,#e8b46a 70%)'},
 {id:'lavendel',name:'Lavendelfeld',bg:'repeating-linear-gradient(80deg,#7d5bb5 0 6px,#a98ad6 6px 14px) 0 100%/100% 42% no-repeat,radial-gradient(circle at 50% 45%,#fff4d6 0 6%,#fff4d655 9%,transparent 14%),linear-gradient(180deg,#f9c5d1,#c6b1e6 58%,#5a3e8a)'},
 {id:'regenbogen',name:'Regenbogen',bg:'radial-gradient(circle at 50% 100%,transparent 38%,#ff6b6b99 38% 42%,#ffb84d99 42% 46%,#ffe66d99 46% 50%,#6bd98899 50% 54%,#5ab0ff99 54% 58%,#a67bff99 58% 62%,transparent 62%),linear-gradient(180deg,#9fd8ff,#e8f7ff)'},
 {id:'w-aurora',name:'Nordlichter',bg:STARS+',linear-gradient(170deg,transparent 18%,#3cf5a866 30%,transparent 44%),linear-gradient(195deg,transparent 28%,#8a5cff66 40%,transparent 55%),linear-gradient(160deg,transparent 38%,#2ee6d055 49%,transparent 62%),linear-gradient(180deg,#050a1c,#0c1d3a 60%,#10334a 85%,#0a1a1f)'},
 {id:'w-galaxy',name:'Galaxie',bg:STARS+',radial-gradient(ellipse 70% 22% at 50% 45%,#ffffffdd 0,#ffd6f5aa 7%,#c96bff77 22%,transparent 60%),radial-gradient(circle at 25% 28%,#4b2bff66,transparent 42%),radial-gradient(circle at 78% 72%,#ff3d9a55,transparent 45%),linear-gradient(180deg,#05030f,#140a33)'},
 {id:'w-goldrain',name:'Goldregen',bg:'radial-gradient(circle,#ffe08a 0 1.5px,transparent 2px) 0 0/26px 34px,radial-gradient(circle,#ffcf4d99 0 1px,transparent 1.5px) 13px 17px/26px 34px,repeating-linear-gradient(115deg,transparent 0 40px,#d4a53a26 40px 42px),radial-gradient(ellipse at 50% 0,#d4a53a44,transparent 60%),linear-gradient(180deg,#0d0b08,#2a2010 60%,#4a3510)'},
 {id:'w-sakuramoon',name:'Kirschblütenmond',bg:'radial-gradient(circle at 70% 22%,#fff6f2 0 11%,#ffd9e4aa 12.5%,transparent 20%),radial-gradient(circle,#ffb7cf 0 2px,transparent 2.5px) 0 0/40px 46px,radial-gradient(circle,#ff8fb4 0 1.5px,transparent 2px) 20px 23px/40px 46px,linear-gradient(180deg,#1b1640,#3c2a5e 55%,#6a3a6e)'},
 {id:'w-crystal',name:'Kristallhöhle',bg:'conic-gradient(from 200deg at 30% 70%,#5ef2ff66,#8a5cff77,#2ad4c066,#ff7ae666,#5ef2ff66),conic-gradient(from 40deg at 75% 30%,#8a5cff55,#5ef2ff55,#ff7ae655,#8a5cff55),linear-gradient(180deg,#0b1026,#1d1550)'},
];
const COSMETICS=[
 {id:'gold',kind:'theme',name:'Goldrausch',price:6000},
 {id:'aurora',kind:'theme',name:'Polarlicht',price:4500},
 {id:'cyber',kind:'theme',name:'Cyber',price:4500},
 {id:'smaragd',kind:'theme',name:'Smaragd',price:3500},
 {id:'marmor',kind:'theme',name:'Marmor',price:3000},
 {id:'w-aurora',kind:'wall',name:'Nordlichter',price:3000},
 {id:'w-galaxy',kind:'wall',name:'Galaxie',price:3500},
 {id:'w-goldrain',kind:'wall',name:'Goldregen',price:4000},
 {id:'w-sakuramoon',kind:'wall',name:'Kirschblütenmond',price:2500},
 {id:'w-crystal',kind:'wall',name:'Kristallhöhle',price:2000}
];
 const apps=[
  ['map','Karte','🗺️','#3f8f6a'],['guide','Bestiarium','📖','#a0522d'],['msg','Nachrichten','💬','#3f74b5'],['medals','Orden','🏅','#8a4fb5'],
  ['bag','Items','🎒','#b5603f'],['cam','Kamera','📷','#4a5560'],['ach','Erfolge','⭐','#d98a2f'],['tasks','Aufgaben','📋','#428998'],
  ['skins','Outfits','🧥','#3c8375'],['rides','Reittiere','🐾','#7a9a4a'],['daily','Bonus','📅','#c9733a'],['stats','Statistik','📊','#5a6ab0'],['rank','Rangliste','🏆','#c9952f'],
  ['radar','Radar','📡','#2f6f5a'],['treasure','Schatzsuche','🗝️','#9d5548'],['fast','Schnellreise','🌀','#6650a3'],['settings','Einstellungen','⚙️','#5f6b78']
 ];
 Object.assign(actions,{settings,stats,rank:()=>{online.rank.error='';ranking()},ach:achievements,radar,msg:messages,daily,cam:camera});
 const dialog=$('play'),content=$('content'),defaults=apps.map(a=>a[0]);
 const prefs=s.phone=s.phone&&typeof s.phone==='object'&&!Array.isArray(s.phone)?s.phone:{};
 if([0,1,2].includes(prefs.graphics))setGraphics(prefs.graphics);
 if(Number.isFinite(prefs.zoom)){goalZoom=clamp(prefs.zoom,.68,1.96);zoom=goalZoom}
 const price=id=>COSMETICS.find(c=>c.id===id)?.price||0;
 prefs.owned=Array.isArray(prefs.owned)?COSMETICS.filter(c=>prefs.owned.includes(c.id)).map(c=>c.id):[];
 const owns=id=>!price(id)||prefs.owned.includes(id);
 const active=list=>list.find(t=>t.id===prefs[t.sw?'theme':'wall']&&owns(t.id))||list[0];
 function apply(){
  const [bg,accent,ink]=active(THEMES).sw;
  // As in the main game, every design except the default one also colours the
  // buttons, menus, battles and dialogs outside the phone.
  const root=document.documentElement;
  for(const [key,value] of Object.entries({bg,accent,ink,wall:active(WALLS).bg}))root.style.setProperty('--'+key,value);
  const themed=active(THEMES).id!=='hell';
  root.classList.toggle('themed',themed);
  document.querySelector('meta[name="theme-color"]').content=themed?bg:'#172d2c';
  const [r,g,b]=accent.match(/\w\w/g).map(x=>parseInt(x,16)/255).map(x=>x<=.04?x/12.92:((x+.055)/1.055)**2.4);
  root.style.setProperty('--on-accent',.2126*r+.7152*g+.0722*b>.18?'#101416':'#fff');
 }
 function clock(){
  const d=new Date(),time=d.toLocaleTimeString('de-DE',{hour:'2-digit',minute:'2-digit'});
  $('phoneTime').textContent=time;
  if($('homeTime')){
   $('homeTime').textContent=time;
   $('homeDate').textContent=d.toLocaleDateString('de-DE',{weekday:'long',day:'numeric',month:'long'});
  }
 }
 apply();clock();
 setInterval(()=>{if(dialog.open&&dialog.classList.contains('handset'))clock()},1000);
 // Keep each app exactly once, including after updates and folder removal.
 function normalize(input){
  const remaining=new Set(defaults),out=[];
  for(const item of Array.isArray(input)?input:[]){
   if(remaining.delete(item))out.push(item);
   else if(Array.isArray(item?.apps)){
    const ids=item.apps.filter(id=>remaining.delete(id));
    if(ids.length>1)out.push({name:String(item.name||'Ordner').slice(0,14),apps:ids});
    else if(ids.length)out.push(ids[0]);
   }
  }
  return out.concat([...remaining]);
 }
 let layout=normalize(prefs.layout),editing=false,folder=null;
 function persist(){
  layout=prefs.layout=normalize(layout);
  folder=null;save();render();
 }
 function open(){editing=false;folder=null;render()}
 $('phoneHome').onclick=open;
 $('phoneBack').onclick=()=>{
  if(folder){folder=null;render()}
  else if(editing)open();
  else if(!$('appBack').hidden)$('appBack').click();
  else close();
 };
 const due=()=>s.quest<2&&Adventure.progress(s)>=3+s.quest;
 const news=()=>[s.quest,s.healers.length,s.badges.length].join('/');
 function render(){
  screen('','Mein Handy',false,true);dialog.classList.add('launcher');
  const panel=box('phone-home'+(editing?' editing':'')+(folder?' inFolder':''));
  if(editing){
   const bar=box('edit-bar',panel);
   button('Standard',()=>{layout=defaults.slice();persist()},'',bar);
   el('span','',folder?'Zum Entfernen hinausziehen':'Auf App ziehen für Ordner',bar);
   const done=button('Fertig',open,'',bar);done.id='editDone';
   // Some mobile browsers discard the synthetic click immediately after a drag.
   done.onpointerup=e=>{
    if(e.pointerType==='touch'&&done.contains(document.elementFromPoint(e.clientX,e.clientY)))open();
   };
  }
  if(folder){
   const rename=button(folder.name+'  ✎',()=>{
    const input=el('input','','',panel);input.value=folder.name;input.maxLength=14;
    input.setAttribute('aria-label','Ordnername');rename.replaceWith(input);input.focus();input.select();
    input.onkeydown=e=>{if(e.key==='Enter')input.blur()};
    input.onblur=()=>{folder.name=input.value.trim()||'Ordner';prefs.layout=layout;save();rename.textContent=folder.name+'  ✎';input.replaceWith(rename)};
   },'folder-name',panel);
  }else if(!editing){
   const clockBox=box('home-clock',panel);
   el('strong','','',clockBox).id='homeTime';el('span','','',clockBox).id='homeDate';
   el('div','home-hello','Hallo '+(s.name||'Abenteurer')+'!',panel);
  }
  clock();
  const grid=box('app-grid',panel);
  const entries=folder?folder.apps:layout;
  for(const item of entries){
   const isFolder=typeof item!=='string',ids=isFolder?item.apps:[item];
   const label=isFolder?item.name:apps[defaults.indexOf(item)][1];
   const b=button('',()=>{
    if(isFolder){folder=item;render()}
    else if(!editing){folder=null;actions[item]()}
   },'app-icon',grid);
   if(!isFolder)b.id='app-'+item;
   b.setAttribute('aria-label',label);
   const face=el('span',isFolder?'folder-face':'','',b);
   for(const id of ids.slice(0,9)){
    const [,,emoji,color]=apps[defaults.indexOf(id)];
    const tile=isFolder?el('i','','',face):face;
    tile.textContent=emoji;tile.style.background=color;
   }
   if(ids.includes('msg')&&(prefs.read!==news()||due()))el('b','phone-badge','1',face);
   el('span','app-label',label,b);
   draggable(b,item,entries,grid);
  }
  if(folder)button('Zurück',()=>{folder=null;render()},'folder-close',panel);
  else{
   const widget=box('home-widget',panel);
   el('span','','📍 '+locationName(),widget);el('span','','🪙 '+s.gold,widget);
  }
 }
 // A normal swipe can scroll. Long press enters edit mode. While editing,
 // dropping on the middle groups apps, dropping near an edge sorts them.
 function draggable(b,item,entries,grid){
  let hold,drag;
  b.oncontextmenu=e=>e.preventDefault();
  b.onpointerdown=e=>{
   if(!e.isPrimary||e.button!==0)return;
   const x=e.clientX,y=e.clientY;
   if(!editing){
    hold=setTimeout(()=>{editing=true;render()},480);
    b.onpointermove=m=>{if(Math.hypot(m.clientX-x,m.clientY-y)>8)clearTimeout(hold)};
    b.onpointercancel=b.onpointerup=b.onpointerleave=()=>clearTimeout(hold);
    return;
   }
   b.setPointerCapture(e.pointerId);
   drag={x,y};
   b.onpointermove=m=>{
    if(!drag||Math.hypot(m.clientX-x,m.clientY-y)<5&&!drag.ghost)return;
    if(!drag.ghost){
     drag.ghost=b.firstChild.cloneNode(true);drag.ghost.classList.add('app-ghost');dialog.append(drag.ghost);
     b.classList.add('hole');
    }
    const rect=dialog.getBoundingClientRect();
    drag.ghost.style.left=(m.clientX-rect.left-3)+'px';drag.ghost.style.top=(m.clientY-rect.top-3)+'px';
    drag.target?.classList.remove('merge','insert');
    drag.target=document.elementFromPoint(m.clientX,m.clientY)?.closest('.app-icon');
    if(drag.target&&drag.target!==b){
     const t=drag.target.getBoundingClientRect();
     drag.merge=!folder&&typeof item==='string'&&Math.abs(m.clientX-t.left-t.width/2)<t.width*.29;
     drag.after=m.clientX>t.left+t.width/2;
     drag.target.classList.add(drag.merge?'merge':'insert');
    }
    const view=content.getBoundingClientRect();
    if(m.clientY>view.bottom-32)content.scrollTop+=12;
    if(m.clientY<view.top+32)content.scrollTop-=12;
   };
   b.onpointerup=b.onpointercancel=b.onlostpointercapture=m=>{
    if(!drag)return;
    const {target,merge,after,ghost}=drag;drag=null;
    if(!ghost)return;
    ghost.remove();b.classList.remove('hole');target?.classList.remove('merge','insert');
    if(m.type!=='pointerup'||target===b)return;
    const dest=entries[Array.from(grid.children).indexOf(target)];
    if(!dest&&!folder)return;
    entries.splice(entries.indexOf(item),1);
    if(!dest)layout.push(item);
    else if(merge){
     if(dest.apps)dest.apps.push(item);
     else entries[entries.indexOf(dest)]={name:'Ordner',apps:[dest,item]};
    }else entries.splice(entries.indexOf(dest)+(after?1:0),0,item);
    persist();
   };
  };
 }
 function settings(){
  page('Einstellungen',home,s.gold+' Taler');
  button('Apps anordnen',()=>{editing=true;render()},'wide');
  button('☁️ Cloud-Speicher',()=>cloudPage(),'wide',undefined,false,s.cloud?'An · Spielstand laden':'Sichern & auf anderen Geräten weiterspielen').id='openCloud';
  el('div','caption','🖥️ Grafik');
  const quality=box('grid quality');
  for(const [n,label,hint] of [[0,'Sparsam','Schont den Akku'],[1,'Auto','Passt sich an'],[2,'Fein','Mehr Details']]){
   const b=button(label,()=>{
    const scroll=content.scrollTop;
    prefs.graphics=n;setGraphics(n);save();settings();content.scrollTop=scroll;
   },'',quality);
   b.dataset.mode=n;b.setAttribute('aria-pressed',mode===n);el('small','',hint,b);
  }
  el('div','caption','🔍 Zoom');
  const lens=box('grid quality');let level;
  const step=(label,name,k)=>{
   const b=button(label,()=>{scale(k);prefs.zoom=goalZoom;save();show()},'',lens);
   b.setAttribute('aria-label',name);b.id=k<1?'zoomOut':'zoomIn';return b;
  };
  const minus=step('−','Herauszoomen',.8);level=el('output','','',lens);const plus=step('+','Heranzoomen',1.25);
  function show(){
   level.textContent=Math.round(goalZoom/.8*100)+' %';minus.disabled=goalZoom<=.681;plus.disabled=goalZoom>=1.959;
  }
  show();
  for(const [list,label] of [[THEMES,'🎨 Handy-Design'],[WALLS,'🖼️ Hintergrund']]){
   el('div','caption',label);
   const area=box('design-grid');
   for(const t of list){
    const selected=t===active(list),free=owns(t.id);
    const b=button('',()=>{
     const scroll=content.scrollTop;
     function equip(){
      prefs[t.sw?'theme':'wall']=t.id;apply();save();settings();content.scrollTop=scroll;
     }
     if(free){equip();return}
     page(t.name,()=>{settings();content.scrollTop=scroll},'Design-Shop · '+s.gold+' Taler');
     const preview=box('design-preview');
     if(t.sw){
      preview.style.background=t.sw[0];preview.style.color=t.sw[2];
      el('strong','',t.name,preview);el('i','','',preview).style.background=t.sw[1];
     }else preview.style.background=t.bg;
     const cost=price(t.id);
     el('p','',s.gold<cost?'Dir fehlen noch '+(cost-s.gold)+' Taler.':'Einmalig freischalten und sofort verwenden?');
     button('Für '+cost+' Taler kaufen',()=>{
      if(s.gold<cost||owns(t.id))return;
      s.gold-=cost;prefs.owned.push(t.id);equip();
     },'wide main',undefined,s.gold<cost).id='buyDesign';
    },'design-tile',area);
    b.dataset.design=t.id;b.setAttribute('aria-pressed',selected);
    const preview=box('design-swatch',b);
    if(t.sw)for(const color of t.sw)el('i','','',preview).style.background=color;
    else preview.style.background=t.bg;
    el('b','',(selected?'✓ ':'')+t.name,b);
    if(!free)el('small','','🔒 '+price(t.id)+' Taler',b);
    else if(t.text)el('small','',t.text,b);
   }
  }
 }
 const total=key=>Adventure.ids.reduce((sum,id)=>sum+(s.guide[id][key]||0),0);
 function stats(){
  page('Statistik',home,s.name||'Abenteurer');
  const grid=box('stat-grid');
  for(const [label,n] of [['Siege',s.wins],['Taler',s.gold],['Arten entdeckt',found()+' / '+Adventure.ids.length],['Gefangen',total('caught')],['Entwicklungen',total('evolved')],['Orden',s.badges.length],['Aufgaben',s.quest+' / 2'],['Schatztruhen',hunt.count()],['Heilhäuser',s.healers.length],['Mons in Reserve',s.reserve.length]]){
   const tile=box('box',grid);el('b','',n,tile);el('small','',label,tile);
  }
  button('Erfolge ansehen',achievements);
 }
 function achievements(){
  const goals=[['Auf ins Abenteuer','Gewinne deinen ersten Kampf.',s.wins],['Fangglück','Fange ein wildes Mon.',total('caught')],['Neue Form','Entwickle ein Mon.',total('evolved')],['Schatzjäger','Öffne eine versteckte Truhe.',hunt.count()],['Sonnenruhs Helfer','Erledige beide Aufgaben für Ruben.',s.quest===2],['Weltenbummler','Besuche ein zweites Heilhaus.',s.healers.length>1],['Arenasieg','Gewinne deinen ersten Orden.',s.badges.length],['Über den Wolken','Sammle vier Orden.',s.badges.length>=4]];
  page('Erfolge',home,goals.filter(g=>g[2]).length+' / '+goals.length+' geschafft');
  for(const [title,goal,done] of goals){
   const row=box();el('b','',(done?'⭐ ':'🔒 ')+title,row);el('small','',goal,row);
  }
 }
 // Redraw an online page only while the player is still looking at it.
 const watch=()=>{const mark=content.firstChild;return ()=>dialog.open&&mark&&mark.isConnected};
 let sort='fights',rankOpen;
 function ranking(){
  const R=online.rank;
  if(!R.loading&&!R.error&&(!R.top[sort]||Date.now()-R.fetched>15000))R.refresh(sort).then(()=>{if(rankOpen())ranking()});
  const old=$('rankName'),typed=old?.value,focused=old&&old===document.activeElement;
  page('Rangliste',home,'Online gegen alle');
  const tabs=box('grid quality'),mine=onlineValues(s);rankOpen=watch();
  for(const [id,label] of [['fights','Kämpfe'],['caught','Gefangen'],['species','Arten']]){
   const b=button(label,()=>{sort=id;R.error='';ranking()},'',tabs);b.dataset.rank=id;b.setAttribute('aria-pressed',sort===id);
  }
  if(!s.online){
   const form=el('form','box rank-join');
   el('b','','Mach mit!',form);
   el('p','','Dein Name und deine Werte sind dann für alle sichtbar. Der Name lässt sich später nicht mehr ändern.',form);
   const row=box('row',form),input=el('input','','',row);
   input.id='rankName';input.maxLength=14;input.placeholder='Name';input.autocomplete='off';input.setAttribute('aria-label','Name für die Rangliste');
   input.value=typed??s.name;if(focused)input.focus();
   const go=button('Mitmachen',null,'main',row),note=el('p','status','',form);note.setAttribute('role','status');
   form.onsubmit=async e=>{
    e.preventDefault();if(go.disabled)return;
    go.disabled=true;note.textContent='Melde an …';
    const problem=await R.join(input.value);
    go.disabled=false;note.textContent=problem;
    if(!problem){R.top={};R.error='';if(rankOpen())ranking()}
   };
  }else{
   const place=R.place[sort];
   el('p','rank-me',place?'Du bist auf Platz '+place+' · '+mine[sort]+' '+{fights:'Kämpfe',caught:'gefangen',species:'Arten'}[sort]:R.loading?'Deine Werte werden gemeldet …':'Dein Platz erscheint, sobald du online bist.');
  }
  if(R.error)el('p','status',R.error);
  const rows=R.top[sort];
  if(!rows){if(!R.error)el('p','','Lade Rangliste …');else button('Erneut versuchen',()=>{R.error='';ranking()});return}
  if(!rows.length){el('p','','Noch niemand in der Rangliste. Sei die erste Person!');return}
  const list=el('ol','rank-list');
  rows.forEach((r,i)=>{
   const row=el('li','box'+(s.online&&r.name.toLowerCase()===s.online.name.toLowerCase()?' me':''),'',list);
   el('span','pos',['🥇','🥈','🥉'][i]||i+1,row);el('span','who',r.name,row);el('b','',r[sort],row);
  });
 }
 function cloudPage(notice=''){
  const C=online.cloud;
  page('Cloud-Speicher',settings,s.cloud?'Eingeschaltet':'Ausgeschaltet');
  const say=el('p','status',notice);say.id='cloudNote';say.setAttribute('role','status');
  const here=watch();
  async function run(b,text,job,done){
   b.disabled=true;say.textContent=text;
   const ok=await job();
   if(here())cloudPage(ok?done:C.conflict?'Ein anderes Gerät ist weiter. Bitte entscheide zuerst.':C.error||'Das hat nicht geklappt. Versuch es gleich noch einmal.');
  }
  if(C.conflict)button('Neueren Spielstand gefunden · Entscheiden',online.ask,'wide main');
  if(s.cloud){
   const card=box('box cloud-card');
   el('small','','Dein Cloud-Code',card);el('strong','code',s.cloud.code,card).id='cloudCode';
   button('Code kopieren',async()=>{
    let ok=true;try{await navigator.clipboard.writeText(s.cloud.code)}catch{ok=false}
    say.textContent=ok?'Code kopiert!':'Bitte notiere den Code von Hand.';
   },'wide',card);
   el('p','','Dein Spielstand wird automatisch alle paar Minuten gesichert.'+(s.cloud.saved?' Zuletzt: '+online.when(s.cloud.saved)+'.':''));
   const b=button('Jetzt sichern',()=>run(b,'Sichere …',()=>C.save(true),'Gesichert!'),'wide main');b.id='cloudSave';
   el('p','cloud-hint','Gib den Code niemandem! Wer ihn hat, kann deinen Spielstand laden.');
  }else{
   el('p','','Sichere deinen Spielstand online. Du bekommst einen Code, mit dem du auf jedem Gerät weiterspielen kannst.');
   const b=button('Cloud-Speicher einschalten',()=>run(b,'Sichere …',()=>C.enable(),'Eingeschaltet und gesichert! Notiere dir den Code.'),'wide main');b.id='cloudOn';
  }
  el('div','caption','Anderen Spielstand laden');
  loader(content);
 }
 function loader(parent,replace=true){
  const form=el('form','cloud-load','',parent),row=box('row',form),input=el('input','code','',row);
  input.id='cloudInput';input.maxLength=19;input.placeholder='XXXX-XXXX-XXXX-XXXX';input.autocomplete='off';input.spellcheck=false;
  input.setAttribute('autocapitalize','characters');input.setAttribute('aria-label','Cloud-Code');
  const look=button('Suchen',null,'',row),result=box('',form);
  form.onsubmit=async e=>{
   e.preventDefault();if(look.disabled)return;
   input.value=online.normal(input.value);look.disabled=true;result.replaceChildren();
   const note=el('p','status','Suche Spielstand …',result);note.setAttribute('role','status');
   try{
    const found=await online.cloud.find(input.value),d=found.data;
    note.textContent=(d.name||'Abenteurer')+' · '+d.wins+' Siege · '+(n=>n+(n===1?' Mon':' Mons'))(d.team.length+d.reserve.length)+' · gesichert am '+online.when(found.updated);
    if(replace)el('p','cloud-hint','Achtung: Der Spielstand auf diesem Gerät wird ersetzt.'+(s.cloud&&s.cloud.code!==found.code?' Notiere dir vorher deinen eigenen Code.':''),result);
    const go=button('Diesen Spielstand laden',()=>{try{online.cloud.use(found)}catch(e){note.textContent=e.message}},'wide main',result);
    go.type='button';go.id='cloudUse';
   }catch(e){note.textContent=e.message}
   look.disabled=false;
  };
 }
 function messages(){
  page('Nachrichten');
  prefs.read=news();save();
  for(const [from,text,fn] of [
   ['Ruben',objective(),actions.tasks],
   ['Lina',s.healers.length>1?'Du kennst schon '+s.healers.length+' Heilhäuser. Gute Reise!':'Besuche mich und einen zweiten Heiler, um kostenlos zwischen uns zu reisen.',actions.fast],
   ['Arenaliga',s.badges.length?'Du hast schon '+s.badges.length+' Orden gesammelt.':'Bereit für deinen ersten Orden? Hier findest du die nächste Arena.',actions.medals]
  ]){
   const row=box();el('b','',from,row);el('p','',text,row);button(from==='Ruben'?titles[s.quest]:from==='Lina'?'Schnellreise':'Orden',fn,'wide',row);
  }
 }
 function radar(){
  page('Radar',home,locationName());
  if(rooms.active){el('p','','Geh nach draußen, um wilde Mons aufzuspüren.');return}
  const nearby=[...wild,...land.mons].filter(m=>!resting(m)).map(m=>({
   x:Math.floor(m.homeX),y:Math.floor(m.homeY),label:species[m.kind][0],kind:m.kind,
   distance:Math.round(Math.hypot(m.homeX-hero.x,m.homeY-hero.y))
  })).filter(d=>d.distance<=24).sort((a,b)=>a.distance-b.distance).slice(0,10);
  el('p','',nearby.length?'Tippe auf ein Mon, um seinen Fundort auf der Karte zu sehen.':'Keine wilden Mons im Umkreis von 24 Feldern.');
  for(const d of nearby){
   const b=button('',()=>actions.locate(d),'wide member');
   paintMon(art(b),d.kind,0,0,0,120);
   const info=box('',b);el('b','',d.label,info);el('small','',d.distance+' Felder Luftlinie',info);
  }
 }
 // The beta has no eggs yet. Use the original overflow reward on day seven.
 const rewards=[['gold',300,'Taler'],['stones',5,'Fangsteine'],['superpotion',3,'Supertränke'],['gold',800,'Taler'],['super',3,'Supersteine'],['sternbonbon',2,'Sternbonbons'],['gold',2500,'Taler + 6 Sternbonbons']];
 function today(){const d=new Date();return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000}
 function daily(){
  const day=today(),claimed=prefs.day===day;
  const streak=(claimed||prefs.day===day-1)&&Number.isSafeInteger(prefs.streak)&&prefs.streak>0?prefs.streak:0;
  const i=Math.max(0,streak-(claimed?1:0))%7;
  page('Tagesbonus',home,'Tag '+(i+1)+' von 7');
  el('p','','Hol dir jeden Tag deinen Bonus. Nach einer Pause beginnt die Reihe von vorn.');
  rewards.forEach(([,n,label],j)=>{
   const row=box('box row');el('b','',j<i||j===i&&claimed?'✓ Tag '+(j+1):'Tag '+(j+1),row);
   el('span',i===j?'status':'',n+' '+label,row);
  });
  const [key,n]=rewards[i],full=key!=='gold'&&s[key]+n>420||i===6&&s.sternbonbon>414;
  button(claimed?'Heute abgeholt ✓':full?'Erst Platz in der Tasche schaffen':'Bonus abholen',()=>{
   if(day!==today()||prefs.day===day)return daily();
   s[key]+=n;if(i===6)s.sternbonbon+=6;
   prefs.day=day;prefs.streak=streak+1;save();daily();
  },'wide main',undefined,claimed||full).id='claimDaily';
 }
 function camera(){
  page('Kamera',home,locationName());
  const g=art(content,canvas.width),photo=g.canvas;photo.height=canvas.height;photo.id='phonePhoto';
  g.scale(photo.width/W,photo.height/H);
  g.fillStyle='#162e2c';g.fillRect(0,0,W,H);
  if(!rooms.active){
   g.drawImage($('terrain'),0,0,W,H);
   if(!base.hidden){
    const rect=[X+93*S,Y+(127*sy-14)*S,62*S,28*S];
    g.drawImage(day,...rect);
    if(night&&dark.naturalWidth){g.globalAlpha=night;g.drawImage(dark,...rect);g.globalAlpha=1}
   }
  }
  g.drawImage(canvas,0,0,W,H);
  const a=el('a','photo-save','Bild speichern');a.download='Weedmon-'+Date.now()+'.jpg';
  a.href=photo.toDataURL('image/jpeg',.94);
 }
 return {open,radar,loader};
}
