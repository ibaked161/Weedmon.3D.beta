'use strict';
// Share the monster sheets between wild encounters and arenas.
const ArenaArt=(()=>{
 const sources=new Map();
 function image(file){
  if(!sources.has(file)){
   const img=photo(file,file==='leaders'?'webp?v=19':'webp');
   sources.set(file,img);
   img.onerror=()=>{if(sources.get(file)===img)sources.delete(file)};
  }
  return sources.get(file);
 }
 function sheet(page){return image(page===3?'young':'rivals'+page)}
 function load(a){
  const files=new Set(['room6','leaders']);
  for(const id of a.team){
   const spec=Adventure.rivals[id];
   if(spec)files.add('rivals'+spec[1]);
  }
  return Promise.all([...files].map(file=>image(file).decode()));
 }
 function draw(g,spec,col,x,y,size,mirror){
  const [,page,row]=spec,img=sheet(page);
  g.save();g.translate(x+size/2,y+size/2);if(mirror)g.scale(-1,1);
  g.drawImage(img,col*240+2,row*240+2,236,236,-size*.5,-size*.5,size,size);
  g.restore();
 }
 const inks=['#3cbd6c','#ff6141','#499eff','#b5c82f','#df8b38','#55cbbd','#ffd138','#83d5ff'];
 const symbols=[
  'M0 25 Q-29 12 -6 -15 L21 -26 Q33 10 0 25 M0 25 L11 -6 L-8 9Z',
  'M-1 -29 Q27 -10 19 14 Q9 34 -12 23 Q-32 10 -16 -12 L-12 1 Q1 -9 -1 -29',
  'M0 -29 Q30 4 16 19 Q0 35 -16 19 Q-30 4 0 -29',
  'M-4 -1 C-35 -46 -38 16 -11 8 Q-32 29 -5 22 L0 10 L5 22 Q32 29 11 8 C38 16 35 -46 4 -1 Z',
  'M-28 14 L-11 -19 L-4 -8 L6 -27 L29 17 L15 24 L-12 24 Z',
  'M-26 -21 L24 -21 Q23 -9 6 -5 L21 -5 Q16 6 -1 9 L11 9 Q4 26 -20 26 Z',
  'M-1 -27 L22 -27 L6 -5 L21 -5 L-11 30 L-4 5 L-20 5 Z',
  'M-6 -26 L6 -26 L6 -10 L20 -18 L26 -7 L12 0 L26 7 L20 18 L6 10 L6 26 L-6 26 L-6 10 L-20 18 L-26 7 L-12 0 L-26 -7 L-20 -18 L-6 -10Z'
 ];
 function medal(g,type){
  const i=Adventure.types.indexOf(type),ink=inks[i];
  g.save();g.scale(g.canvas.width/160,g.canvas.height/160);g.translate(80,74);
  const gold=g.createLinearGradient(-18,-62,21,64);
  for(const [p,c] of [[0,'#fff9bb'],[.32,'#ffb334'],[.53,'#fff2a1'],[.87,'#b56324'],[1,'#ffcf60']])gold.addColorStop(p,c);
  for(const h of [-1,1]){
   g.save();g.scale(h,1);g.fillStyle='#bd3840';
   g.fill(new Path2D('M4 20 L34 16 L57 78 L36 68 L23 83Z'));
   g.fillStyle=gold;g.fill(new Path2D('M12 28 L18 26 L34 68 L29 73Z'));g.restore();
  }
  function disk(r,c){g.fillStyle=c;g.beginPath();g.arc(0,0,r,0,2*Math.PI);g.fill()}
  disk(61,'#793e1d');disk(58,gold);disk(50,'#2a2335');disk(47,gold);disk(43,'#172a39');
  for(let j=0;j<12;j++){
   g.rotate(Math.PI/6);g.fillStyle='#fff9ce';g.fillRect(-2,-56,4,4);
  }
  const p=new Path2D(symbols[i]);
  g.fillStyle=ink;g.strokeStyle='#ffedaf';g.lineJoin='round';g.lineWidth=2;g.fill(p);g.stroke(p);
  g.fillStyle='#ffffffdf';g.fill(new Path2D('M-34 -54 L-31 -43 L-20 -40 L-31 -37 L-34 -26 L-37 -37 L-48 -40 L-37 -43Z'));
  g.restore();
 }
 return {image,sheet,load,draw,medal};
})();

function arenaBook({s,page,box,el,art,button,map}){
 function show(){
  page('Meine Orden',undefined,'Arenen · '+s.badges.length+' gewonnen');
  if(!s.badges.length)el('p','guideHint','Besiege alle drei Mons einer Arena, um ihren Orden zu erhalten. Rückkämpfe bringen EP und Taler.');
  for(const b of [...s.badges].reverse()){
   const row=box('box row medalRow');
   ArenaArt.medal(art(row,180),b.type);
   const desc=box('',row);el('b','',b.type+'-Orden',desc);
   el('small','',b.town+' · '+b.leader,desc);
  }
  if(MW.isCave(hero.x,hero.y)){el('p','guideHint','Verlasse die Höhle, um eine Arena zu besuchen.');return}
  el('div','caption','Arenen in der Umgebung');
  const ci=Math.floor(hero.x/MW.CELL),cj=Math.floor(hero.y/MW.CELL),choices=[];
  for(let x=ci-4;x<=ci+4;x++)for(let y=cj-4;y<=cj+4;y++){
   const town=MW.settlement(x,y);
   if(!town?.town)continue;
   const house=town.houses.find(h=>h.kind==='arena');
   if(!house)continue;
   const a=Adventure.arenaFor(town,MW.hash);
   choices.push({a,house,dist:Math.hypot(hero.x-house.door.x,hero.y-house.door.y)});
  }
  const visible=choices.sort((a,b)=>a.dist-b.dist);
  if(!visible.length)el('p','guideHint','Hier ist keine Arena in der Nähe.');
  for(const {a,house} of visible){
   const dest={...house.door,house,label:'Arena '+a.town};
   const won=s.badges.some(b=>b.key===a.key);
   const b=button((won?'✓ ':'')+a.town,()=>map(dest,show),'wide gymRoute',undefined,false,a.type+' · Lv. '+a.level+'–'+(a.level+4)+'  ›');
   b.dataset.arena=a.key;
  }
 }
 return show;
}
