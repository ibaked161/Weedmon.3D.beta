'use strict';
const assert=require('node:assert/strict'),A=require('../adventure'),W=require('../world');
const kinds=new Set();
for(const area of W.BIOMES){
 const found=new Set();
 for(let i=0;i<100;i++){
  const k=A.wildKind(area,i/100);
  assert(A.areas(A.ids[k]).includes(area));
  assert.equal(A.wildKind(area,i/100),k);
  kinds.add(k);found.add(k);
 }
 assert(found.size>=5);
}
assert.equal(kinds.size,45);
assert.equal(A.ids.length,58);assert.equal(new Set(A.ids).size,58);
assert.equal(Object.keys(A.lines).length,13);
for(const [kind,id] of A.ids.entries()){
 const s=A.fresh();A.prepare(s);
 assert.equal(A.start(s,102,kind,0,9),kinds.has(kind));
 if(!kinds.has(kind)){
  assert(id==='leafenn'||A.previous[id]);continue;
 }
 assert.equal(s.battle.enemy.id,id);
 assert(A.valid(s));
 const b=JSON.parse(JSON.stringify(s));A.prepare(b);
 assert.equal(A.turn(b,'stones',()=>0).result,'catch');
 assert.equal(b.team[1].id,id);assert(A.valid(b));
 A.prepare(b);assert.deepEqual(b.guide[id],{fought:1,caught:1,defeated:0});
 assert(!A.start(b,102,kind));
}
// Strong forms stay away until the area is dangerous enough.
for(const area of W.BIOMES)for(const level of [2,9,15,19])for(let i=0;i<100;i++)assert((A.minLevel[A.ids[A.wildKind(area,i/100,level)]]||0)<=level);
for(const id in A.minLevel)assert(A.areas(id).length);
const old=A.fresh();old.team.push({id:'glutdrak',level:4,hp:31,xp:4});
A.prepare(old);assert.equal(old.guide.glutdrak.caught,1);assert.equal(old.guide.glutling.caught,0);
assert(!A.start(old,1,-1));assert(!A.start(old,1,58));
console.log('58 forms, 45 wild species, 11 habitats, captures and original Glutdrak saves OK');
