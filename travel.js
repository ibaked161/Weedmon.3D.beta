'use strict';
// Each row contains a complete rider and mount, so that feet, wings, antlers
// and saddle overlap correctly from every angle, including after an outfit change.
const rides={
 land:{hainfenn:0,glutdrak:1,mx0975:2,glutkeiler:7,rindenbaer:8,felsbock:9,raureiffuchs:10,kieselkatz:11,gletscherluchs:12,hagelhirsch:13,blitzlaeufer:14,nachtgalopp:15,waldurbaer:16,gipfelbock:17,lavadrakon:18,eisgeweih:19,reifschweif:20,reifpanda:21,lavastachler:22,mw286:23,mw201:24,mw281:25,mw310:26},
 swim:{blubbon:3,gletscherrobbe:4,wellenhai:27,kaiserpingeis:28,korallenaxol:29,brandungsmanta:30,schaumrochen:31,narwalkoenig:32,mw362:33,runenoktopus:34,mw377:35},
 fly:{sturmfalke:5,glutdrak:6,mondflatter:36,funkenfalter:37,sonnenphoenix:38,donnerrabe:39,kosmowacht:40,nachtgalopp:41,mondorakel:42,mondkauz:43,mw310:44}
};
// Fish float above the ground in their pictures. Lower them into the water.
const depth={wellenhai:.45,brandungsmanta:.35,schaumrochen:.35,narwalkoenig:.4,mw362:.5};
const travelNames={land:'Reiten',swim:'Schwimmen',fly:'Fliegen'};
const skills=id=>Object.keys(rides).filter(k=>Object.hasOwn(rides[k],id));
function createTravel({s,screen,button,box,el,art,name,drawMon,save,close,team}){
 const quick=$('mount'),assets=new Map(),failed=new Map();
 const available=k=>s.team.filter(m=>m.hp>0&&Object.hasOwn(rides[k],m.id));
 const pick=k=>available(k).find(m=>m.id===s.riders[k])||available(k)[0];
 const canFly=(x,y)=>s.badges.length>=4&&!MW.isCave(x,y)&&!!pick('fly');
 if(!s.riders||typeof s.riders!=='object'||Array.isArray(s.riders))s.riders={};
 let mode='walk',current=null,swimmer=null;
 // The paw works as in the main game: ride, then fly if possible, then walk again.
 // The first Mon of the team goes first. In the air the ridden Mon carries on.
 const carrier=k=>[k==='fly'&&s.ride==='land'?current:null,s.team[0]].find(m=>m&&available(k).includes(m))||pick(k);
 const following=(x,y)=>s.ride!=='fly'&&canFly(x,y)&&(s.ride==='land'||!pick('land'))?'fly':!s.ride&&pick('land')?'land':null;
 function sheet(page){
  if(!assets.has(page)){
   const img=photo('mount'+page,'webp?v=23');
   assets.set(page,img);
   img.onerror=()=>{assets.delete(page);failed.set(page,performance.now());if(inUse().includes(page))message('Reitbild fehlt. Öffne Reittiere zum erneuten Laden.')};
  }
  return assets.get(page);
 }
 const inUse=()=>[current&&rides[s.ride][current.id],swimmer&&rides.swim[swimmer.id]];
 function refresh(x,y){
  swimmer=pick('swim');
  if(s.ride==='fly'&&!canFly(x,y)||s.ride==='land'&&!pick('land')||!['land','fly'].includes(s.ride))s.ride=null;
  current=s.ride&&pick(s.ride);
  mode=s.ride==='fly'?'fly':swimmer?'swim':'walk';
  if(current)sheet(rides[s.ride][current.id]);
  if(swimmer)sheet(rides.swim[swimmer.id]);
  // Fetch the picture for the next tap on the paw ahead, so that you mount without a pause.
  const k=following(x,y),ahead=k&&rides[k][carrier(k).id],used=[...inUse(),ahead];
  if(k&&!(performance.now()-failed.get(ahead)<30000))sheet(ahead);
  // Every sheet takes about 12 MB once decoded. Keep the latest ones only.
  for(const page of assets.keys()){if(assets.size<=4)break;if(!used.includes(page))assets.delete(page)}
  quick.hidden=!current&&!pick('land')&&!canFly(x,y);
  quick.setAttribute('aria-label',k?travelNames[k]+' mit '+name(carrier(k)):s.ride==='fly'?'Landen':'Absteigen');
  quick.classList.toggle('mounted',!!current);
 }
 function stop(){
  route=[];next=null;marker=null;tour=false;arrival=null;
  rooms?.cancel();gameplay?.phone.pause();
  hero.x=Math.floor(hero.x)+.5;hero.y=Math.floor(hero.y)+.5;
  fox.x=hero.x-.7;fox.y=hero.y-.3;trail=[{x:hero.x,y:hero.y}];
 }
 function restore(){
  const [x,y]=s.position;
  refresh(x,y);
  if(!MW.passable(x,y,mode))s.position=safeLand();
  return s.position;
 }
 function safeLand(){
  if(Array.isArray(s.shore)&&s.shore.length===2&&s.shore.every(n=>Number.isSafeInteger(n)&&Math.abs(n)<12000000)&&MW.walk(...s.shore))return s.shore.slice();
  return [111,126];
 }
 function remember(){
  const x=Math.floor(hero.x),y=Math.floor(hero.y),previous=mode;
  refresh(x,y);
  if(previous!==mode&&(next||route.length))stop();
  if(MW.walk(x,y))s.shore=[x,y];
  if(!MW.passable(x,y,mode)){
   // The last swimmer or flyer may have fainted or left the active team.
   const [u,v]=safeLand();hero.x=follow.x=u+.5;hero.y=v+.5;follow.y=hero.y-.96;
   stop();refresh(u,v);message('Du bist wieder auf sicherem Boden.');
  }
 }
 function change(k,id,back){
  const x=Math.floor(hero.x),y=Math.floor(hero.y);
  if(k!=='fly'&&k!=='swim'&&!MW.passable(x,y,swimmer?'swim':'walk')){
   show('Fliege zum Landen über einen freien Weg oder eine Wiese.',back);return;
  }
  if(k==='fly'&&!canFly(x,y))return;
  if(k&& !available(k).some(m=>m.id===id))return;
  stop();
  if(k)s.riders[k]=id;
  if(k!=='swim')s.ride=k;
  save();close();
  message(k==='swim'?name(swimmer)+' trägt dich automatisch übers Wasser.':k?travelNames[k]+' mit '+name(current):'Wieder zu Fuß');
 }
 function show(note='',back=null){
  refresh(Math.floor(hero.x),Math.floor(hero.y));
  screen(locationName()+' · '+s.badges.length+' Orden','Reittiere',false,!!back);
  $('appBack').hidden=false;$('appBack').onclick=back||team;
  const indoor=rooms.active,cave=MW.isCave(hero.x,hero.y);
  el('p','guideHint',note||(indoor?'Geh zum Aufsteigen nach draußen.':'Ein gesundes Mon im Team kann dich tragen. Die Pfote oben links setzt dich sofort auf dein erstes Mon, wenn es dich tragen kann.'));
  if(current)button(s.ride==='fly'?'Landen':'Absteigen',()=>change(null,null,back),'wide main',undefined,indoor).id='dismount';
  const hints={land:'Fange Glutdrak in Sonnenruh, Felsbock im Bergland oder entwickle Laubfenn auf Level 9.',swim:'Entwickle Blubbi auf Level 9 oder Flockenrobbe auf Level 13.',fly:'Mit vier Orden und einem Flieger wie Sturmfalke, Glutdrak oder Donnerrabe kannst du abheben.'};
  for(const k of ['land','swim','fly']){
   const list=available(k),locked=k==='fly'&&(s.badges.length<4||cave);
   el('div','caption',travelNames[k]+' · '+({land:'1,8×',swim:'1,4×',fly:'2,4×'})[k]+' Tempo');
   if(!list.length){el('p','guideHint',hints[k]);continue}
   if(locked)el('p','guideHint',cave?'In Höhlen kannst du nicht fliegen.':'Freischaltung mit vier Orden · '+s.badges.length+' / 4');
   if(k==='swim')el('p','guideHint','Tippe auf Wasser oder auf das andere Ufer. Dein Mon übernimmt automatisch.');
   const seen=new Set();
   for(const m of list){
    if(seen.has(m.id))continue;
    seen.add(m.id);
    const active=k==='swim'?m===swimmer:s.ride===k&&m===current;
    const row=box('box row member'+(active?' active':''));
    drawMon(art(row),m);
    const info=box('',row);el('b','',name(m),info);el('small','','Lv. '+m.level,info);
    const b=button(active?k==='swim'?'Automatisch':'Aktiv':k==='swim'?'Wählen':travelNames[k],()=>change(k,m.id,back),'',row,active||locked||indoor);
    b.dataset.ride=k+'-'+m.id;
   }
  }
 }
 quick.onclick=()=>{
  if(rooms.active)return;
  const x=Math.floor(hero.x),y=Math.floor(hero.y);
  refresh(x,y);
  const k=following(x,y);
  if(!k&&!MW.passable(x,y,swimmer?'swim':'walk')){message('Hier kannst du nicht landen. Flieg über einen freien Weg oder eine Wiese.');return}
  change(k,k&&carrier(k).id);
 };
 function water(){return mode==='swim'&&MW.terrain(Math.floor(hero.x),Math.floor(hero.y))===MW.T.WATER}
 function speed(){return mode==='fly'?2.4:water()?1.4:current?1.8:1}
 function frame(t){
  const swim=water(),m=swim?swimmer:current;
  if(!m)return null;
  const k=swim?'swim':s.ride,fly=k==='fly';
  const img=assets.get(rides[k][m.id]);
  if(!img?.naturalWidth)return null;
  const phase=k==='land'?(next?hero.walk*1.56:0):t*(fly?10:6);
  return {sheet:img,row:look*3+Math.abs(hero.dir),col:Math.floor(phase)%8,
   lift:fly?1.13+.1*sin(t*3):swim?.06*sin(t*3)-(depth[m.id]||0):0,swim,fly};
 }
 return {show,remember,restore,speed,frame,get mode(){return mode}};
}
