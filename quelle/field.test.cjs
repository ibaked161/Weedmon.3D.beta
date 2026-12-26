'use strict';
const assert=require('node:assert/strict'),W=require('../world'),A=require('../adventure'),F=require('../field')(A,W);
const mon=(id,level=12,hp=15)=>({id,level,xp:4,hp});
const sites=W.secretsIn(-60,0,290,245);
for(const [kind,id,second,key,gold] of [
 ['cut','leafenn','honigwirr','s1,4',401],
 ['smash','mooskrabb','flockenrobbe','s-1,0',510],
 ['burn','glutdrak','zitterigel','s6,4',457]
]){
 const s=A.fresh(),q=sites.find(p=>p.id===key);A.prepare(s);F.restore(s);
 assert.equal(q.kind,kind);assert.equal(F.loot(q).gold,gold);
 s.team=[mon('blubbi',99),mon(id,11),mon(second,50,0)];
 s.reserve=[mon(id,50)];assert.equal(F.helper(s,kind),null);
 s.team[1].level=12;assert.equal(F.helper(s,kind),s.team[1]);
 s.team[2].hp=55;assert.equal(F.helper(s,kind),s.team[2]);
 assert(!F.clear(s,q));assert(!F.open(s,q));
 const spot=W.path(111,126,q.x,q.y,'walk',18000,1.32).at(-1);
 s.position=[spot.x,spot.y];s.ride='fly';assert(!F.open(s,q));
 assert(!F.clear(s,{...q,kind:kind==='burn'?'cut':'burn'}));
 assert(F.clear(s,q));assert(!F.clear(s,q));assert(!F.open(s,q));
 W.setClearedSecrets([]);assert(!W.walk(q.x-1,q.y));
 const b=JSON.parse(JSON.stringify(s));F.restore(b);
 for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)assert.equal(W.walk(q.x+i,q.y+j),!!(i||j));
 b.position=[q.x+1,q.y];b.stones=419;
 const prize=F.open(b,q);assert.equal(prize.stones,1);assert.equal(b.stones,420);assert.equal(b.gold,30+gold);
 assert(A.valid(b));const prev=JSON.stringify(b);assert(!F.open(b,q));assert.equal(JSON.stringify(b),prev);
 const legacy=JSON.parse(prev);delete legacy.cleared;F.restore(legacy);assert(F.cleared(legacy,q));assert(!F.open(legacy,q));
}
const s=A.fresh();s.treasure=['cave4'];F.restore(s);assert.deepEqual(s.treasure,['cave4']);
for(const k of F.usable)s[k]=2;
const m=mon('blubbi',8,0);s.reserve.push(m);
assert(!F.use(s,'revive',{...m}));assert(!F.use(s,'sternbonbon',m));
assert(F.use(s,'revive',m));assert.equal(m.hp,34);assert(!F.use(s,'revive',m));
assert(F.use(s,'superpotion',m));assert.equal(m.hp,A.max(m));assert(!F.use(s,'superpotion',m));
assert(F.use(s,'sternbonbon',m));assert(A.canEvolve(m));assert.equal(m.xp,4);assert.equal(m.hp,A.max(m));
m.level=250;assert(!F.use(s,'sternbonbon',m));assert.equal(s.sternbonbon,1);
m.friend=240;assert(F.use(s,'freundkeks',m));assert.equal(m.friend,255);assert(!F.use(s,'freundkeks',m));
assert(A.start(s,0,0));assert(!F.use(s,'freundkeks',s.team[0]));
console.log('Levels, team selection, flight, terrain, rewards, inventory limits, field items and persistence OK');
