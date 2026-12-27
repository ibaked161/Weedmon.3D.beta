'use strict';
// This scene only paints the transition. A confirmed change has already been
// saved, so closing the dialog or watching a preview cannot grant another one.
function playEvolution(g,from,into,drawMon,skip,complete){
 const [accent,pale,deep]={
  glutdrak:['#ff6c29','#fff4b2','#771a10'],
  gletscherrobbe:['#9ae8ff','#ffffff','#144d93'],
  donnerigel:['#ffdc2f','#fffab7','#362384'],
  mx1747:['#b5e639','#fcefd0','#483d35'],
  mx1705:['#19ed96','#ecffbe','#123f3f'],
  kaiserpingeis:['#9ad4ff','#ffffff','#1c2f70'],
  glutkeiler:['#ff7a24','#ffe9a0','#6b150c'],
  funkenfalter:['#ffc524','#fff6b8','#2c3f94'],
  wellenhai:['#46a4f2','#d2f3ff','#14305e'],
  hainfenn:['#70ec80','#fcf8aa','#124332'],
  blubbon:['#47dafa','#c4faff','#153770'],
  honigfuerstin:['#ffac29','#fff0a2','#642c1a'],
  pilzmeister:['#cf87fd','#ffceef','#47246a']
 }[into]||{
  Natur:['#8fe05a','#f6ffb8','#1d4a24'],Feuer:['#ff7a24','#ffe9a0','#6b150c'],Wasser:['#47b4fa','#d2f3ff','#14305e'],
  Insekt:['#f58ab8','#fff0c0','#4a2240'],Stein:['#ffa03a','#fff0c8','#3f332c'],Luft:['#a884ff','#fff2b0','#241c58'],
  Elektro:['#ffd52a','#fffab7','#2c2a72'],Eis:['#8fdcff','#ffffff','#1b4c96']
 }[Adventure.stats[into][0]];
 const full=PI*2,started=performance.now(),duration=2950;
 let lastFrame=-1,ended=false;
 const ease=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
 function disk(x,y,r,c){
  g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,full);g.fill();
 }
 function halo(x,y,r,c,opacity){
  g.save();g.globalAlpha*=opacity;
  const light=g.createRadialGradient(x,y,0,x,y,r);
  light.addColorStop(0,c);light.addColorStop(1,c+'00');
  g.fillStyle=light;g.fillRect(x-r,y-r,2*r,2*r);g.restore();
 }
 function mote(i,x,y,r,t){
  g.save();g.translate(x,y);g.rotate(i+t*4);
  if(i%3===0){
   g.fillStyle=pale;g.beginPath();
   for(let j=0;j<8;j++){
    const a=PI*j/4,d=j%2?r*.25:r;g.lineTo(cos(a)*d,sin(a)*d);
   }
   g.closePath();g.fill();
  }else if(into==='hainfenn'){
   g.fillStyle=i%2?accent:'#d7ee5c';
   g.beginPath();g.moveTo(-r,0);g.quadraticCurveTo(0,-r,r,0);g.quadraticCurveTo(0,r,-r,0);g.fill();
   g.strokeStyle=pale;g.lineWidth=1.5;g.beginPath();g.moveTo(-r,0);g.lineTo(r*.7,0);g.stroke();
  }else if(into==='blubbon'){
   disk(0,0,r,'#5eeaff44');g.strokeStyle=pale;g.lineWidth=1.6;g.stroke();disk(-.25*r,-.51*r,r*.22,'white');
  }else if(into==='honigfuerstin'){
   g.beginPath();for(let j=0;j<6;j++)g.lineTo(r*cos(j*PI/3),r*sin(j*PI/3));
   g.closePath();g.strokeStyle=accent;g.lineWidth=2;g.stroke();g.fillStyle='#ffaf334d';g.fill();
  }else{
   halo(0,0,r*2,accent,.54);disk(0,0,r*.54,i%2?pale:accent);
  }
  g.restore();
 }
 function paint(t,now){
  const wind=ease(t/.48),burst=ease((t-.49)/.29),glow=wind*(1-burst);
  const reveal=ease((t-.47)/.19);
  g.fillStyle='#081a23';g.fillRect(0,0,640,640);
  halo(320,335,492,deep,1);halo(320,326,308,accent,.34+.43*glow);
  // A slow rotating fan and two counter-rotating bands on the ground.
  g.save();g.translate(320,315);g.rotate(t*.58);
  const rays=g.createRadialGradient(0,0,55,0,0,422);
  rays.addColorStop(0,pale);rays.addColorStop(1,accent+'00');
  g.fillStyle=rays;g.globalAlpha=.16+.5*glow;
  for(let i=0;i<22;i++){
   g.rotate(full/22);g.beginPath();g.moveTo(0,0);g.lineTo(420,-13);g.lineTo(420,24+i%3*12);g.fill();
  }
  g.restore();
  g.save();g.translate(320,510);g.scale(1,.25);
  halo(0,0,281,accent,.63);
  for(let j=0;j<3;j++){
   const r=164+j*28+glow*24;
   g.lineWidth=j===1?9:4;g.strokeStyle=j===1?pale:accent;
   g.beginPath();g.arc(0,0,r,0,full);g.stroke();
   g.rotate(t*(j===1?-2:1.6));
   for(let i=0;i<12;i++){
    g.rotate(PI/6);disk(r,0,7,pale);
   }
  }
  g.restore();
  for(let i=0;i<68;i++){
   const a=i*2.39996+t*(2+i%4),r=(148+rand(i+89)*292)*(1-.83*wind+.91*burst);
   const x=320+cos(a)*r,y=303+sin(a)*r*.94-23*t;
   g.globalAlpha=.43+.53*(.5+.5*cos(i+t*7));
   mote(i,x,y,4+rand(i+52)*10,t);
  }
  g.globalAlpha=1;
  const id=t<.51?from:into;
  const k=Adventure.ids.indexOf(id);
  const col=minimal?0:Math.floor(now*species[k][3]/1000)%8;
  const size=(t<.51?406:468)*(1-.21*glow+.08*sin(reveal*PI));
  drawMon(g,{id},col,320-size/2,300-size/2-glow*32,size);
  // Cover the swap with a local bloom, never a full-screen flash.
  if(t>.21&&t<.78){
   const f=ease((t-.21)/.27)*(1-ease((t-.54)/.24));
   halo(320,280,318*f,accent,f);
   disk(320,280,192*f,pale+Math.round(f*255).toString(16).padStart(2,'0'));
   halo(320,280,196*f,'#fffdf4',f);
  }
  if(t>.51&&t<.91){
   const p=(t-.51)/.4;g.globalAlpha=1-p;
   g.beginPath();g.arc(320,280,171+251*p,0,full);
   g.lineWidth=8-6*p;g.strokeStyle=pale;g.stroke();g.globalAlpha=1;
  }
 }
 function finish(){
  if(ended||!g.canvas.isConnected||!$('play').open)return;
  ended=true;paint(1,performance.now());complete();
 }
 function frame(now){
  if(ended||!g.canvas.isConnected||!$('play').open)return;
  const t=(now-started)/duration;
  if(t>=1){finish();return}
  if(now-lastFrame>=1000/(mode===0?20:30)){paint(t,now);lastFrame=now}
  requestAnimationFrame(frame);
 }
 skip.onclick=finish;
 if(minimal)finish();else{paint(0,started);requestAnimationFrame(frame)}
}
