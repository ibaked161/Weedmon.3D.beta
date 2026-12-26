// Kleine, unabhängige Auswahl der Regeln aus monster-world/src/monsters.js.
// Spielstände referenzieren Arten per ID. Die Atlas-Reihen gehören nur zur Darstellung.
const Adventure=(()=>{
 'use strict';
 const key='weedmon.3d.beta.sonnenruh.v1';
 const ids=['glutdrak','blubbi','honigwirr','pilzknirps','mooskrabb','minzhopp','leafenn','hainfenn','blubbon','honigfuerstin','pilzmeister'];
 const lines={
  leafenn:{into:'hainfenn',level:9},blubbi:{into:'blubbon',level:9},
  honigwirr:{into:'honigfuerstin',level:11},pilzknirps:{into:'pilzmeister',level:11}
 };
 const previous=Object.fromEntries(Object.entries(lines).map(([id,line])=>[line.into,id]));
 const partner=id=>id==='leafenn'||id==='hainfenn';
 const stats={
  glutdrak:['Feuer',5,9,4,'Glutwelle',18],
  blubbi:['Wasser',8,4,4,'Wasserschlag',12],
  honigwirr:['Insekt',2,5,2,'Nadelblitz',11],
  pilzknirps:['Natur',7,3,4,'Sporenstoß',11],
  mooskrabb:['Stein',8,4,6,'Steinwurf',12],
  minzhopp:['Natur',4,5,3,'Rankensprung',12],
  leafenn:['Natur',6,5,3,'Blatthieb',13],
  hainfenn:['Natur',8,7,5,'Hainsturm',17],
  blubbon:['Wasser',10,6,6,'Flutwelle',16],
  honigfuerstin:['Insekt',5,7,4,'Goldstich',15],
  pilzmeister:['Natur',9,5,6,'Sporenwolke',15]
 };
 const strong={Feuer:['Natur','Insekt'],Wasser:['Feuer','Stein'],Natur:['Wasser','Stein'],Stein:['Feuer'],Insekt:['Natur']};
 const weak={Feuer:['Wasser','Stein'],Wasser:['Natur'],Natur:['Feuer','Insekt'],Stein:['Wasser','Natur'],Insekt:['Feuer']};
 const prices={stones:12,super:35,potions:15};
 const max=m=>20+5*m.level+stats[m.id][1], threshold=m=>12+m.level*10;
 function mon(id,level){
  const m={id,level,xp:0};
  return {...m,hp:max(m)};
 }
 function fresh(){
  return {version:1,name:'',team:[mon('leafenn',3)],reserve:[],gold:30,stones:10,super:0,potions:2,
   wins:0,quest:0,cooldown:{},battle:null,position:[111,126]};
 }
 const integer=n=>Number.isSafeInteger(n)&&n>=0;
 const validMon=m=>m&&ids.includes(m.id)&&integer(m.level)&&m.level>=1&&m.level<=250&&integer(m.xp)&&m.xp<threshold(m)&&integer(m.hp)&&m.hp<=max(m);
 function valid(s){
  if(!s||s.version!==1||typeof s.name!=='string'||s.name.length>28||!Array.isArray(s.team)||s.team.length<1||s.team.length>6||
    !Array.isArray(s.reserve)||![...s.team,...s.reserve].every(validMon)||!s.team[0].hp||
    ![s.gold,s.stones,s.super,s.potions,s.wins,s.quest].every(integer)||s.quest>2||
    !Array.isArray(s.position)||s.position.length!==2||!s.position.every(n=>Number.isSafeInteger(n)&&Math.abs(n)<12000000)||
    !s.cooldown||typeof s.cooldown!=='object'||Array.isArray(s.cooldown)||!Object.values(s.cooldown).every(integer))return false;
  const b=s.battle;
  return b===null||!!(b&&validMon(b.enemy)&&b.enemy.hp&&integer(b.slot)&&integer(b.fails));
 }
 function open(getStorage){
  let state=fresh(),storage=null,previous=null;
  try{
   const target=getStorage(),raw=target.getItem(key);
   if(raw!==null){
    const data=JSON.parse(raw);
    if(!valid(data))throw Error('Ungültiger Stand');
    state=data;
   }
   storage=target;previous=raw;
  }catch{ /* Fremde oder beschädigte Daten nicht überschreiben. */ }
  function save(){
   if(storage)try{
    // Do not roll back progress saved by another tab.
    if(storage.getItem(key)!==previous){storage=null;return false}
    const data=JSON.stringify(state);
    if(data!==previous)storage.setItem(key,data);
    previous=data;
   }catch{storage=null}
   return !!storage;
  }
  return {state,save,isNew:previous===null};
 }
 // Preserve known captures from earlier saves. No per-species win totals
 // existed before the field guide, so those counters start at zero.
 function journal(s,refresh=false){
  if(!refresh&&s.guide&&ids.every(id=>s.guide[id]))return s.guide;
  const guide=Object.fromEntries(ids.map(id=>[id,{fought:0,defeated:0,caught:0}]));
  for(const m of [...s.team,...s.reserve,...(s.exhibits||[])]){
   const base=previous[m.id]||m.id;
   if(!partner(base))guide[base].caught++;
   if(previous[m.id])guide[m.id].evolved=(guide[m.id].evolved||0)+1;
  }
  if(s.battle)guide[s.battle.enemy.id].fought++;
  // Preserve every old entry individually when extending the roster.
  for(const id of ids){
   const old=s.guide?.[id];
   if(['fought','defeated','caught'].every(k=>integer(old?.[k]))){
    const row=guide[id];
    row.fought=Math.max(row.fought,old.fought);row.defeated=old.defeated;row.caught=Math.max(row.caught,old.caught);
    if(integer(old.evolved))row.evolved=Math.max(old.evolved,row.evolved||0);
   }
  }
  return s.guide=guide;
 }
 function prepare(s){
  if(![0,1,2,3].includes(s.look))s.look=0;
  if(!Array.isArray(s.gifts))s.gifts=[];
  if(!Array.isArray(s.exhibits))s.exhibits=[];
  s.exhibits=s.exhibits.filter(validMon).slice(0,6);
  journal(s,true);
 }
 function canEvolve(m){
  const line=lines[m?.id];
  return !!line&&m.level>=line.level;
 }
 function evolve(s,m){
  if(s.battle||!canEvolve(m)||(!s.team.includes(m)&&!s.reserve.includes(m)))return null;
  const from=m.id,into=lines[from].into,ratio=m.hp/max(m),entry=journal(s)[into];
  m.id=into;
  m.hp=ratio?Math.max(1,Math.round(ratio*max(m))):0;
  entry.evolved=(entry.evolved||0)+1;
  return {from,into};
 }
 function gift(s,which){
  if(s.battle||s.gifts.includes(which))return false;
  if(which==='oak')s.gold+=11;
  else if(which==='south'&&s.stones<=418)s.stones+=2;
  else return false;
  s.gifts.push(which);return true;
 }
 function price(m){return Math.round((m.id==='glutdrak'||previous[m.id]?48:30)*(1+m.level/10))}
 function sell(s,m){
  const i=s.reserve.indexOf(m);
  if(s.battle||i<0||partner(m.id))return false;
  s.reserve.splice(i,1);s.gold+=price(m);
  s.exhibits.unshift(m);s.exhibits.length=Math.min(6,s.exhibits.length);
  return true;
 }
 function start(s,slot,kind,now=Date.now()){
  if(s.battle||!integer(slot)||!integer(kind)||kind>=6||s.cooldown[slot]>now)return false;
  journal(s)[ids[kind]].fought++;
  s.battle={slot,enemy:mon(ids[kind],[4,2,2,2,3,2][kind]+(slot>=6?1:0)),fails:0};
  return true;
 }
 function odds(b,superstone=false){
  const m=b.enemy;
  return Math.min(.95,.25+(superstone ? .3 : 0)+Math.min(.25,b.fails*.05)+(1-m.hp/max(m))*.65-Math.min(.25,(m.level-2)*.006));
 }
 function factor(a,d){
  const type=stats[a.id][0],target=stats[d.id][0];
  return strong[type]?.includes(target)?1.5:weak[type]?.includes(target) ? .65 : 1;
 }
 function hit(a,d,special,random){
  const data=stats[a.id],mult=special?factor(a,d):1;
  const power=(special?data[5]:9)*.65+data[2]*.55+(a.level-d.level)*1.5-stats[d.id][3]*.45;
  const damage=Math.min(d.hp,Math.max(2,Math.round(power*mult*(.9+random()*.2))));
  d.hp-=damage;
  return damage;
 }
 function lead(s,i,reserve=false){
  const list=reserve?s.reserve:s.team;
  if(s.battle||!list[i]?.hp)return false;
  [list[i],s.team[0]]=[s.team[0],list[i]];
  return true;
 }
 function heal(s){
  if(s.battle)return;
  for(const m of [...s.team,...s.reserve])m.hp=max(m);
 }
 function usePotion(s,m){
  if(s.battle||!s.potions||(!s.team.includes(m)&&!s.reserve.includes(m))||!m.hp||m.hp>=max(m))return 0;
  const restored=Math.min(max(m)-m.hp,25);
  s.potions--;m.hp+=restored;return restored;
 }
 function buy(s,item){
  if(s.battle||!Object.hasOwn(prices,item)||s.gold<prices[item]||s[item]>=420)return false;
  s.gold-=prices[item];s[item]++;return true;
 }
 function progress(s){
  return s.quest===0?Math.min(s.wins,3):new Set([...s.team,...s.reserve].map(m=>m.id)).size;
 }
 function claim(s){
  if(s.battle||s.quest>=2||progress(s)<[3,4][s.quest])return false;
  if(s.quest===0){s.gold+=60;s.potions=Math.min(420,s.potions+2)}
  else{s.gold+=40;s.super=Math.min(420,s.super+3)}
  s.quest++;return true;
 }
 function turn(s,action,random=Math.random,now=Date.now()){
  const b=s.battle;
  if(!b)return null;
  if(action==='run'){s.battle=null;return {result:'run'}}
  const a=s.team[0],e=b.enemy,entry=journal(s)[e.id],r={action,result:'turn',dealt:0,taken:0};
  if(action==='stones'||action==='super'){
   if(!s[action])return null;
   s[action]--;
   if(random()<odds(b,action==='super')){
    entry.caught++;r.result='catch';r.reserve=s.team.length>=6;
    (r.reserve?s.reserve:s.team).push(e);
   }else b.fails++;
  }else if(action==='potions'){
   if(!s.potions||a.hp>=max(a))return null;
   s.potions--;r.healed=Math.min(max(a)-a.hp,25);a.hp+=r.healed;
  }else if(action==='basic'||action==='special'){
   r.dealt=hit(a,e,action==='special',random);
   if(!e.hp){entry.defeated++;s.wins++;r.result='win';r.gold=6+3*e.level;s.gold+=r.gold}
  }else return null;
  if(r.result!=='turn'){
   const level=a.level;
   r.xp=r.result==='win'?12+4*e.level:8+2*e.level;
   a.xp+=r.xp;
   while(a.level<250&&a.xp>=threshold(a)){a.xp-=threshold(a);a.level++;a.hp=max(a)}
   a.xp=Math.min(a.xp,threshold(a)-1);
   r.levelUp=a.level>level;
   s.cooldown[b.slot]=now+45000;
   s.battle=null;
  }else{
   r.taken=hit(e,a,random()<.6,random);
   if(!a.hp){
    const i=s.team.findIndex(m=>m.hp>0);
    if(i<0){r.result='loss';s.battle=null;heal(s)}
    else{r.switched=true;[s.team[i],s.team[0]]=[s.team[0],s.team[i]]}
   }
  }
  return r;
 }
 return {ids,stats,lines,previous,partner,canEvolve,evolve,prices,key,prepare,gift,price,sell,usePotion,max,threshold,fresh,open,start,odds,factor,turn,progress,claim,buy,lead,heal,valid};
})();
if(typeof module!=='undefined')module.exports=Adventure;
