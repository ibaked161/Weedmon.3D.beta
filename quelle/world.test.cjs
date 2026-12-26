'use strict';
const assert=require('node:assert/strict'),MW=require('../world'),A=require('../adventure');
const vm=require('node:vm'),fs=require('node:fs');
const context=vm.createContext({MW});
vm.runInContext(fs.readFileSync(__dirname+'/../atlas.js','utf8'),context);
const stops=context.regionalStops(111,126);
assert.deepEqual(Array.from(stops,d=>d.label),['Bärenburg','Kieselsee','Silberbrück','Felsberg','Sonnenruh','Höhleneingang']);
for(const {x,y,settlement,entrance} of stops){
 if(entrance)assert.equal(MW.cell(x,y).object,'cave');
 if(settlement){
  assert.equal(MW.settlementAt(x,y),settlement);
  for(const h of settlement.houses)assert(MW.walk(h.door.x,h.door.y));
 }
 for(const [a,b,u,v] of [[111,126,x,y],[x,y,111,126]]){
  const route=MW.path(a,b,u,v,'walk',18000,1.32);
  assert(route);let px=a,py=b;
  for(const step of route){
   assert.equal(Math.abs(step.x-px)+Math.abs(step.y-py),1);
   px=step.x;py=step.y;assert(MW.walk(px,py));
  }
  assert.deepEqual([px,py],[u,v]);
 }
}
const s=A.fresh();
for(const position of [[-42,102],[88,-18],[-12221,-4300],[2958854,5838102]]){
 s.position=position;
 const storage={getItem:()=>JSON.stringify(s)};
 assert.deepEqual(A.open(()=>storage).state.position,position);
}
for(const position of [[-1.1,100],[12000000,42],[45,-12000000]]){
 s.position=position;assert(!A.valid(s));
}
assert(context.regionalStops(-210,-139).some(p=>p.settlement));
console.log('Four towns, roads, doorways, cave, regional stops and signed save coordinates OK');
