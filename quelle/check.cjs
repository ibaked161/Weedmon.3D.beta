const assert=require('node:assert/strict'),w=require('../world'),fs=require('fs');
for(const [ax,ay,bx,by] of [[111,126,141,127],[141,127,111,126]]){
const a=w.path(ax,ay,bx,by);assert(a.length>0&&a.every(t=>w.walk(t.x,t.y)));assert.deepEqual(a.at(-1),{x:bx,y:by});
}
for(const file of ['treasure.webp','young.webp',...Array.from({length:45},(_,i)=>'mount'+i+'.webp'),'room6.webp','leaders.webp','rivals0.webp','rivals1.webp','rivals2.webp','shade.webp','town.webp','night.webp','height.png','actors.webp','mons.webp','wardrobe.webp','evolutions.webp','dusk.webp','landscape.webp','ground.webp',...w.houses.map((_,i)=>'room'+i+'.webp')])assert(fs.statSync(__dirname+'/../'+file).size>50000)
assert(!/localStorage|fetch\(|supabase|indexedDB/.test(fs.readFileSync(__dirname+'/../preview.js','utf8')))
const A=require('../adventure');
for(const id of A.ids)assert(fs.statSync(__dirname+'/../walk-'+id+'.webp').size>50000,id);
for(const [id,row] of Object.entries(A.extra))if(row[1]===null)assert(fs.statSync(__dirname+'/../mon-'+id+'.webp').size>20000,id);
console.log('Wege, Animations- und Lichtdateien geprüft. Die Darstellung selbst greift auf keinen Spielstand zu.')
// Every mount has a sheet of its own and is a known species.
{
 const rides=Function('return '+fs.readFileSync(__dirname+'/../travel.js','utf8').match(/const rides=(\{[\s\S]*?\n\});/)[1])(),pages=[];
 for(const k in rides)for(const [id,page] of Object.entries(rides[k])){assert(A.ids.includes(id),id);pages.push(page)}
 assert.equal(new Set(pages).size,45);assert.equal(pages.length,45);
}
