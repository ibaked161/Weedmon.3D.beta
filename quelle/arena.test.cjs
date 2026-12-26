'use strict';
const assert=require('node:assert/strict'),A=require('../adventure'),W=require('../world');
const smilla=W.settlement(4,1),juna=W.settlement(1,-1);
const types=new Set(),leaders=new Set(),rivals=new Set();
for(let x=-15;x<=15;x++)for(let y=-15;y<=15;y++){
 const town=W.settlement(x,y),gym=A.arenaFor(town,W.hash);
 if(!town?.town){assert.equal(gym,null);continue}
 assert(town.houses.some(h=>h.kind==='arena'));
 assert.deepEqual(gym,A.arenaFor(town,W.hash));
 assert.equal(new Set(gym.team).size,3);
 types.add(gym.type);leaders.add(gym.portrait);
 for(const id of gym.team){
  assert.equal(A.stats[id][0],gym.type);
  if(A.rivals[id])rivals.add(id);
 }
 const s=A.fresh();A.prepare(s);assert(A.startArena(s,town,W.hash));assert(A.valid(s));
}
assert.deepEqual(types,new Set(A.types));assert.equal(leaders.size,8);
assert.deepEqual(rivals,new Set(Object.keys(A.rivals)));
for(const [town,name,level,team] of [
 [smilla,'Smilla',16,['mx1428','mx0391','mx1747']],
 [juna,'Juna',14,['mx0319','mx0975','mx1705']]
]){
 const g=A.arenaFor(town,W.hash);
 assert.equal(g.leader,'Arenaleiterin '+name);assert.equal(g.level,level);
 assert.deepEqual(g.team,team);assert.equal(g.type,'Stein');
}
const s=A.fresh();delete s.badges;
s.team.push({id:'hainfenn',level:21,xp:0,hp:133});s.super=1;
A.prepare(s);assert.deepEqual(s.badges,[]);
const initialGuide=JSON.stringify(s.guide);
const act=(action,n)=>A.turn(s,action,()=>.5,1000,n);
assert(A.startArena(s,smilla,W.hash));
assert(!A.startArena(s,juna,W.hash));assert(!A.start(s,0,1));
const before=JSON.stringify(s);
for(const actName of ['stones','super','potions','switch'])assert.equal(act(actName),null);
assert.equal(act('switch',-1),null);assert.equal(act('switch',2),null);assert.equal(JSON.stringify(s),before);
assert(act('switch',1).taken>0);assert.equal(s.team[0].id,'hainfenn');
assert(act('potions').healed>0);assert.equal(s.potions,1);
assert.equal(act('run').result,'run');assert.equal(s.badges.length,0);
for(const town of [smilla,smilla,juna]){
 A.heal(s);const previous=s.badges.length,gold=s.gold;
 const gym=A.arenaFor(town,W.hash),first=!s.badges.some(b=>b.key===gym.key);
 assert(A.startArena(s,town,W.hash));
 for(let i=0;i<3;i++){
  const level=gym.level+2*i;
  assert.equal(s.battle.enemy.level,level);
  assert.equal(s.badges.length,previous);
  let r;
  for(let turn=0;turn<30;turn++){
   r=act('special');assert(A.valid(s));
   if(r.result!=='turn')break;
  }
  assert.equal(r.result,i===2?'win':'next');
  assert.equal(r.xp,2*(12+4*level));
  if(i<2){
   const saved=JSON.stringify(s);
   const restored=A.open(()=>({getItem:()=>saved})).state;A.prepare(restored);
   assert.deepEqual(restored,s);
   restored.battle.round=3;assert(!A.valid(restored));
  }else{
   assert.equal(r.first,first);assert.equal(r.total,town===smilla?670:614);
   assert.equal(s.gold-gold,r.total);
  }
 }
 assert.equal(s.badges.length,previous+Number(first));
}
assert.equal(s.wins,9);assert.equal(s.badges.length,2);
assert.equal(JSON.stringify(s.guide),initialGuide);assert.deepEqual(s.cooldown,{});
s.badges.push(null,s.badges[0]);A.prepare(s);assert.equal(s.badges.length,2);
const loss=A.fresh();A.prepare(loss);loss.team[0].hp=1;loss.team.push({...loss.team[0]});
assert(A.startArena(loss,smilla,W.hash));assert(A.turn(loss,'basic').switched);
assert.equal(A.turn(loss,'switch',Math.random,0,1),null);
assert.equal(A.turn(loss,'basic').result,'loss');
assert(!loss.battle&&loss.team.every(m=>m.hp===A.max(m)));assert.equal(loss.badges.length,0);
assert.equal(A.wildLevel(111,130,0),2);assert.equal(A.wildLevel(351,130,.99),14);
assert.equal(A.wildLevel(-129,130,.99,true),17);assert.equal(A.wildLevel(111,-20000,.3),250);
for(const invalid of [-1,0,1,1.3,251,NaN])assert(!A.start(loss,0,1,0,invalid));
assert(A.start(loss,0,1,0,14));assert.equal(loss.battle.enemy.level,14);
assert(!A.startArena(loss,smilla,W.hash));
console.log('Eight arena types, teams, rewards, rematches, saves, loss and wild level scaling OK');
