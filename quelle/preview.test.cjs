// Optional integration test with real canvas rendering. Requires @napi-rs/canvas.
const {createCanvas,Path2D,Image:Bitmap}=require('@napi-rs/canvas');
const vm=require('node:vm'),fs=require('node:fs'),assert=require('node:assert/strict');
const read=f=>fs.readFileSync(__dirname+'/../'+f);
const elements={},events={},decoded=[];
const canvas=(w=1,h=1)=>createCanvas(w,h);
for(const [,id] of read('index.html').toString().matchAll(/ id="([^"]+)"/g)){
 const el=elements[id]=['scene','portrait','terrain'].includes(id)?canvas(240,240):{};
 Object.assign(el,{style:{setProperty(){}},classList:{add(){},remove(){}},append(){},setAttribute(){},
  addEventListener(name,fn){events[id+name]=fn},showModal(){this.open=true},close(){this.open=false;this.onclose()},hidden:id==='panel'});
}
let frame;
const context=vm.createContext({
 Path2D,MW:require('../world'),performance,innerWidth:390,innerHeight:844,devicePixelRatio:3,
 document:{getElementById:id=>elements[id],createElement:()=>canvas(),querySelectorAll:()=>[],addEventListener(){}},
 window:{addEventListener(){}},matchMedia:()=>({matches:false}),
 requestAnimationFrame(fn){frame=fn},setTimeout(){},clearTimeout(){},
 Image:function(){
  const image=new Bitmap();image.style={};
  image.addEventListener=(event,listener)=>{
   if(event==='load')image.decode().then(listener);
   if(event==='error')image.decode().catch(listener);
  };
  Object.defineProperty(image,'src',{set(value){
   const set=Object.getOwnPropertyDescriptor(Bitmap.prototype,'src').set;
   set.call(image,read(value.split("?")[0]));const ready=image.decode();image.decode=()=>ready;decoded.push(ready);
  }});
  return image;
 }
});
const run=code=>vm.runInContext(code,context);
run(read('adventure.js').toString());
run(read('arena.js').toString());
run(read('field.js').toString());
run(read('landscape.js').toString());
run(read('preview.js').toString());
function snapshot(name){
 if(!process.env.PREVIEW_DIR)return;
 const {W,H,dpr,X,Y,S,day,dark,night}=run('({W,H,dpr,X,Y,S,day,dark,night})');
 const img=canvas(Math.round(W*dpr),Math.round(H*dpr)),g=img.getContext('2d');
 g.scale(dpr,dpr);
 g.drawImage(night?dark:day,X+93*S,Y+(127*.77-14)*S,62*S,28*S);
 g.drawImage(elements.scene,0,0,W,H);
 fs.writeFileSync(process.env.PREVIEW_DIR+'/'+name+'.png',img.toBuffer('image/png'));
}
(async()=>{
 await Promise.all(decoded);await new Promise(resolve=>setImmediate(resolve));
 frame(1000);snapshot('start');
 const atlas=run('evolved');
 assert.equal(atlas.naturalWidth,1920);assert.equal(atlas.naturalHeight,960);
 const cell=canvas(240,240).getContext('2d');
 for(let row=0;row<4;row++)for(let col=0;col<8;col++){
  cell.clearRect(0,0,240,240);
  cell.drawImage(atlas,240*col,240*row,240,240,0,0,240,240);
  const rgba=cell.getImageData(0,0,240,240).data;
  let solid=0;
  for(let i=0;i<240*240;i++)if(rgba[i*4+3]>8){
   const x=i%240,y=Math.floor(i/240);
   if(x<2||y<2||x>=238||y>=238)assert.fail('Clipped frame '+row+','+col+' at '+x+','+y);
   solid++;
  }
  assert(solid>2000);
 }
 assert.equal(run('mons.naturalHeight'),1680);
 assert.equal(run('mons.naturalWidth'),1920);
 assert.equal(run('new Set(wild.map(m=>m.kind)).size'),6);
 for(const id of [0,1,2,3,5,6]){
  const [clientX,clientY]=run(id===6?'fox.hit':'wild['+id+'].hit');
  assert(clientX>0&&clientX<390&&clientY>0&&clientY<844);
  events.scenepointerdown({isPrimary:true,clientX,clientY});
  assert.equal(elements.dex.open,true);assert.equal(run('selected'),id);elements.close.onclick();
 }
 // The newer forms load separate sheets. Decode each before its first draw on the native canvas.
 await run('Promise.all(Adventure.ids.map((_,k)=>restingSheet(k)[0].decode()))');
 elements.browse.onclick();
 const count=run('Adventure.ids.length');
 assert.equal(run('species.length'),count);
 for(let i=0;i<count;i++){
  const p=elements.portrait.getContext('2d').getImageData(0,0,240,240).data;
  assert(p.some(x=>x>0),run('Adventure.ids[selected]+" frame "+painted'));elements.forward.onclick();
 }
 assert.equal(run('selected'),6);elements.back.onclick();assert.equal(run('selected'),5);
 elements.close.onclick();run('gameHour=()=>23;move(1);move(1);draw(1.7)');assert.equal(run('night'),1);snapshot('nacht');
 run('gameHour=()=>12');run('go(141,127,true)');
 run('for(let i=0;i<400;i++)move(.05);draw(5)');snapshot('bridge');
 assert.equal(run('hero.x'),141.5);
 run('go(111,126,true)');run('for(let i=0;i<400;i++)move(.05);draw(10)');
 assert.equal(run('hero.x'),111.5);
 run('minimal=true;mode=0;resize();draw(0)');
 console.log('Mobile canvas, taps, '+count+' portraits, night, bridge, return and reduced motion OK');
})().catch(err=>{console.error(err);process.exitCode=1});
