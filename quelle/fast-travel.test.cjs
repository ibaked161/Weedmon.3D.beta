'use strict';
const assert=require('node:assert/strict'),W=require('../world'),A=require('../adventure'),healerNetwork=require('../fast-travel');
const s=A.fresh(),net=healerNetwork(s,W);
assert.deepEqual(s.healers,['home']);assert.equal(net.get('home').healer,'Heilerin Lina');
assert(!net.learn(null));
for(const [i,j] of [[4,1],[-1,1],[1,-1],[1,4],[12,8]]){
 const t=W.settlement(i,j);
 if(!t)continue;
 assert(net.learn(t));assert(!net.learn(t));
 const d=net.get(t.key);
 assert.equal(d.key,t.key);assert.equal(d.name,t.name);
 assert.deepEqual([d.x,d.y],[t.houses[0].door.x,t.houses[0].door.y]);
 assert(W.walk(d.x,d.y));
}
const ids=s.healers.slice();
assert(ids.includes('s-1,1')&&ids.includes('s1,-1')&&ids.includes('s4,1'));
s.healers.push(null,4,'home','s1,-1','s44,33333333333333','__proto__','bad',{x:0,y:0});
const restored=healerNetwork(s,W);
assert.deepEqual(s.healers,ids);
assert.equal(restored.sorted(291,106)[0].key,'s4,1');
assert.equal(restored.get('s4,1').healer,'Heilerin Mara');
assert(A.valid(s));
console.log('Home, village and city keys, negative locations, sorting and duplicate filtering OK');
