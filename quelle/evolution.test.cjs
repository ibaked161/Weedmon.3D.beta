'use strict';
const A=require('../adventure'),assert=require('node:assert/strict');
for(const [id,into,level,move] of [
 ['mx1746','mx1747',14,'Kristallstoß'],['mx1704','mx1705',14,'Kristallstoß'],
 ['glutling','glutdrak',9,'Glutwelle'],['zitterigel','donnerigel',12,'Donnerrolle'],
 ['flockenrobbe','gletscherrobbe',13,'Eiszahn'],
 ['pingeis','kaiserpingeis',15,'Kaiserfrost'],['glutferkel','glutkeiler',12,'Flammenstoß'],
 ['glimmraupe','funkenfalter',10,'Funkenstaub'],['flossling','wellenhai',14,'Haizahn'],
 ['leafenn','hainfenn',9,'Hainsturm'],['blubbi','blubbon',9,'Flutwelle'],
 ['honigwirr','honigfuerstin',11,'Goldstich'],['pilzknirps','pilzmeister',11,'Sporenwolke']
]){
 const s=A.fresh(),m={id,level:level-1,xp:17,hp:36};
 if(A.partner(id))s.team[0]=m;else s.reserve.push(m);
 A.prepare(s);
 assert.equal(A.evolve(s,m),null);
 m.level=level;
 assert(A.canEvolve(m));assert.equal(A.evolve(s,{...m}),null);
 assert(A.start(s,0,1));assert.equal(A.evolve(s,m),null);A.turn(s,'run');
 const ratio=m.hp/A.max(m),captured=s.guide[id].caught;
 assert.deepEqual(A.evolve(s,m),{from:id,into});
 assert.deepEqual(m,{...into==='glutdrak'?{evolvedFrom:id}:{},id:into,level,xp:17,hp:Math.round(ratio*A.max(m))});
 assert.equal(A.stats[m.id][4],move);assert.equal(A.evolve(s,m),null);
 if(into!=='glutdrak')assert(!A.start(s,0,A.ids.indexOf(into)));
 assert(A.valid(s));
 A.prepare(s);
 assert.equal(s.guide[id].caught,captured);assert.equal(s.guide[into].evolved,1);
 assert.equal(s.guide[into].caught,0);
 if(A.partner(id)){
  s.team.push({id:'blubbi',level:2,hp:10,xp:0});
  s.reserve.push(s.team.shift());
  assert.equal(A.sell(s,m),false);
 }else{
  assert(A.sell(s,m));A.prepare(s);assert.equal(s.guide[into].evolved,1);
 }
}
const s=A.fresh();
s.guide=Object.fromEntries(A.ids.slice(0,7).map(id=>[id,{fought:4,defeated:2,caught:1}]));
s.reserve.push({id:'blubbi',level:20,hp:0,xp:28});
A.prepare(s);
assert.equal(Object.keys(s.guide).length,58);
assert.deepEqual(s.guide.blubbi,{fought:4,defeated:2,caught:1});
assert(A.evolve(s,s.reserve[0]));assert.equal(s.reserve[0].hp,0);
assert(!A.canEvolve({id:'glutdrak',level:250}));
console.log('All thirteen evolutions, levels, HP, EP, reserve, sales, battle guards and existing records OK');
