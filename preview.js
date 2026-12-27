'use strict';
const $=id=>document.getElementById(id),canvas=$('scene'),ctx=canvas.getContext('2d',{alpha:true,desynchronized:true}),T=MW.TILE,sy=.77;
const clamp=(x,a,b)=>Math.max(a,Math.min(x,b)),{sin,cos,PI}=Math,rand=i=>MW.hash(i,53,18);
const hero={x:111.5,y:126.5,dir:0,walk:0},fox={x:110.37,y:126.58,dir:0,walk:0},follow={x:111.5,y:125.54};
let trail=[{...fox}],route=[],next=null,marker=null,tour=false,night=0,targetNight=0,mode=1,zoom=.8,goalZoom=.8,W,H,S,dpr,X,Y,last=0,prev=0,frames=0,autoScale=1.65,minimal=matchMedia('(prefers-reduced-motion: reduce)').matches;
const photo=(file,ext='webp')=>{const i=new Image();i.src=file+'.'+ext;return i},day=photo('town'),actors=photo('actors','webp?v=20'),mons=photo('mons','webp?v=22'),dark=photo('night');
const field=createField(Adventure,MW),treasureArt=photo('treasure');
const land=createLandscape();
const heightImage=photo("height","png"),shade=photo('shade','webp?v=20');
let depths,gameplay=null,rooms=null;
const wardrobe=photo('wardrobe','webp?v=20'),evolved=photo('evolutions','webp?v=21');
let look=0,partnerKind=6;
const shadows=new Map();
function shadowFor(sheet){
 if(sheet===actors)return shade;
 if(!shadows.has(sheet)){
  const mask=document.createElement('canvas');
  mask.width=sheet.naturalWidth/2;mask.height=sheet.naturalHeight/2;
  const g=mask.getContext('2d');
  g.drawImage(sheet,0,0,mask.width,mask.height);g.globalCompositeOperation='source-in';
  g.fillStyle='#241a31';g.fillRect(0,0,mask.width,mask.height);
  shadows.set(sheet,mask);
 }
 return shadows.get(sheet);
}
// Use the same outfit in the street, inside a building and in the dialogue.
function npcFrame(i,local){
 if(!local||!wardrobe.naturalWidth)return [actors,6,i];
 const n=local.name;
 if(local.role==='healer')return n.startsWith('Heilerin')?[actors,6,1]:[wardrobe,9,4];
 if(local.role==='merchant')return n.startsWith('Händlerin')?[actors,6,2]:[wardrobe,9,5];
 if(local.role==='elder')return n.startsWith('Bürgermeisterin')?[wardrobe,9,3]:[actors,6,0];
 if(n==='Kind')return [actors,6,3];
 return [wardrobe,9,/in$|Gelehrte/.test(n)?3:/Bauer|Schmied|Hirte/.test(n)?2:1];
}
function costume(choice,direction){
 if(choice&&wardrobe.naturalWidth)return [wardrobe,(choice-1)*3+direction];
 return [actors,direction];
}
heightImage.decode().then(()=>{
 const tmp=document.createElement('canvas');tmp.width=1984;tmp.height=896;
 const pen=tmp.getContext('2d');pen.drawImage(heightImage,0,0);
 const data=pen.getImageData(0,0,1984,896).data;depths=new Uint8Array(1984*896);
 for(let i=0;i<depths.length;i++)depths[i]=data[i*4];
 tmp.width=1;
});
// Every partly hidden actor owns its scratch canvas. The covered area is a path of
// pixel runs: Safari keeps an outdated copy of canvases filled with putImageData.
const scratch=new WeakMap();
function scratchFor(m,size=240){
 if(!scratch.has(m)){
  const c=document.createElement('canvas');c.width=c.height=size;scratch.set(m,c.getContext('2d'));
 }
 return scratch.get(m);
}
// The orthographic height pass determines which pieces of the baked scenery stand in
// front of a point. The path uses pixels of the height map (32 per tile) from u, v.
function coverPath(u,v,w,h,foot){
 const path=new Path2D();let any=false;
 for(let j=0;j<h;j++){
  const y=v+j,limit=Math.max(15,(foot-j)*2.08+13);
  if(y<0||y>=896)continue;
  for(let i=0,start=-1;i<=w;i++){
   const x=u+i,solid=i<w&&x>=0&&x<1984&&depths[y*1984+x]>limit;
   if(solid&&start<0)start=i;
   else if(!solid&&start>=0){path.rect(start,j,i-start,1.1);start=-1;any=true}
  }
 }
 return any?path:null;
}
function foregroundMask(m,x,y){
 if(!depths||land.outside(x,y/sy))return;
 const u=Math.floor((x-93)*32)-48,v=Math.floor((y-127*sy+14)*32)-76;
 if(m.mu!==u||m.mv!==v){
  m.mu=u;m.mv=v;m.cover=coverPath(u,v,96,96,(y-127*sy+14)*32-v);
 }
 return m.cover&&[u/32+93-x,v/32+127*sy-14-y,m.cover];
}
// Trees and roofs in Sonnenruh are part of one rendered picture. Where they cover the
// hero or the companion, open them softly and show the ground below, as in the forests.
const peeks=[{m:hero,open:0},{m:fox,open:0}];let peekClock=0;
const openness=m=>peeks.find(p=>p.m===m)?.open||0;
const inPeek=m=>peeks.some(p=>p.open>.5&&Math.hypot(m.x-p.m.x,m.y-p.m.y)<1.3);
function covered(m){
 if(!depths||land.outside(m.x,m.y))return false;
 const u=Math.floor((m.x-93)*32),v=Math.floor((m.y*sy-127*sy+14)*32);let n=0;
 for(let j=0;j<44;j+=4)for(let i=-12;i<=12;i+=4)if(depths[(v-j)*1984+u+i]>Math.max(15,j*2.08+13))n++;
 return n>7;
}
function drawPeeks(ride){
 const now=performance.now(),ease=minimal?1:1-Math.exp(-Math.min(1000,now-peekClock)/110);peekClock=now;
 for(const p of peeks){
  const m=p.m,goal=!(ride&&(ride.fly||m===fox))&&covered(m)?1:0;
  p.open+=(goal-p.open)*ease;
  if(p.open<.02){p.open=0;continue}
  if(p.open>.98)p.open=1;
  const y=m.y*sy,u=Math.floor((m.x-93)*32)-88,v=Math.floor((y-127*sy+14)*32)-100;
  if(p.u!==u||p.v!==v){p.u=u;p.v=v;p.path=coverPath(u,v,176,176,100)}
  if(!p.path)continue;
  const g=scratchFor(p,352),left=u/32+93,top=v/32+127*sy-14;
  g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.clearRect(0,0,352,352);
  g.setTransform(64,0,0,64,-left*64,-top*64);
  land.ground(g,left,top,5.5,5.5);
  if(night>0){g.fillStyle='rgba(10,20,64,'+night*.63+')';g.fillRect(left,top,5.5,5.5)}
  g.globalCompositeOperation='destination-in';
  const r=(ride&&m===hero?2.5:m===hero?2.15:1.85),cy=y-.5,soft=g.createRadialGradient(m.x,cy,r*.6,m.x,cy,r);
  soft.addColorStop(0,'rgba(0,0,0,'+.93*p.open+')');soft.addColorStop(1,'rgba(0,0,0,0)');
  g.fillStyle=soft;g.fillRect(left,top,5.5,5.5);
  g.setTransform(2,0,0,2,0,0);g.fillStyle='#000';g.fill(p.path);
  ctx.drawImage(g.canvas,left,top,5.5,5.5);
 }
}
const base=$('base'),shadeLayer=$('evening');base.append(day,dark);dark.style.opacity=0;
const start=()=>{if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',start,{once:true});return}resize();draw(0);gameplay?.ready();$('load').classList.add('hide');requestAnimationFrame(frame)};
Promise.all([...[0,1,2,3].map(i=>ArenaArt.sheet(i).decode()),land.ready,day.decode(),actors.decode(),mons.decode(),evolved.decode(),wardrobe.decode().catch(()=>null)]).then(start).catch(()=>{$('load').textContent='Fehler beim Laden. Bitte die Vorschau neu öffnen.'});
function resize(){
 W=innerWidth;H=innerHeight;dpr=Math.max(.58,Math.min(devicePixelRatio,[.65,autoScale,2][mode],Math.sqrt(2350000/(W*H))));
 if(canvas.width!==Math.round(W*dpr)||canvas.height!==Math.round(H*dpr)){canvas.width=Math.round(W*dpr);canvas.height=Math.round(H*dpr)}ctx.setTransform(dpr,0,0,dpr,0,0);ctx.imageSmoothingEnabled=true;
}
window.addEventListener('resize',resize);
let infoTimer;function message(s,t=2600){clearTimeout(infoTimer);$('tip').textContent=s;$('tip').classList.remove('hide');infoTimer=setTimeout(()=>{$('tip').classList.add('hide')},t)}
function quiet(){clearTimeout(infoTimer);$('tip').classList.add('hide')}
// The clock of the main game: a day lasts 24 minutes. Dusk starts at 18, night at 21,
// dawn at 4 and the day at 7 o'clock. Both games therefore share the same time of day.
function gameHour(){return Date.now()/60000%24}
function darkness(h=gameHour()){return h>=21||h<4?1:h>=18?(h-18)/3:h<7?(7-h)/3:0}
dark.onerror=()=>{setTimeout(()=>{dark.src='night.webp?retry='+Date.now()},9000)};
function updateLight(){if(dark.complete&&dark.naturalWidth)targetNight=Math.round(darkness()*90)/90}
function setGraphics(n){mode=n;resize()}
function scale(k){goalZoom=clamp(goalZoom*k,.68,1.96)}
// Reihenfolge im Atlas mons.webp, anschließend der Begleiter aus actors.webp.
const species=[
 ['Glutdrak','Feuer','Sein Rückenkamm lodert so hell, dass er nachts den Weg leuchtet.',8,'#ffb17a'],
 ['Blubbi','Wasser','Pustet zur Begrüßung schimmernde Blasen in die Luft.',6,'#91e4ff'],
 ['Honigwirr','Insekt','Summt fröhlich zwischen den Blumen rund um Sonnenruh.',16,'#ffda7c'],
 ['Pilzknirps','Natur','Tut gern so, als wäre es ein ganz gewöhnlicher Pilz.',5,'#c7ed82'],
 ['Mooskrabb','Stein','Auf seinem Panzer wächst Moos, das es sorgfältig pflegt.',4,'#e2c7af'],
 ['Minzhopp','Natur','Riecht nach frischer Minze und springt höher als ein Zaun.',7,'#acf7be'],
 ['Laubfenn','Natur','Versteckt sich gern in hohem Laub und wedelt mit seinem Blätterschweif.',4,'#c7ed82'],
 ['Hainfenn','Natur','Trägt eine Krone aus Gold, die ihm der alte Wald geschenkt haben soll.',6,'#adf18d'],
 ['Blubbon','Wasser','Herrscht über die Blasen des Silberflusses mit ruhiger Würde.',7,'#94dfff'],
 ['Honigfürstin','Insekt','Ihr Honig gilt in Sonnenruh als das Beste, was es gibt.',15,'#ffdc7f'],
 ['Pilzmeister','Natur','Kennt jeden Pilz im Südwald beim Namen.',5,'#e1bcff']
];
const fieldNotes={
 mx1428:'Zwischen seinen Steinen glühen Funken, selbst wenn es schläft.',
 mx0391:'Dreht seine Kristallspitzen zum Licht am Höhleneingang.',
 mx1747:'Auf seinem Rücken wächst eine kleine Wiese aus grünem Kristall.',
 mx0319:'Mit seinem goldenen Stachel tastet es im Sand nach Erz.',
 mx0975:'Seine Opale leuchten in allen Farben, sobald es einen vertrauten Schritt hört.',
 mx1705:'Trägt seinen grünen Panzer selbst durch den dichtesten Sumpf.',
 mx1746:'Auf dem kleinen Basaltkopf wächst ein Büschel leuchtendes Moos.',
 mx1704:'Bei Gefahr zieht es den Kopf ein. Nur die grüne Spitze bleibt zu sehen.',
 sturmfalke:'Jagt im Sturm und lässt sich von starken Böen weit nach oben tragen.',
 wolkenschaf:'Seine Wolle ist so leicht, dass es an windigen Tagen davonschwebt.',
 daemmerflaum:'Wird erst in der Abenddämmerung so richtig munter.',
 flockenrobbe:'Rutscht auf dem Bauch über verschneite Hänge und quiekt dabei vor Freude.',
 gletscherrobbe:'Seine Eiszacken schmelzen nie, nicht einmal im Hochsommer.',
 pingeis:'Watschelt tapsig über das Eis und rutscht am liebsten auf dem Bauch.',
 zitterigel:'Seine Stacheln knistern, wenn man es streichelt. Es mag das trotzdem.',
 donnerigel:'Rollt sich bei Gewitter zusammen und lädt seine Stacheln mit Blitzen auf.',
 sturmling:'Eine kleine Gewitterwolke mit schlechter Laune. Bei Sturm ist es am glücklichsten.',
 glutling:'Die Flamme an seiner Schwanzspitze verrät, wie es sich gerade fühlt.',
 glutferkel:'Wühlt in heißer Asche nach Leckereien. Riecht immer nach Lagerfeuer.',
 teichkroet:'Trägt ein Seerosenblatt als Hut und quakt bei Regen besonders laut.',
 hornkaefer:'Sein goldenes Horn ist härter als Stein. Er trägt es mit Stolz.',
 kaiserpingeis:'Trägt eine Krone aus ewigem Eis und führt ganze Kolonien an.',
 glutkeiler:'Seine flammende Mähne lodert umso heller, je wütender er ist.',
 glimmraupe:'Ihre Fühler leuchten nachts wie zwei kleine Laternen.',
 funkenfalter:'Verstreut beim Flattern knisternde Funken. Ein seltener Anblick!',
 flossling:'Springt bei Sonnenschein aus dem Wasser, um Luftblasen zu fangen.',
 wellenhai:'Zieht pfeilschnell durch Seen und Flüsse. Sein Grinsen sieht gefährlicher aus, als er ist.',
 schattling:'Kichert leise, wenn es Wanderer erschreckt.',
 mondflatter:'Schläft tagsüber kopfüber in Höhlen und jagt im Mondlicht nach Motten.',
 kieselkatz:'Sammelt glatte Steine und legt sie sich als Panzer auf den Rücken.',
 raureiffuchs:'Wo er durch den Schnee läuft, bleiben glitzernde Raureif-Spuren zurück.',
 kristallis:'Wächst langsam in tiefen Höhlen. Sein Inneres glitzert wie ein Sternenhimmel.',
 irrlicht:'Ein kühles, blaues Licht, das Wanderer nachts in die Irre führt.',
 kleeotter:'Bringt angeblich Glück, wenn es am Ufer spielt.',
 reifpanda:'Schüttelt Raureif aus seinem flauschigen Schweif.',
 sternwelpe:'Blickt in klaren Nächten gern zu den Sternen.',
 frostluchs:'Seine Pfoten hinterlassen kleine Froststerne.',
 hagelhirsch:'Sein Geweih trägt kleine gefrorene Hagelkörner.',
 mw271:'Sammelt seine Kraft in den heißen Gesteinsschichten unter der Erde.',
 mw201:'Die Blätter und Ranken an seinem Körper reagieren auf jede Bewegung.',
 mondkauz:'Fliegt lautlos bei Mondaufgang.',
 mw205:'Nur in Gegenden mit starken Mons zeigt er seine schillernden Flügel.',
 polarmotte:'Fliegt sogar durch dichten Schneefall.',
 mw196:'Seine scharfen Gliedmaßen dienen auch der Verteidigung.',
 mw289:'Mit jedem Kampf verhärtet sich seine steinerne Rüstung.',
 mw286:'Bei Gefahr steigen goldene Funken aus seinem Körper.',
 mw310:'Seine Flügel glühen nach jedem Flug noch lange nach.',
 kleehain:'Lässt auf seinen Wegen ganze Kleefelder entstehen.',
 reifschweif:'Sein dichter Ringelschweif schützt ihn vor dem beißendsten Schneesturm.',
 kosmowacht:'Sein Fell funkelt wie ein klarer Sternenhimmel.',
 gletscherluchs:'Jagt über Gletscher, ohne ins Eis einzubrechen.',
 eisgeweih:'Sein vielverzweigtes Eisgeweih wächst in jeder Winternacht weiter.',
 mw281:'Bei Gefahr steigen goldene Funken aus seiner Mähne.',
 mondorakel:'Die leuchtende Sichel auf der Brust dient nachts als verlässlicher Wegweiser.',
 auroramotte:'Ihre Flügel zeichnen Schneekristalle in die eiskalte Nachtluft.',
 mw206:'Erkennt andere Weedmons an ihren Schwingungen.',
 lavastachler:'Die orangefarbenen Kristallplatten auf seinem Rücken leuchten im Dunkeln.',
 mw191:'Verschmilzt mit der Vegetation, solange er ungestört bleibt.',
 mw195:'Spürt schon aus der Ferne, wenn sich jemand der Wiese nähert.',
 mw279:'Wanderer erkennen es an den schweren Spuren im Boden.',
 mw300:'Hinterlässt warme, rauchende Spuren.',
 nachtgalopp:'Galoppiert lautlos durch dunkle Schluchten.',
 donnerrabe:'Kreist bei Gewitter über hohen Bergen.',
 mw210:'Im tiefen Wald schützt es junge Triebe vor wilden Unwettern.',
 mx2086:'Kristalle haben sich um seinen gepanzerten Rücken gelegt.',
 mx0700:'In seiner Wolkenmähne knistern selbst bei Schneefall kleine Blitze.',
 sonnenphoenix:'Schwingt sich aus der Wärme eines Vulkans empor.',
 laternfisch:'Lebt tief unten in Seen. Nur wer geduldig angelt, bekommt ihn je zu Gesicht.',
 abgrundlaterne:'Seine goldene Laterne leuchtet selbst in der schwarzen Tiefe der Seen.',
 funkenkoi:'Seine Schuppen knistern beim Schwimmen.',
 blitzkarpfen:'Seine langen blauen Flossen blitzen bei jedem kräftigen Flossenschlag auf.',
 mw362:'Sein Horn schimmert im Licht des Wassers und zeigt ihm den Weg.',
 narwalkoenig:'Der prächtige spiralförmige Stoßzahn wächst über viele Winter hinweg.',
 seifenqualle:'Steigt bei Regen an die Wasseroberfläche.',
 perlenschimmer:'In ihrem durchscheinenden Schirm spiegeln sich sämtliche Farben des Mondlichts.',
 mw377:'Spürt jede Strömung und nutzt sie zur Orientierung.',
 runenoktopus:'Die goldenen Zeichen auf den langen Armen leuchten bei jeder Flut.',
 schaumrochen:'Gleitet ruhig unter der Oberfläche großer Seen.',
 brandungsmanta:'Über seinen Flossen ziehen weiße Wellenmuster wie auf offenem Meer.',
 schleimschneck:'Hinterlässt eine glänzende Spur, die im Mondlicht schimmert.',
 kristallschneck:'Sein Kristallgehäuse bündelt das Licht zu schillernden Wellen.',
 sumpflurch:'Lächelt immer. Niemand weiß genau, warum.',
 korallenaxol:'Die prächtigen verzweigten Kiemen lesen jede Strömung des Wassers.',
 magnetkrabb:'Zieht kleine Metallstücke mit seinen Scheren an.',
 polkrabbe:'Ihre magnetischen Scheren ziehen metallische Splitter aus dem Sand.',
 bernsteinlaus:'Liebt Baumharz, das wie Bernstein glänzt.',
 bernsteinkoenig:'Sein polierter Bernsteinpanzer schützt Erinnerungen an uralte Wälder.',
 mw156:'Zählt jeden Abend seine Punkte. Es sind immer gleich viele.',
 punktgigant:'Seine roten Panzerplatten reflektieren Licht wie lackierter Stein.',
 akkuwicht:'Lädt seine Energie an warmen Steinen auf.',
 reaktorkaefer:'Ein leuchtender grüner Energiekern versorgt die beweglichen Panzerplatten.',
 lackameise:'Trägt kleine Samen zu ihrem Nest.',
 panzerameise:'Führt Kolonien mit ihren mächtigen Kiefern an.',
 glanzlibelle:'Schwebt blitzschnell zwischen duftenden Blumen.',
 prismenlibelle:'Vier schimmernde Flügel zerlegen Sonnenlicht in helle Spektralfarben.',
 voltmaus:'Sammelt kleine statische Ladungen in den Ohren.',
 voltknall:'Entlädt gespeicherte Energie in hellen Funken.',
 stromhase:'Springt bei Gewitter besonders hoch.',
 blitzlaeufer:'Rennt im Zickzack über die Ostweiden.',
 rankennatter:'Tarnt sich als Ranke und wartet geduldig zwischen den Büschen.',
 felsbrock:'Schläft oft tagelang. Auf seinem Kopf sprießt dann ein kleiner Keimling.',
 kaktling:'Speichert Wasser für Wochen. Seine Blüte öffnet sich nur bei Vollmond.',
 sandskorp:'Gräbt sich tagsüber in heißen Sand ein und lauert auf Beute.',
 eichhorni:'Versteckt Eicheln im ganzen Wald und vergisst die Hälfte davon.',
 rindenbaer:'Auf seinem Kopf wächst ein kleiner Baum. Er schläft im Winter unter dem Laub.',
 felsbock:'Klettert sicher über die steilsten Felsen und stößt gern mit dem Kopf.',
 maulwurz:'Trägt eine kleine Grubenlampe auf dem Kopf und kennt jeden Tunnel.',
 magmolch:'Badet in Lava und glüht danach stundenlang nach.',
 florelle:'Schwebt über Blumenwiesen und bestäubt jede Blüte, die sie findet.',
 schattenflaum:'Ein uraltes Wesen, das den Mooswald in Dunkelheit hüllte.',
 rankenkaiser:'Unter seiner Blattkrone wachsen immer neue schützende Ranken.',
 felsgigant:'Seine Fäuste formen Schluchten; in den Fugen seines Panzers wachsen Pflanzen.',
 dornenkoloss:'Sein massiver Kaktuskörper trägt einen Kranz aus Wüstenblüten.',
 goldskorpion:'Wüstensand poliert seinen goldfarbenen Chitinpanzer bis er glänzt.',
 eichelwacht:'Trägt seinen Schatz aus Eicheln als stolze Rüstung durch den Wald.',
 waldurbaer:'Auf seinem Rücken wächst ein ganzer Hain aus uralten Bäumen und Pilzen.',
 gipfelbock:'Seine monumentalen Hörner tragen die Spuren vieler Bergstürme.',
 minenmaul:'Durchbohrt mit riesigen Klauen sogar die härtesten Erzadern.',
 lavadrakon:'Aus den glühenden Rissen seines Schuppenpanzers fließt flüssiges Gestein.',
 bluetenkaiserin:'Wo ihre majestätischen Blütenflügel vorbeiziehen, sprießen Blumen.'
};
const accents=['#adf18d','#ffb17a','#94dfff','#ffdc7f','#efbd99','#87f3de','#ffe87c','#a1eeff'];
for(const [id,[name,,,type]] of Object.entries(Adventure.extra)){
 species.push([name,type,fieldNotes[id],type==='Luft'?10:7,accents[Adventure.types.indexOf(type)]]);
}
const wild=[
 [0,114.1,127.65,3.2],[1,109.24,129.16,2.5,-1],[2,114.7,123.28,2.25],
 [3,107.53,126.6,2.1,-1],[4,121.85,127.58,2.75],[5,112.18,130.23,2.35],
 [4,138.88,126.28,2.75,-1],[1,144.35,128.42,2.5],[2,132.54,126.53,2.25,-1]
].map(([kind,x,y,size,dir=1],i)=>{
 const step=kind===2?null:[[dir,0],[0,1],[-dir,0],[0,-1]].find(([a,b])=>MW.walk(Math.floor(x+a),Math.floor(y+b)));
 return {kind,x,y,size,dir,step,homeX:x,homeY:y,phase:i*2.7};
});
// Every form has its own walk cycle (front, right, back), loaded when it first
// appears. At rest, or while the file is loading, a Mon turns to the camera.
// All sheets share 240px cells with the feet at 184px.
const walks=new Map();
function walkSheet(kind=partnerKind){
 const id=Adventure.ids[kind];
 let img=walks.get(id);
 if(img)walks.delete(id);
 else{
  img=photo('walk-'+id,'webp?v=24');
  img.onerror=()=>{setTimeout(()=>{if(walks.get(id)===img)walks.delete(id)},8000)};
 }
 // Most recently used last. The limit covers the species of two neighbouring biomes.
 walks.set(id,img);
 if(walks.size>14)walks.delete(walks.keys().next().value);
 return img;
}
const formSizes=[3.2,2.5,2.25,2.1,2.75,2.35,2.5,3,3,2.6,2.6];
const formSize=kind=>formSizes[kind]??({mx1747:2.85,mx0319:2.7,mx0975:2.95,mx1705:2.95,sturmfalke:3,gletscherrobbe:2.65,donnerigel:2.6,glutling:2.6,kaiserpingeis:2.75,glutkeiler:2.85,wellenhai:3,funkenfalter:2.7,reifpanda:2.6,hagelhirsch:3,mw271:2.7,mw201:2.9,mw205:2.7,mw196:2.7,mw289:3,mw286:2.6,mw310:3.8,kleehain:2.8,reifschweif:3,kosmowacht:3,gletscherluchs:2.8,eisgeweih:3.7,mw281:2.8,mondorakel:2.7,auroramotte:3,mw206:2.9,lavastachler:3,mw191:2.7,mw195:2.7,mw279:2.7,mw300:3.2,nachtgalopp:3.4,donnerrabe:3.3,mw210:3.3,mx2086:2.9,mx0700:3.1,sonnenphoenix:3.7,laternfisch:2.6,abgrundlaterne:3.1,funkenkoi:2.4,blitzkarpfen:3.1,mw362:2.6,narwalkoenig:3.3,seifenqualle:2.4,perlenschimmer:2.9,mw377:2.4,runenoktopus:3,schaumrochen:2.7,brandungsmanta:3.4,schleimschneck:2.4,kristallschneck:2.9,sumpflurch:2.3,korallenaxol:2.8,magnetkrabb:2.4,polkrabbe:2.8,bernsteinlaus:2.3,bernsteinkoenig:2.8,mw156:2.2,punktgigant:2.8,akkuwicht:2.3,reaktorkaefer:2.8,lackameise:2.2,panzerameise:2.7,glanzlibelle:2.5,prismenlibelle:2.9,voltmaus:2.2,voltknall:2.8,stromhase:2.3,blitzlaeufer:2.9,rankennatter:2.7,felsbrock:2.9,kaktling:2.5,sandskorp:2.7,eichhorni:2.4,rindenbaer:3.1,felsbock:2.8,maulwurz:2.4,magmolch:2.5,florelle:2.5,schattenflaum:3.1,rankenkaiser:3.3,felsgigant:3.7,dornenkoloss:3.2,goldskorpion:3.4,eichelwacht:3.1,waldurbaer:3.5,gipfelbock:3.4,minenmaul:3.1,lavadrakon:3.3,bluetenkaiserin:3.3}[Adventure.ids[kind]]||2.4);
// Newer forms keep their resting pose in a small file of their own. It is fetched when
// the form first appears, so the roster can grow without a longer start.
const rests=new Map();
function restImage(id){
 let img=rests.get(id);
 if(img)rests.delete(id);
 else{
  img=photo('mon-'+id,'webp?v=3');
  img.addEventListener('error',()=>{setTimeout(()=>{if(rests.get(id)===img)rests.delete(id)},8000)});
 }
 // Most recently used last, so that a long list cannot fill the memory of a phone.
 rests.set(id,img);
 if(rests.size>36)rests.delete(rests.keys().next().value);
 return img;
}
// The resting pose: sheet and row, also used by battles, lists and portraits.
function restingSheet(kind){
 const id=Adventure.ids[kind],extra=Adventure.extra[id];
 if(extra?.[1]===null)return [restImage(id),0];
 return extra?[ArenaArt.sheet(extra[1]),extra[2]]:kind<7?[mons,kind]:[evolved,kind-7];
}
function pose(kind,moving,dir,size){
 const walk=walkSheet(kind);
 if(moving&&walk.naturalWidth)return {sheet:walk,row:Math.abs(dir),size,feet:.766,walk:!flying.has(kind)};
 const [sheet,row]=restingSheet(kind);
 return {sheet,row,size,feet:.766};
}
const companion=()=>pose(partnerKind,(fox.rest??9)<.45,fox.dir,formSize(partnerKind));
const flying=new Set(['honigwirr','honigfuerstin','mx0391','sturmling','sturmfalke','daemmerflaum','funkenfalter','flossling','wellenhai','schattling','mondflatter','irrlicht','mw205','polarmotte','auroramotte','mw195','donnerrabe','sonnenphoenix','laternfisch','abgrundlaterne','funkenkoi','blitzkarpfen','mw362','narwalkoenig','seifenqualle','perlenschimmer','schaumrochen','brandungsmanta','glanzlibelle','prismenlibelle','florelle','bluetenkaiserin'].map(id=>Adventure.ids.indexOf(id)));
const monReady=kind=>restingSheet(kind)[0].naturalWidth>0;
function hover(kind,u){
 return species[kind][0]==='Sturmfalke'?.34+.09*sin(u):kind===5?.24*Math.max(0,sin(u))**2:kind===2||kind===9?.2+.07*sin(u*2):0;
}
function animateMons(t){
 fox.lift=hover(partnerKind,t*2.6);
 if(Math.abs(fox.dir)===1)fox.side=fox.dir;
 for(const m of [...wild,...land.mons]){
  const u=t*2.6+m.phase;
  if(m.step){
   // Walk one tile, look around for a moment, then walk back.
   const swing=cos(u*.37)*1.8,out=sin(u*.37)>0?1:-1,f=.46*(1-clamp(swing,-1,1));
   m.moving=!minimal&&Math.abs(swing)<1;
   m.heading=m.step[0]?m.step[0]*out:m.step[1]*out>0?0:2;
   m.walk=(out>0?f:.92-f)*5;
   m.x=m.homeX+m.step[0]*f;m.y=m.homeY+m.step[1]*f;
   m.dir=m.step[0]*sin(u*.37)>0?-1:1;
  }else if(m.kind===2){
   m.x=m.homeX+.42*sin(u*.53);
   m.y=m.homeY+.24*cos(u);
  }
  m.lift=hover(m.kind,u);
 }
}
const dex=$('dex'),portrait=$('portrait').getContext('2d');
let selected=0,painted=-1;
function showMon(index,encounter=null){
 quiet();
 selected=(index+species.length)%species.length;
 const [name,type,description,,color]=species[selected];
 $('monName').textContent=name;$('type').textContent=type;
 $('description').textContent=description;
 gameplay?.challenge(encounter);
 $('counter').textContent=(selected+1)+' / '+species.length;
 dex.style.setProperty('--accent',color);
 if(!dex.open)dex.showModal();
 painted=-1;showPose(performance.now());
}
// All detail and battle views share the same 240px animation cells.
const pending=new WeakMap();
function paintMon(g,k,col,x,y,size,mirror=false){
 const [sheet,row]=restingSheet(k);
 if(!sheet.naturalWidth){
  // Cards in lists are painted once, so finish them as soon as the file has arrived.
  if(g!==portrait&&g.canvas.width<=320&&g.canvas!==canvas){
   pending.set(g,k);
   sheet.addEventListener('load',()=>{if(pending.get(g)===k){pending.delete(g);paintMon(g,k,col,x,y,size,mirror);g.canvas.onpaint?.()}},{once:true});
  }
  return;
 }
 g.save();g.translate(x+size/2,y+size/2);if(mirror)g.scale(-1,1);
 g.drawImage(sheet,col*240+2,row*240+2,236,236,-size*.5,-size*.5,size,size);g.restore();
}
function showPose(now){
 const col=minimal?0:Math.floor(now*species[selected][3]/1000)%8;
 if(painted===col)return;
 painted=monReady(selected)?col:-1;
 portrait.clearRect(0,0,240,240);
 paintMon(portrait,selected,col,0,0,240);
}
$('browse').onclick=()=>showMon(selected);
$('back').onclick=()=>showMon(selected-1);
$('forward').onclick=()=>showMon(selected+1);
$('close').onclick=()=>dex.close();
dex.onclose=()=>{last=0;prev=performance.now();frames=0};
dex.onclick=e=>{if(e.target===dex)dex.close()};
let swipe;
$('portrait').onpointerdown=e=>{swipe=e.clientX;e.currentTarget.setPointerCapture(e.pointerId)};
$('portrait').onpointerup=e=>{
 const dx=e.clientX-swipe;
 if(Math.abs(dx)>32)showMon(selected+(dx<0?1:-1));
 swipe=undefined;
};
function inspectAt(x,y){
 if(gameplay?.tapHint(x,y))return true;
 let closest=1,match;
 for(const m of [...wild,...land.mons,fox,...npcs,...land.people]){
  if(!m.hit)continue;
  const [cx,cy,w,h]=m.hit;
  const d=((x-cx)/w)**2+((y-cy)/h)**2;
  if(d<closest){closest=d;match=m}
 }
 if(!match)return false;
 if(match.index!=null){gameplay?.talk(match.index,"",match.local);return true}
 showMon(match===fox?partnerKind:match.kind,match===fox?null:match);
 return true;
}
function locationName(){
 return MW.region(Math.floor(hero.x),Math.floor(hero.y));
}
function pathTo(tx,ty){
 const begin=next||hero,x=Math.floor(begin.x),y=Math.floor(begin.y);
 if(!Number.isSafeInteger(tx)||!Number.isSafeInteger(ty)||Math.abs(tx-x)+Math.abs(ty-y)>700)return null;
 return MW.path(x,y,tx,ty,gameplay?.travel.mode||'walk',18000,Math.abs(tx-x)+Math.abs(ty-y)>58?1.32:1);
}
let arrival=null;
function go(tx,ty,auto=false,after=null){
 quiet();
 const p=pathTo(tx,ty);
 if(!p){message('Kein Weg gefunden. Wähle ein näheres Ziel.');return false}
 rooms?.cancel();gameplay?.phone.pause();arrival=after;
 route=p.map(m=>({x:m.x+.5,y:m.y+.5}));marker=route.at(-1)||next;tour=auto&&!!marker;return true;
}
function onSquare(){return hero.x>=95&&hero.x<153&&hero.y>=111&&hero.y<144}
// As in the main game, the strip at the home indicator never starts a walk,
// and neither do taps beside the bar inside a house. The upright bar used indoors in landscape only blocks below it.
function belowBar(y){
 for(const bar of document.querySelectorAll('#edge,.toolbar')){
  const r=bar.getBoundingClientRect();
  if(r.height&&y>=(r.width>r.height?r.top:r.bottom))return true;
 }
 return false;
}
canvas.addEventListener('pointerdown',e=>{if(!e.isPrimary||!S||belowBar(e.clientY))return;
 if(rooms?.active){rooms.tap(e.clientX,e.clientY);return}
 const u=(e.clientX-X)/S,v=(e.clientY-Y)/S,d=land.hit(u,v);
 if(d&&gameplay){gameplay.explore(d);return}
 if(inspectAt(e.clientX,e.clientY)||rooms?.outside(e.clientX,e.clientY))return;
 go(Math.floor(u),Math.floor(v/sy))});
canvas.addEventListener('wheel',e=>{e.preventDefault();if(!rooms?.active)scale(Math.exp(-e.deltaY*.0015))},{passive:false});
window.onkeydown=e=>{
 if(gameplay?.fast.active){e.preventDefault();return}
 if($('play').open)return;
 if(dex.open){
  if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();showMon(selected+(e.key==='ArrowRight'?1:-1))}
  return;
 }
 let v=({ArrowUp:[0,-1],ArrowDown:[0,1],ArrowRight:[1,0],ArrowLeft:[-1,0]})[e.key];if(rooms?.active){if(v||e.key==='Escape'||e.key==='Enter'){e.preventDefault();rooms.key(v,e.key)}return}
 if(v){e.preventDefault();let b=next||hero;go(Math.floor(b.x)+v[0],Math.floor(b.y)+v[1])}if(e.key==='Escape')quiet()};
function step(m,p,budget){
 const dx=p.x-m.x,dy=p.y-m.y,d=Math.hypot(dx,dy);if(d<.00001)return budget;
 const ds=Math.min(d,budget);m.x+=dx*ds/d;m.y+=dy*ds/d;m.walk+=ds*2.85;m.dir=Math.abs(dx)>Math.abs(dy)?(dx>0?1:-1):(dy<0?2:0);return budget-ds
}
function move(dt){
 if(rooms?.active){rooms.move(dt);return}
 let remaining=dt*54/T*(gameplay?.travel.speed()||1);
 while(remaining>0){
 if(!next){next=route.shift();if(!next){marker=null;tour=false;break}}
 remaining=step(hero,next,remaining);if(Math.hypot(hero.x-next.x,hero.y-next.y)<.00001){next=null;if(!route.length)gameplay?.save()}
 let b=trail.at(-1);if(!b||Math.hypot(hero.x-b.x,hero.y-b.y)>.115)trail.push({x:hero.x,y:hero.y})
 }
 let rem=dt*3.85*(gameplay?.travel.speed()||1);fox.moving=false;
 // Larger Mons keep more distance. The trail has about nine points per tile.
 const room=Math.max(0,(companion()?.size??2.16)-1.9);
 while(rem>0&&trail.length>1&&(trail.length>7+Math.round(room*7)||Math.hypot(hero.x-fox.x,hero.y-fox.y)>1.21+room*.6)){
 fox.moving=true;rem=step(fox,trail[0],rem);if(rem>0)trail.shift()
 }
 fox.rest=fox.moving?0:(fox.rest??9)+dt;
 if(!next&&!route.length){
  gameplay?.phone.arrived();if(rooms?.arrive())return;
  if(arrival){const done=arrival;arrival=null;done()}
 }
 follow.x+=(hero.x-follow.x)*(1-Math.exp(-dt*9));follow.y+=(hero.y-.96-follow.y)*(1-Math.exp(-dt*9));
 zoom+=(goalZoom-zoom)*Math.min(1,dt*11);updateLight();night+=clamp(targetNight-night,-dt*.8,dt*.8);
 const label=locationName();if($('place').textContent!==label)$('place').textContent=label;
}
function ellipse(x,y,w,h,c,a=0){ctx.fillStyle=c;ctx.beginPath();ctx.ellipse(x,y,w,h,a,0,PI*2);ctx.fill()}
function glow(x,y,r,c){const g=ctx.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(255,176,54,0)');ctx.fillStyle=g;ctx.fillRect(x-r,y-r,2*r,2*r)}
const lamps=MW.houses.map(h=>[h.x,h.y+h.h+.67]).concat([[106.35,125.4],[115.68,125.41],[115.69,129.52],[106.4,129.42],[136.4,126],[136.4,129.3],[110.4,135.3]]);
const npcs=MW.npcs.map((n,i)=>({x:n.x+(i===5?-.14:.5),y:n.y+.5,dir:0,index:i,small:n.small}));
function actor(m,t,ride){
 const isFox=m===fox,isHero=m===hero,isWild=m.kind!=null,isNPC=!isHero&&!isFox&&!isWild,walking=isFox?m.moving:isHero&&!!next;
 m.hit=null;
 if(isFox&&ride)return;
 if(isWild&&gameplay?.resting(m))return;
 if(isFox&&!monReady(partnerKind)||isWild&&!monReady(m.kind))return;
 const x=m.x,y=m.y*sy;if(x<(-X/S)-2||x>(W-X)/S+2||y<-Y/S-2||y>(H-Y)/S+2)return;
 const mounted=isHero&&ride,pal=isFox?companion():isWild?pose(m.kind,m.moving,m.heading,m.size):null;
 // The resting poses look to the left, the walk cycles look to the right.
 const flip=!pal||isFox&&pal.walk!==undefined?m.dir===-1:isFox?(m.side??1)===1:pal.walk!==undefined?m.heading===-1:m.dir===-1;
 const npc=isNPC?npcFrame(m.index,m.local):null;
 const phase=walking?Math.floor(m.walk*2)%8:0,dir=Math.abs(m.dir),row=isNPC?6:dir,col=mounted?ride.col:pal?(pal.walk?Math.floor(m.walk*2)%8:minimal&&!walking?0:Math.floor(t*species[isFox?partnerKind:m.kind][3]+(m.phase||0))%8):isNPC?npc[2]:phase;
 const [sheet,paintRow]=npc||(mounted?[ride.sheet,ride.row]:pal?[pal.sheet,pal.row]:isHero?costume(look,dir):[actors,row]),lift=mounted?ride.lift:m.lift||0;
 const cell=mounted?180:240,feet=mounted?.692:pal?pal.feet:.766;
 let size=mounted?4.7:pal?pal.size:isHero?2.83:m.small?1.83:2.31;
 const breathe=Math.sin(t*3.5+x)*.014;let tall=size*(1+(walking?0:breathe));
 if(isNPC)m.hit=[X+x*S,Y+(y-.29*tall)*S,Math.max(19,size*S*.245),Math.max(23,tall*S*.35)];
 if(isWild||isFox){
  const offset=isFox ? .265:[.16,.16,.32,.26,.15,.23][m.kind]??.266;
  m.hit=[X+x*S,Y+(y-(offset+feet-.766)*tall-lift)*S,Math.max(17,size*S*(isFox ? .22:.32)),Math.max(18,tall*S*.32)];
 }
 ctx.save();ctx.translate(x,y);
 const hiddenFeet=depths&&!land.outside(x,m.y)&&openness(m)<.5&&!inPeek(m)&&depths[Math.floor((y-127*sy+14)*32)*1984+Math.floor((x-93)*32)]>20;
 if(mounted&&ride.swim){
  for(let i=0;i<2;i++){
   const u=(t*1.6+i*.5)%1;
   ctx.beginPath();ctx.ellipse(0,0,.75+.62*u,.41+.37*u,0,0,PI*2);
   ctx.strokeStyle='rgba(200,252,255,'+(.78*(1-u))+')';ctx.lineWidth=.066;ctx.stroke();
  }
 }
 if(mounted?!ride.swim:!hiddenFeet){
 ellipse(0,0,size*.19,size*.061,'#1b13282f');ellipse(.02,.016,size*.13,size*.044,'#17122b4a');
 if(!mounted&&!pal&&shade.complete&&shade.naturalWidth&&mode!==0&&(mode===2||autoScale>=.85)){
 ctx.save();ctx.globalAlpha=.31-night*.14;ctx.transform(m.dir===-1?-.82:.82,.1,-.77+night*1.52,.23,0,0);ctx.drawImage(shadowFor(sheet),col*120+1,paintRow*120+1,118,118,-size*.5,-tall*.766,size,tall);ctx.restore()
 }
 if(isHero){ctx.strokeStyle='#fffdba';ctx.lineWidth=.039;ctx.globalAlpha=.78;ctx.beginPath();ctx.ellipse(0,0,.54,.265,0,0,2*PI);ctx.stroke();ctx.globalAlpha=1}
 }
 if(lift)ctx.translate(0,-lift);
 if((m.kind===0||isFox&&partnerKind===0)&&night>.05&&mode!==0&&!(pal.walk&&(isFox?m.dir:m.heading)%2===0))glow((flip?-1:1)*(pal.walk?-1.15:1.1),-1.5,.82,'rgba(255,131,32,'+night*.49+')');
 const cut=isHero||isFox?1-openness(m):inPeek(m)?0:1;
 const cover=mounted&&ride.fly||cut<.02?null:foregroundMask(m,x,y-lift);
 if(cover){
  const ink=scratchFor(m);
  ink.globalCompositeOperation='source-over';ink.clearRect(0,0,240,240);ink.save();if(flip){ink.translate(240,0);ink.scale(-1,1)}
  ink.drawImage(sheet,col*cell+2,paintRow*cell+2,cell-4,cell-4,0,0,240,240);ink.restore();

  ink.save();ink.globalCompositeOperation='destination-out';ink.globalAlpha=cut*(isHero?.7:.93);
  ink.translate((cover[0]/size+.5)*240,(cover[1]/tall+feet)*240);ink.scale(7.5/size,7.5/tall);ink.fill(cover[2]);ink.restore();
  ctx.drawImage(ink.canvas,-size*.5,-tall*feet,size,tall)
 }else{
  if(flip)ctx.scale(-1,1);
  ctx.drawImage(sheet,col*cell+2,paintRow*cell+2,cell-4,cell-4,-size*.5,-tall*feet,size,tall)
 }
 ctx.restore()
}
function water(t){
 if(X+S*129>W||X+S*156<0)return;
 ctx.save();ctx.globalAlpha=.29-.1*night;
 for(let i=0;i<(mode===0||autoScale<.85?120:320);i++){
 let y=110+rand(i+90)*34;if(y>124.93&&y<130.05)continue;
 let x=MW.river(Math.floor(y))+.5+(rand(i)*2-1)*3.29+.09*sin(t*1.35+i);
 let k=Math.pow(Math.max(0,sin(t*2.1+4*i)),3);if(k>.07)ellipse(x,y*sy+.02*sin(i+t),.09+k*.18,.011+.022*k,'#bcfffe')
 }ctx.restore()
}
function ambience(t){
 ctx.save();
 for(let [x,y] of lamps){if(x<-X/S-2||x>(W-X)/S+2||y*sy<-Y/S-1||y*sy>(H-Y)/S+3)continue;let r=.6+.037*sin(t*5+x);glow(x,y*sy-1.36,r*(1+night),'rgba(255,174,49,'+(.18+night*.53)+')');if(night>.1)glow(x,y*sy-1.35,.32,'#fffac798')}
 for(let h of MW.houses){
 let x=h.x+h.w/2+(h.w-.32)*.31,y=(h.y+h.h/2-.46)*sy-(3.04+(h.h/2+.24)*.77)*.638;
 if(x<-X/S-2||x>(W-X)/S+1)continue;
 for(let i=0;i<5;i++){let p=((t*.19+i/5+x)%1);ctx.globalAlpha=(1-p)*.28;ellipse(x+p*p*1.7,y-p*2,.09+p*.29,.11+p*.33,'#fff6eb')}
 ctx.globalAlpha=1
 }
 if(marker){let x=marker.x,y=marker.y*sy;ctx.lineWidth=.06;ctx.strokeStyle='#fff9ab';ctx.beginPath();ctx.ellipse(x,y,.41+.06*sin(t*6),.26,0,0,PI*2);ctx.stroke();ellipse(x,y,.12,.08,'#fff9b3')}
 ctx.restore()
}
function dust(t){
 const count=mode===0||autoScale<.85?18:56;
 for(let i=0;i<count;i++){ctx.globalAlpha=1;
 let p=(rand(500+i)+t*(.018+rand(i+90)*.048))%1,x=((rand(i)+p*.24)%1)*W,y=p*H,a=.4+.53*sin(t*1.67+i);
 if(i%6===0&&night<.7){ellipse(x,y,3.8,1.3+Math.abs(1.3*cos(t*2+i)),'#ffc4c5c7',t+i);continue}
 if(a>.16){ctx.globalAlpha=a*.78;if(night>.2&&i%2===0&&autoScale>=.85)glow(x,y,8,'#faf78691');ellipse(x,y,1.7,1.7,'#ffffb9')}
 }ctx.globalAlpha=1
}
let lastLight=-1;function draw(t){
 if(rooms?.active){rooms.draw(t);return}
 S=Math.max(W/37,H/27.96,Math.min(W/9.7,H/9.65,95)*zoom);
 X=W*.5-follow.x*S;Y=H*.5-follow.y*S*sy;
 land.prepare();
 const left=(X+93*S),top=Y+(127*sy-14)*S;
 const view='translate3d('+left.toFixed(2)+'px,'+top.toFixed(2)+'px,0) scale('+(S/64)+')';
 base.hidden=left>W||top>H||left+62*S<0||top+28*S<0;
 if(!base.hidden&&base.style.transform!==view)base.style.transform=view;
 if(night!==lastLight){dark.style.opacity=night;shadeLayer.style.opacity=night;$('sun').style.opacity=1-night;lastLight=night}
 ctx.clearRect(0,0,W,H);
 ctx.save();ctx.translate(X,Y);ctx.scale(S,S);water(t);land.ripples(t);ambience(t);animateMons(t);
 const ride=gameplay?.travel.frame(t);
 drawPeeks(ride);
 [...land.objects,...npcs,...land.people,...wild,...land.mons,hero,fox].sort((a,b)=>(ride?.fly&&a===hero?Infinity:a.y)-(ride?.fly&&b===hero?Infinity:b.y)).forEach(m=>m.decoration?land.draw(m):actor(m,t,ride));
 land.effects();ctx.restore();
 if(!minimal)dust(t);
 gameplay?.hint(t);

}
document.addEventListener('visibilitychange',()=>{last=0;prev=performance.now();frames=0});function frame(now){
 requestAnimationFrame(frame);if(document.hidden)return;
 if(gameplay?.fast.active){gameplay.fast.tick(now);return}
 if($('play').open){gameplay?.animate(now);return}
 if(dex.open){showPose(now);return}
 const busy=rooms?.moving||next||route.length||Math.abs(zoom-goalZoom)>.002||Math.abs(targetNight-night)>.03;
 const hz=busy?[30,60,60][mode]:minimal?8:[15,24,30][mode];
 if(now-last<1000/hz-1.2)return;
 let dt=last?Math.min(.5,(now-last)/1000):0;last=now;
 do{move(Math.min(.05,dt));dt-=.05}while(dt>0);draw(minimal?0:now/1000);frames++;
 if(now-prev>1250){let fps=Math.round(frames*1000/(now-prev));
 if(busy&&mode===1&&fps<26&&dpr>.65&&prev>0){autoScale=Math.max(.65,dpr-.22);resize();draw(minimal?0:now/1000)}prev=now;frames=0}
}
