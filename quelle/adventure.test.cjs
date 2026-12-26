const assert=require('node:assert/strict'),A=require('../adventure');
const zero=()=>0,high=()=>.99;
const data=new Map([['original','unverändert']]);
const storage={getItem:k=>data.get(k)??null,setItem:(k,v)=>data.set(k,v)};
const session=A.open(()=>storage),s=session.state;
assert(A.valid(s));
assert(A.start(s,1,1,0));
assert(!A.start(s,2,2,0));
assert.equal(A.factor(s.team[0],s.battle.enemy),1.5);
assert.equal(A.turn(s,'potions'),null);
const before=A.odds(s.battle);
A.turn(s,'special',zero);
assert(A.odds(s.battle)>before);
assert(session.save());
assert.deepEqual(A.open(()=>storage).state,s);
assert.equal(A.turn(s,'stones',zero,0).result,'catch');
assert.equal(s.stones,9);assert.equal(s.wins,0);
assert(!A.start(s,1,1,44999));
assert(A.start(s,1,1,45000));
A.turn(s,'stones',high);
assert.equal(s.battle.fails,1);assert.equal(s.stones,8);
A.turn(s,'run');assert.equal(s.battle,null);
assert(A.lead(s,1));assert.equal(s.team[0].id,'blubbi');
assert(A.lead(s,1));A.heal(s);
for(let i=0;i<3;i++){
 assert(!A.claim(s));
 A.start(s,1,1,100000*i+50000);
 for(let j=0;j<10&&s.battle;j++)A.turn(s,'special',zero,100000*i+50000);
 assert.equal(s.wins,i+1);A.heal(s);
}
assert(s.team[0].level>3);
const gold=s.gold;assert(A.claim(s));assert.equal(s.gold,gold+60);assert(!A.claim(s));
for(const k of [3,0,2,4,5]){
 assert(A.start(s,k,k,500000));
 assert.equal(A.turn(s,'stones',zero,500000).result,'catch');
}
assert.equal(s.team.length,6);assert.equal(s.reserve.length,1);
assert(A.lead(s,0,true));assert.equal(s.team[0].id,'minzhopp');
assert(A.claim(s));assert(!A.claim(s));assert.equal(s.super,3);
assert(A.buy(s,'stones'));assert.equal(s.gold,gold+60+40-12);
assert(A.valid(s));
assert(session.save());assert.equal(data.size,2);assert.equal(data.get('original'),'unverändert');
const fresh=A.fresh();fresh.team[0].hp=1;
A.start(fresh,0,0);assert.equal(A.turn(fresh,'basic',high).result,'loss');
assert(A.valid(fresh));assert.equal(fresh.team[0].hp,41);
const stale=A.open(()=>storage);
s.gold++;session.save();assert(!stale.save());
for(const bad of ['{','null','{}','{"version":42}']){
 data.set(A.key,bad);assert(!A.open(()=>storage).save());assert.equal(data.get(A.key),bad);
}
assert(!A.open(()=>{throw Error('Storage unavailable')}).save());
assert(!A.open(()=>({getItem:()=>null,setItem(){throw Error('Quota')}})).save());
console.log('Battle, catch, XP, roster, quests, economy and isolated storage OK');
const household=A.fresh();A.prepare(household);
assert(A.gift(household,'oak'));assert(!A.gift(household,'oak'));assert.equal(household.gold,41);
assert(A.gift(household,'south'));assert(!A.gift(household,'south'));assert.equal(household.stones,12);
assert(!A.sell(household,household.team[0]));
for(let i=0;i<8;i++){
 const m={id:'blubbi',hp:17,xp:0,level:2+i};household.reserve.push(m);
 const before=household.gold;
 assert(A.sell(household,m));assert(!A.sell(household,m));assert.equal(household.gold,before+Math.round(30*(1+m.level/10)));
}
assert.equal(household.exhibits.length,6);assert.equal(household.exhibits[0].level,9);
assert(A.valid(household));console.log('One-time gifts and reserve-only sales OK');
const legacy=A.fresh(),injured={id:'pilzknirps',level:4,hp:3,xp:0};
legacy.reserve.push(injured);legacy.exhibits=[{...injured}];
legacy.battle={slot:1,enemy:{id:'blubbi',level:2,hp:34,xp:0},fails:0};
A.prepare(legacy);A.prepare(legacy);
assert.equal(legacy.guide.pilzknirps.caught,2);assert.equal(legacy.guide.blubbi.fought,1);
assert.equal(A.usePotion(legacy,injured),0);A.turn(legacy,'run');
assert.equal(A.usePotion(legacy,legacy.team[0]),0);
assert.equal(A.usePotion(legacy,{...injured}),0);
assert.equal(A.usePotion(legacy,injured),25);assert.equal(A.usePotion(legacy,injured),19);
assert.equal(legacy.potions,0);assert.equal(injured.hp,A.max(injured));
assert(A.sell(legacy,injured));A.prepare(legacy);assert.equal(legacy.guide.pilzknirps.caught,2);
assert.equal(s.guide.blubbi.defeated,3);assert.equal(s.guide.blubbi.fought,5);assert.equal(s.guide.blubbi.caught,1);
console.log('Guide migration, encounter counts and potion limits OK');

// Even fights stay short at every level, and potions keep their value.
for(const level of [3,5,10,20,40,80,150,250])for(const [me,foe] of [['hainfenn','minzhopp'],['hainfenn','mx0391'],['glutdrak','sturmfalke']]){
 const b=A.fresh(),m=b.team[0];Object.assign(m,{id:me,level});m.hp=A.max(m);A.prepare(b);
 assert(A.start(b,20,A.ids.indexOf(foe),0,level));
 let n=0,r;do{r=A.turn(b,'special',()=>.5,0);n++}while(r.result==='turn');
 assert.equal(r.result,'win');assert(n>=2&&n<=7,me+' '+foe+' '+level+': '+n);
}
const tank=A.fresh(),big=tank.team[0];Object.assign(big,{level:80,hp:10});tank.superpotion=1;A.prepare(tank);
assert.equal(A.usePotion(tank,big),A.potion(big));assert(A.potion(big)>160);
assert(A.start(tank,20,1,0,2));
assert.equal(A.turn(tank,'superpotion',()=>.5).healed>0,true);assert.equal(tank.superpotion,0);
assert.equal(A.turn(tank,'superpotion'),null);
console.log('Fight length, scaled potions and super potion in battle OK');
