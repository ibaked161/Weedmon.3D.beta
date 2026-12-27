// Kleine, unabhängige Auswahl der Regeln aus monster-world/src/monsters.js.
// Spielstände referenzieren Arten per ID. Die Atlas-Reihen gehören nur zur Darstellung.
const Adventure=(()=>{
 'use strict';
 const key='weedmon.3d.beta.sonnenruh.v1';
 const ids=['glutdrak','blubbi','honigwirr','pilzknirps','mooskrabb','minzhopp','leafenn','hainfenn','blubbon','honigfuerstin','pilzmeister'];
 const lines={
  rankennatter:{into:'rankenkaiser',level:24},
  felsbrock:{into:'felsgigant',level:26},
  kaktling:{into:'dornenkoloss',level:22},
  sandskorp:{into:'goldskorpion',level:26},
  eichhorni:{into:'eichelwacht',level:18},
  rindenbaer:{into:'waldurbaer',level:30},
  felsbock:{into:'gipfelbock',level:26},
  maulwurz:{into:'minenmaul',level:22},
  magmolch:{into:'lavadrakon',level:28},
  florelle:{into:'bluetenkaiserin',level:22},
  laternfisch:{into:'abgrundlaterne',level:28},
  funkenkoi:{into:'blitzkarpfen',level:22},
  mw362:{into:'narwalkoenig',level:21},
  seifenqualle:{into:'perlenschimmer',level:23},
  mw377:{into:'runenoktopus',level:20},
  schaumrochen:{into:'brandungsmanta',level:23},
  schleimschneck:{into:'kristallschneck',level:22},
  sumpflurch:{into:'korallenaxol',level:20},
  magnetkrabb:{into:'polkrabbe',level:19},
  bernsteinlaus:{into:'bernsteinkoenig',level:21},
  mw156:{into:'punktgigant',level:20},
  akkuwicht:{into:'reaktorkaefer',level:22},
  lackameise:{into:'panzerameise',level:15},
  glanzlibelle:{into:'prismenlibelle',level:19},
  voltmaus:{into:'voltknall',level:16},
  stromhase:{into:'blitzlaeufer',level:12},
  kleeotter:{into:'kleehain',level:12},reifpanda:{into:'reifschweif',level:23},
  sternwelpe:{into:'kosmowacht',level:24},frostluchs:{into:'gletscherluchs',level:13},
  hagelhirsch:{into:'eisgeweih',level:21},mondkauz:{into:'mondorakel',level:19},
  polarmotte:{into:'auroramotte',level:23},mw271:{into:'mw281',level:16},
  mw196:{into:'mw206',level:20},mw286:{into:'lavastachler',level:23},
  mw191:{into:'mw201',level:20},mw195:{into:'mw205',level:20},
  mw279:{into:'mw289',level:16},mw300:{into:'mw310',level:20},
  pingeis:{into:'kaiserpingeis',level:15},glutferkel:{into:'glutkeiler',level:12},
  glimmraupe:{into:'funkenfalter',level:10},flossling:{into:'wellenhai',level:14},
  flockenrobbe:{into:'gletscherrobbe',level:13},zitterigel:{into:'donnerigel',level:12},
  glutling:{into:'glutdrak',level:9},mx1746:{into:'mx1747',level:14},mx1704:{into:'mx1705',level:14},
  leafenn:{into:'hainfenn',level:9},blubbi:{into:'blubbon',level:9},
  honigwirr:{into:'honigfuerstin',level:11},pilzknirps:{into:'pilzmeister',level:11}
 };
 const previous=Object.fromEntries(Object.entries(lines).map(([id,line])=>[line.into,id]));
 const partner=id=>id==='leafenn'||id==='hainfenn';
 const stats={
  glutdrak:['Feuer',5,9,4,'Glutwelle',18],
  blubbi:['Wasser',8,4,4,'Wasserschlag',12],
  honigwirr:['Insekt',2,5,2,'Nadelblitz',11],
  pilzknirps:['Natur',7,3,4,'Sporenstoß',11],
  mooskrabb:['Stein',8,4,6,'Steinwurf',12],
  minzhopp:['Natur',4,5,3,'Rankensprung',12],
  leafenn:['Natur',6,5,3,'Blatthieb',13],
  hainfenn:['Natur',8,7,5,'Hainsturm',17],
  blubbon:['Wasser',10,6,6,'Flutwelle',16],
  honigfuerstin:['Insekt',5,7,4,'Goldstich',15],
  pilzmeister:['Natur',9,5,6,'Sporenwolke',15]
 };
 // Shared models for arena battles, encounters and the field guide.
 // [name, sheet, row, type, HP, attack, defense, move, power]
 const rivals={
  mx1428:['Erzwisp',0,0,'Stein',8,6,5,'Kristallstoß',16],
  mx0391:['Granitwachtis',0,1,'Stein',9,7,4,'Kristallstoß',16],
  mx1747:['Basaltiron',0,2,'Stein',15,13,8,'Kristallstoß',17],
  mx0319:['Erzwacht',0,3,'Stein',11,8,7,'Kristallstoß',13],
  mx0975:['Opalkolossis',0,4,'Stein',6,7,4,'Kristallstoß',16],
  mx1705:['Jadeoson',0,5,'Stein',15,9,9,'Kristallstoß',18],
  sturmfalke:['Sturmfalke',1,0,'Luft',4,8,3,'Sturzflug',15],
  wolkenschaf:['Wolkenschaf',1,1,'Luft',7,3,5,'Wattewirbel',12],
  daemmerflaum:['Dämmerflaum',1,2,'Luft',4,6,2,'Windstoß',13],
  flockenrobbe:['Flockenrobbe',1,3,'Eis',8,4,4,'Schneeball',12],
  gletscherrobbe:['Gletscherrobbe',1,4,'Eis',11,7,6,'Eiszahn',17],
  pingeis:['Pingeis',1,5,'Eis',7,4,5,'Eisrutscher',12],
  zitterigel:['Zitterigel',2,0,'Elektro',4,6,3,'Funkenstachel',13],
  donnerigel:['Donnerigel',2,1,'Elektro',6,9,5,'Donnerrolle',18],
  sturmling:['Sturmling',2,2,'Elektro',5,7,4,'Wolkenblitz',15],
  glutling:['Glutling',2,3,'Feuer',3,7,2,'Funkenstoß',14],
  glutferkel:['Glutferkel',2,4,'Feuer',6,5,3,'Glutschnaube',13],
  teichkroet:['Teichkröt',2,5,'Wasser',7,5,4,'Zungenpeitsche',13],
  hornkaefer:['Hornkäfer',2,6,'Insekt',6,6,6,'Hornstoß',14]
 };
 const extra={...rivals,
  mx1746:['Basaltir',3,0,'Stein',10,9,5,'Kristallstoß',16],
  mx1704:['Jadeos',3,1,'Stein',11,5,5,'Kristallstoß',14],
  // Taken over from the main game with its values. No sheet number: each of these
  // forms has a file of its own, mon-<id>.webp, which is loaded when it is needed.
  kaiserpingeis:['Kaiserpingeis',null,0,'Eis',11,7,7,'Kaiserfrost',18],
  glutkeiler:['Glutkeiler',null,0,'Feuer',9,9,5,'Flammenstoß',18],
  glimmraupe:['Glimmraupe',null,0,'Insekt',5,4,3,'Glimmfaden',11],
  funkenfalter:['Funkenfalter',null,0,'Elektro',6,8,4,'Funkenstaub',17],
  flossling:['Flossling',null,0,'Wasser',5,5,3,'Flossenschlag',12],
  wellenhai:['Wellenhai',null,0,'Wasser',9,9,5,'Haizahn',19],
  schattling:['Schattling',null,0,'Luft',6,6,4,'Schattenhusch',14],
  mondflatter:['Mondflatter',null,0,'Luft',4,7,3,'Mondsturz',15],
  kieselkatz:['Kieselkatz',null,0,'Stein',5,6,5,'Kieselkralle',13],
  raureiffuchs:['Raureiffuchs',null,0,'Eis',4,7,3,'Frostbiss',15],
  kristallis:['Kristallis',null,0,'Eis',8,5,8,'Kristallsplitter',14],
  irrlicht:['Irrlicht',null,0,'Feuer',4,7,3,'Geisterflamme',15],
  kleeotter:['Kleeotter',null,0,'Natur',7,5,3,'Kleeschlag',14],
  reifpanda:['Reifpanda',null,0,'Eis',8,5,4,'Reifwurf',14],
  sternwelpe:['Sternwelpe',null,0,'Luft',4,7,3,'Sternhieb',14],
  frostluchs:['Frostluchs',null,0,'Eis',7,5,6,'Eiskralle',13],
  hagelhirsch:['Hagelhirsch',null,0,'Eis',6,5,5,'Hagelstoß',12],
  mw271:['Brandfuchs',null,0,'Feuer',7,6,4,'Glutorkan',15],
  mw201:['Urwaldbär',null,0,'Natur',12,8,8,'Blütenklingen',17],
  mondkauz:['Mondkauz',null,0,'Luft',3,6,3,'Mondhauch',12],
  mw205:['Prismafalter',null,0,'Insekt',14,11,6,'Dornstich',19],
  polarmotte:['Polarmotte',null,0,'Eis',7,6,6,'Eisstaub',13],
  mw196:['Knospenweber',null,0,'Insekt',10,9,5,'Flügelklinge',16],
  mw289:['Bronzewächter',null,0,'Stein',8,10,8,'Basaltwucht',18],
  mw286:['Lavadachser',null,0,'Feuer',9,7,3,'Lavaschlag',12],
  mw310:['Rotdrakon',null,0,'Feuer',10,10,8,'Lavaschlag',17],
  kleehain:['Kleehain',null,0,'Natur',8,8,6,'Hainwoge',16],
  reifschweif:['Reifschweif',null,0,'Eis',10,8,6,'Frostrolle',19],
  kosmowacht:['Kosmowacht',null,0,'Luft',8,10,6,'Sternensturm',19],
  gletscherluchs:['Gletscherluchs',null,0,'Eis',11,8,6,'Frostpranke',18],
  eisgeweih:['Eisgeweih',null,0,'Eis',8,7,8,'Hagelkrone',17],
  mw281:['Flammenlöwe',null,0,'Feuer',10,8,6,'Lavaschlag',18],
  mondorakel:['Mondorakel',null,0,'Luft',6,8,5,'Mondsichelflug',17],
  auroramotte:['Auroramotte',null,0,'Eis',10,8,8,'Schneefaltersturm',17],
  mw206:['Rosendornweber',null,0,'Insekt',13,11,7,'Chitinstoß',19],
  lavastachler:['Lavastachler',null,0,'Feuer',11,10,5,'Kristallwall',16],
  mw191:['Dornkeiler',null,0,'Natur',9,6,6,'Wurzelwucht',14],
  mw195:['Wiesenmotte',null,0,'Insekt',11,9,4,'Sichelhieb',16],
  mw279:['Lavasteinwacht',null,0,'Stein',5,8,6,'Runenhieb',15],
  mw300:['Pyrowyrm',null,0,'Feuer',7,8,6,'Glutorkan',14],
  nachtgalopp:['Nachtgalopp',null,0,'Luft',9,10,4,'Nachtorkan',20],
  donnerrabe:['Donnerrabe',null,0,'Elektro',5,8,3,'Donnerfeder',14],
  mw210:['Orchideenwyrm',null,0,'Natur',9,10,6,'Dornenhagel',17],
  mx2086:['Basaltschildwacht',null,0,'Stein',10,11,7,'Runenramme',21],
  mx0700:['Arktishorn',null,0,'Eis',9,7,3,'Frostsplitter',16],
  sonnenphoenix:['Sonnenphönix',null,0,'Feuer',5,8,3,'Sonnenbrand',14],
  laternfisch:['Laternfisch',null,0,'Wasser',8,7,5,'Tiefenlicht',16],
  abgrundlaterne:['Abgrundlaterne',null,0,'Wasser',13,11,9,'Tiefenblitz',22],
  funkenkoi:['Funkenkoi',null,0,'Elektro',5,7,4,'Stromflosse',13],
  blitzkarpfen:['Blitzkarpfen',null,0,'Elektro',7,9,7,'Koi-Gewitter',17],
  mw362:['Narwilli',null,0,'Wasser',5,7,3,'Flutbiss',14],
  narwalkoenig:['Narwalkönig',null,0,'Wasser',7,9,6,'Spiraltuskschlag',18],
  seifenqualle:['Seifenqualle',null,0,'Wasser',8,4,4,'Blasenregen',14],
  perlenschimmer:['Perlenschimmer',null,0,'Wasser',10,6,7,'Prismenflut',19],
  mw377:['Krakenknuff',null,0,'Wasser',8,5,2,'Tiefenschlag',12],
  runenoktopus:['Runenoktopus',null,0,'Wasser',12,8,4,'Runenstrudel',16],
  schaumrochen:['Schaumrochen',null,0,'Wasser',7,5,6,'Schaumgleiter',13],
  brandungsmanta:['Brandungsmanta',null,0,'Wasser',9,8,8,'Schaumorkan',17],
  schleimschneck:['Schleimschneck',null,0,'Wasser',9,3,6,'Schleimspritzer',11],
  kristallschneck:['Kristallschneck',null,0,'Wasser',13,6,10,'Prismenflut',18],
  sumpflurch:['Sumpflurch',null,0,'Wasser',8,4,4,'Schlammspritzer',12],
  korallenaxol:['Korallenaxol',null,0,'Wasser',12,8,7,'Korallenbrandung',18],
  magnetkrabb:['Magnetkrabb',null,0,'Elektro',4,7,3,'Magnetfeld',12],
  polkrabbe:['Polkrabbe',null,0,'Elektro',6,10,5,'Magnetsturm',16],
  bernsteinlaus:['Bernsteinlaus',null,0,'Insekt',5,6,2,'Harzstoß',14],
  bernsteinkoenig:['Bernsteinkönig',null,0,'Insekt',8,8,4,'Harzbrecher',19],
  mw156:['Punktpanzi',null,0,'Insekt',4,4,4,'Chitinstoß',12],
  punktgigant:['Punktgigant',null,0,'Insekt',6,7,6,'Punktpanzerstoß',16],
  akkuwicht:['Akkuwicht',null,0,'Elektro',6,6,2,'Ladestoß',14],
  reaktorkaefer:['Reaktorkäfer',null,0,'Elektro',9,8,4,'Reaktorpuls',19],
  lackameise:['Lackameise',null,0,'Insekt',5,6,2,'Kieferbiss',14],
  panzerameise:['Panzerameise',null,0,'Insekt',6,9,5,'Panzerschere',16],
  glanzlibelle:['Glanzlibelle',null,0,'Insekt',3,6,3,'Flügelblitz',12],
  prismenlibelle:['Prismenlibelle',null,0,'Insekt',5,9,5,'Kristallflügelschlag',17],
  voltmaus:['Voltmaus',null,0,'Elektro',4,6,3,'Spannungsstoß',12],
  voltknall:['Voltknall',null,0,'Elektro',8,9,6,'Spannungswelle',17],
  stromhase:['Stromhase',null,0,'Elektro',5,6,4,'Stromsprung',13],
  blitzlaeufer:['Blitzläufer',null,0,'Elektro',9,9,4,'Blitzsprint',18],
  rankennatter:['Rankennatter',null,0,'Natur',5,7,3,'Rankenbiss',14],
  felsbrock:['Felsbrock',null,0,'Stein',10,5,8,'Felsklotz',14],
  kaktling:['Kaktling',null,0,'Natur',7,5,6,'Stachelregen',13],
  sandskorp:['Sandskorp',null,0,'Insekt',5,7,5,'Stachelhieb',14],
  eichhorni:['Eichhorni',null,0,'Natur',4,6,3,'Eichelwurf',12],
  rindenbaer:['Rindenbär',null,0,'Natur',11,8,6,'Rindenpranken\u00adschlag',17],
  felsbock:['Felsbock',null,0,'Stein',7,7,6,'Hornramme',15],
  maulwurz:['Maulwurz',null,0,'Stein',7,6,5,'Grabkralle',13],
  magmolch:['Magmolch',null,0,'Feuer',6,6,5,'Magmaspritzer',14],
  florelle:['Florelle',null,0,'Natur',5,5,4,'Blütenstaub',13],
  schattenflaum:['Schattenflaum',null,0,'Luft',9,8,5,'Schattenböe',16],
  rankenkaiser:['Rankenkaiser',null,0,'Natur',8,11,6,'Dornenstrudel',20],
  felsgigant:['Felsgigant',null,0,'Stein',15,9,12,'Bebenfaust',21],
  dornenkoloss:['Dornenkoloss',null,0,'Natur',11,9,10,'Dornenorkan',19],
  goldskorpion:['Goldskorpion',null,0,'Insekt',9,11,9,'Sonnenstachel',21],
  eichelwacht:['Eichelwacht',null,0,'Natur',8,10,6,'Eichelhagel',18],
  waldurbaer:['Waldurbär',null,0,'Natur',15,12,10,'Urwaldpranke',23],
  gipfelbock:['Gipfelbock',null,0,'Stein',11,11,10,'Gipfelramme',21],
  minenmaul:['Minenmaul',null,0,'Stein',11,10,9,'Tiefenbohrer',19],
  lavadrakon:['Lavadrakon',null,0,'Feuer',11,11,9,'Magmabiss',22],
  bluetenkaiserin:['Blütenkaiserin',null,0,'Natur',9,9,7,'Blütenregen',19]
 };
 ids.push(...Object.keys(extra));
 for(const [id,row] of Object.entries(extra))stats[id]=row.slice(3);
 // Keep the six original wild slots in Sonnenruh. Glutdrak can also evolve from Glutling.
 const habitats={
  Wiese:['minzhopp','blubbi','honigwirr','wolkenschaf','zitterigel','glutferkel','glimmraupe','kieselkatz','kleeotter','sternwelpe','mw156','voltmaus','stromhase','eichhorni','florelle','sturmfalke'],
  Wald:['pilzknirps','honigwirr','minzhopp','daemmerflaum','hornkaefer','zitterigel','glimmraupe','schattling','mondkauz','mw196','mw201','mw191','mw210','schleimschneck','bernsteinlaus','lackameise','eichhorni','rankennatter','rindenbaer','schattenflaum'],
  Tannenwald:['pilzknirps','daemmerflaum','hornkaefer','flockenrobbe','wolkenschaf','mx1704','raureiffuchs','kieselkatz','mondkauz','frostluchs','mw201','mw191','bernsteinlaus','eichhorni','rindenbaer','felsbock','schattenflaum'],
  Schneefeld:['flockenrobbe','pingeis','wolkenschaf','sturmling','sturmfalke','raureiffuchs','kristallis','reifpanda','frostluchs','hagelhirsch','polarmotte','mx0700','mw362'],
  Wüste:['glutling','mx0319','mooskrabb','mx1746','mx1428','kieselkatz','mw271','mw286','mw279','magnetkrabb','akkuwicht','lackameise','kaktling','sandskorp','magmolch','felsbrock'],
  Vulkanland:['glutdrak','glutferkel','glutling','mx1428','mx1746','irrlicht','mw271','mw286','mw310','mw300','sonnenphoenix','mw279','magmolch','felsbrock'],
  Sumpf:['teichkroet','pilzknirps','blubbi','mx1704','hornkaefer','flossling','irrlicht','mw210','schleimschneck','sumpflurch','funkenkoi','seifenqualle','glanzlibelle','rankennatter'],
  Blütenwiese:['honigwirr','minzhopp','wolkenschaf','hornkaefer','zitterigel','teichkroet','glimmraupe','kleeotter','mw196','mw205','mw195','mw156','glanzlibelle','stromhase','florelle','rankennatter'],
  Bergland:['mx0975','mx0391','sturmfalke','sturmling','mx1746','mx0319','kieselkatz','sternwelpe','hagelhirsch','mw289','mw310','donnerrabe','mx2086','nachtgalopp','mw300','voltmaus','stromhase','akkuwicht','felsbock','felsbrock','maulwurz'],
  See:['blubbi','teichkroet','flockenrobbe','pingeis','sturmling','flossling','kleeotter','reifpanda','laternfisch','funkenkoi','mw362','seifenqualle','mw377','schaumrochen','sumpflurch','glanzlibelle'],
  Höhle:['mx0391','mx0975','mx1704','mx1428','mooskrabb','mx1746','daemmerflaum','mondflatter','schattling','kristallis','mw286','mw289','mw279','mx2086','magnetkrabb','akkuwicht','laternfisch','maulwurz','felsbrock','magmolch','schattenflaum']
 };
 const pools=Object.fromEntries(Object.entries(habitats).map(([k,v])=>[k,v.map(id=>ids.indexOf(id))]));
 const wildKinds=new Set(Object.values(pools).flat());
 const wildForm=id=>wildKinds.has(ids.indexOf(id));
 // Strong forms only live where wild Mons have reached this level.
 const minLevel={rindenbaer:12,schattenflaum:24,mw377:6,laternfisch:8,mw279:6,mx0700:8,mw191:10,mw195:10,mw196:10,mw300:10,mw289:16,mx2086:16,mw201:20,mw205:20,mw210:20,mw310:20,nachtgalopp:32};
 function wildKind(area,roll,level=250){
  const pool=(pools[area]||pools.Wiese).filter(k=>(minLevel[ids[k]]||0)<=level);
  return pool[Math.floor(roll*pool.length)];
 }
 function areas(id){return Object.keys(habitats).filter(area=>habitats[area].includes(id))}

 const types=['Natur','Feuer','Wasser','Insekt','Stein','Luft','Elektro','Eis'];
 const leaders=['Wilma','Bosse','Juna','Ferro','Kaja','Lasse','Smilla','Rune'];
 const strong={Feuer:['Natur','Insekt','Eis'],Wasser:['Feuer','Stein'],Natur:['Wasser','Stein'],Stein:['Luft','Feuer','Eis'],Luft:['Insekt','Natur'],Insekt:['Natur'],Elektro:['Wasser','Luft'],Eis:['Natur','Luft']};
 const weak={Feuer:['Wasser','Stein'],Wasser:['Natur'],Natur:['Feuer','Luft','Insekt'],Stein:['Wasser','Natur'],Luft:['Stein','Elektro'],Insekt:['Feuer','Luft'],Elektro:['Natur','Stein'],Eis:['Feuer','Wasser','Eis']};
 const lineups={
  Natur:['minzhopp','pilzknirps','pilzmeister'],Feuer:['glutling','glutferkel','glutdrak'],
  Wasser:['blubbi','teichkroet','blubbon'],Insekt:['honigwirr','hornkaefer','honigfuerstin'],
  Stein:['mooskrabb','mx0391','mx1705'],Luft:['wolkenschaf','daemmerflaum','sturmfalke'],
  Elektro:['zitterigel','sturmling','donnerigel'],Eis:['flockenrobbe','pingeis','gletscherrobbe']
 };
 function arenaFor(town,hash){
  if(!town?.town)return null;
  const {ci,cj,x,y}=town,key='a'+ci+','+cj;
  const type=types[Math.floor(hash(ci,cj,801)*8)],portrait=Math.floor(hash(ci,cj,803)*8);
  const dist=Math.abs(x-111)+Math.abs(y-127);
  const level=Math.min(246,dist<=1380?6+Math.floor(dist/20):75+Math.floor((dist-1380)/10));
  const team=key==='a4,1'?['mx1428','mx0391','mx1747']:key==='a1,-1'?['mx0319','mx0975','mx1705']:lineups[type].slice();
  return {key,type,portrait,leader:(portrait%2?'Arenaleiter ':'Arenaleiterin ')+leaders[portrait],town:town.name,level,team,bonus:150+level*10};
 }
 function startArena(s,town,hash){
  if(s.battle)return false;
  const arena=arenaFor(town,hash);
  if(!arena)return false;
  s.battle={arena,round:0,enemy:mon(arena.team[0],arena.level),fails:0,earnings:0};
  return true;
 }
 const badgeOK=b=>b&&typeof b.key==='string'&&/^a-?\d+,-?\d+$/.test(b.key)&&types.includes(b.type)&&typeof b.town==='string'&&typeof b.leader==='string';
 function validArena(b){
  const a=b.arena;
  return badgeOK(a)&&integer(a.portrait)&&a.portrait<8&&integer(a.level)&&a.level>=6&&a.level<=246&&
   a.bonus===150+10*a.level&&Array.isArray(a.team)&&a.team.length===3&&a.team.every(id=>typeof id==='string'&&Object.hasOwn(stats,id)&&stats[id][0]===a.type)&&
   integer(b.earnings)&&integer(b.round)&&b.round<3&&b.enemy?.id===a.team[b.round]&&
   b.enemy.level===a.level+b.round*2&&b.enemy.xp===0&&integer(b.enemy.hp)&&b.enemy.hp>0&&b.enemy.hp<=max(b.enemy);
 }
 const prices={stones:12,super:35,potions:15};
 const max=m=>20+5*m.level+stats[m.id][1], threshold=m=>12+m.level*10;
 // KP grow with every level. Damage grows at the same pace so that evenly
 // matched fights take about as long at level 80 as they do at level 5.
 const might=level=>Math.max(1,(4+level)/9);
 const potion=m=>Math.max(25,Math.round(max(m)*.4));
 function mon(id,level){
  const m={id,level,xp:0};
  return {...m,hp:max(m)};
 }
 function fresh(){
  return {version:1,name:'',team:[mon('leafenn',3)],reserve:[],gold:30,stones:10,super:0,potions:2,
   wins:0,quest:0,badges:[],cooldown:{},battle:null,position:[111,126]};
 }
 const integer=n=>Number.isSafeInteger(n)&&n>=0;
 const validMon=m=>m&&ids.includes(m.id)&&integer(m.level)&&m.level>=1&&m.level<=250&&integer(m.xp)&&m.xp<threshold(m)&&integer(m.hp)&&m.hp<=max(m);
 function valid(s){
  if(!s||s.version!==1||typeof s.name!=='string'||s.name.length>28||!Array.isArray(s.team)||s.team.length<1||s.team.length>6||
    !Array.isArray(s.reserve)||![...s.team,...s.reserve].every(validMon)||!s.team[0].hp||
    ![s.gold,s.stones,s.super,s.potions,s.wins,s.quest].every(integer)||s.quest>2||
    !Array.isArray(s.position)||s.position.length!==2||!s.position.every(n=>Number.isSafeInteger(n)&&Math.abs(n)<12000000)||
    !s.cooldown||typeof s.cooldown!=='object'||Array.isArray(s.cooldown)||!Object.values(s.cooldown).every(integer))return false;
  const b=s.battle;
  if(b?.arena)return validArena(b);
  return b===null||!!(b&&validMon(b.enemy)&&b.enemy.hp&&integer(b.slot)&&integer(b.fails));
 }
 function open(getStorage){
  let state=fresh(),storage=null,previous=null;
  try{
   const target=getStorage(),raw=target.getItem(key);
   if(raw!==null){
    const data=JSON.parse(raw);
    if(!valid(data))throw Error('Ungültiger Stand');
    state=data;
   }
   storage=target;previous=raw;
  }catch{ /* Fremde oder beschädigte Daten nicht überschreiben. */ }
  function save(){
   if(storage)try{
    // Do not roll back progress saved by another tab.
    if(storage.getItem(key)!==previous){storage=null;return false}
    const data=JSON.stringify(state);
    if(data!==previous)storage.setItem(key,data);
    previous=data;
   }catch{storage=null}
   return !!storage;
  }
  return {state,save,isNew:previous===null};
 }
 // Preserve known captures from earlier saves. No per-species win totals
 // existed before the field guide, so those counters start at zero.
 function journal(s,refresh=false){
  if(!refresh&&s.guide&&ids.every(id=>s.guide[id]))return s.guide;
  const guide=Object.fromEntries(ids.map(id=>[id,{fought:0,defeated:0,caught:0}]));
  for(const m of [...s.team,...s.reserve,...(s.exhibits||[])]){
   // Some evolved forms also live in the wild; only the evolved ones remember their origin.
   const base=wildForm(m.id)&&!m.evolvedFrom?m.id:previous[m.id]||m.id;
   if(!partner(base))guide[base].caught++;
   if(base!==m.id)guide[m.id].evolved=(guide[m.id].evolved||0)+1;
  }
  if(s.battle&&!s.battle.arena)guide[s.battle.enemy.id].fought++;
  // Preserve every old entry individually when extending the roster.
  for(const id of ids){
   const old=s.guide?.[id];
   if(['fought','defeated','caught'].every(k=>integer(old?.[k]))){
    const row=guide[id];
    row.fought=Math.max(row.fought,old.fought);row.defeated=old.defeated;row.caught=Math.max(row.caught,old.caught);
    if(integer(old.evolved))row.evolved=Math.max(old.evolved,row.evolved||0);
   }
  }
  return s.guide=guide;
 }
 function prepare(s){
  const keys=new Set();
  s.badges=(Array.isArray(s.badges)?s.badges:[]).filter(b=>badgeOK(b)&&!keys.has(b.key)&&keys.add(b.key));
  if(![0,1,2,3].includes(s.look))s.look=0;
  if(!Array.isArray(s.gifts))s.gifts=[];
  if(!Array.isArray(s.exhibits))s.exhibits=[];
  s.exhibits=s.exhibits.filter(validMon).slice(0,6);
  journal(s,true);
 }
 function canEvolve(m){
  const line=lines[m?.id];
  return !!line&&m.level>=line.level;
 }
 function evolve(s,m){
  if(s.battle||!canEvolve(m)||(!s.team.includes(m)&&!s.reserve.includes(m)))return null;
  const from=m.id,into=lines[from].into,ratio=m.hp/max(m),entry=journal(s)[into];
  if(wildForm(into))m.evolvedFrom=from;
  m.id=into;
  m.hp=ratio?Math.max(1,Math.round(ratio*max(m))):0;
  entry.evolved=(entry.evolved||0)+1;
  return {from,into};
 }
 function gift(s,which){
  if(s.battle||s.gifts.includes(which))return false;
  if(which==='oak')s.gold+=11;
  else if(which==='south'&&s.stones<=418)s.stones+=2;
  else return false;
  s.gifts.push(which);return true;
 }
 function price(m){return Math.round((m.id==='glutdrak'||previous[m.id]?48:30)*(1+m.level/10))}
 function sell(s,m){
  const i=s.reserve.indexOf(m);
  if(s.battle||i<0||partner(m.id))return false;
  s.reserve.splice(i,1);s.gold+=price(m);
  s.exhibits.unshift(m);s.exhibits.length=Math.min(6,s.exhibits.length);
  return true;
 }
 function wildLevel(x,y,variation,cave=false){
  const d=Math.abs(x-111)+Math.abs(y-130);
  const base=d<=1632?2+Math.floor(d/24):70+Math.floor((d-1632)/12);
  return Math.min(250,base+Math.floor(variation*3)+(cave?3:0));
 }
 function start(s,slot,kind,now=Date.now(),level=null){
  if((level!==null&&(!integer(level)||level<2||level>250))||s.battle||!integer(slot)||!wildKinds.has(kind)||s.cooldown[slot]>now)return false;
  journal(s)[ids[kind]].fought++;
  s.battle={slot,enemy:mon(ids[kind],level??(([4,2,2,2,3,2][kind]??2)+(slot>=6?1:0))),fails:0};
  return true;
 }
 function odds(b,superstone=false){
  const m=b.enemy;
  return Math.min(.95,.25+(superstone ? .3 : 0)+Math.min(.25,b.fails*.05)+(1-m.hp/max(m))*.65-Math.min(.25,(m.level-2)*.006));
 }
 function factor(a,d){
  const type=stats[a.id][0],target=stats[d.id][0];
  return strong[type]?.includes(target)?1.5:weak[type]?.includes(target) ? .65 : 1;
 }
 function hit(a,d,special,random){
  const data=stats[a.id],mult=special?factor(a,d):1;
  const power=(special?data[5]:9)*.65+data[2]*.55-stats[d.id][3]*.45;
  const damage=Math.min(d.hp,Math.max(2,Math.round((power*might(a.level)+(a.level-d.level)*1.5*Math.sqrt(might(a.level)))*mult*(.9+random()*.2))));
  d.hp-=damage;
  return damage;
 }
 function lead(s,i,reserve=false){
  const list=reserve?s.reserve:s.team;
  if(s.battle||!list[i]?.hp)return false;
  [list[i],s.team[0]]=[s.team[0],list[i]];
  return true;
 }
 function heal(s){
  if(s.battle)return;
  for(const m of [...s.team,...s.reserve])m.hp=max(m);
 }
 function usePotion(s,m){
  if(s.battle||!s.potions||(!s.team.includes(m)&&!s.reserve.includes(m))||!m.hp||m.hp>=max(m))return 0;
  const restored=Math.min(max(m)-m.hp,potion(m));
  s.potions--;m.hp+=restored;return restored;
 }
 function buy(s,item){
  if(s.battle||!Object.hasOwn(prices,item)||s.gold<prices[item]||s[item]>=420)return false;
  s.gold-=prices[item];s[item]++;return true;
 }
 function progress(s){
  return s.quest===0?Math.min(s.wins,3):new Set([...s.team,...s.reserve].map(m=>m.id)).size;
 }
 function claim(s){
  if(s.battle||s.quest>=2||progress(s)<[3,4][s.quest])return false;
  if(s.quest===0){s.gold+=60;s.potions=Math.min(420,s.potions+2)}
  else{s.gold+=40;s.super=Math.min(420,s.super+3)}
  s.quest++;return true;
 }
 function turn(s,action,random=Math.random,now=Date.now(),swap=0){
  const b=s.battle;
  if(!b)return null;
  if(action==='run'){s.battle=null;return {result:'run'}}
  if(b.arena&&(action==='stones'||action==='super'))return null;
  if(action==='switch'){
   if(!integer(swap)||!swap||!s.team[swap]?.hp)return null;
   [s.team[0],s.team[swap]]=[s.team[swap],s.team[0]];
  }
  const a=s.team[0],e=b.enemy,entry=b.arena?null:journal(s)[e.id],r={action,result:'turn',dealt:0,taken:0};
  if(action==='stones'||action==='super'){
   if(!s[action])return null;
   s[action]--;
   if(random()<odds(b,action==='super')){
    entry.caught++;r.result='catch';r.reserve=s.team.length>=6;
    (r.reserve?s.reserve:s.team).push(e);
   }else b.fails++;
  }else if(action==='potions'||action==='superpotion'){
   if(!s[action]||a.hp>=max(a))return null;
   s[action]--;r.healed=action==='potions'?Math.min(max(a)-a.hp,potion(a)):max(a)-a.hp;a.hp+=r.healed;
  }else if(action==='basic'||action==='special'){
   r.dealt=hit(a,e,action==='special',random);
   if(!e.hp){
    if(entry)entry.defeated++;
    s.wins++;r.result='win';r.gold=(6+3*e.level)*(b.arena?2:1);s.gold+=r.gold;
   }
  }else if(action!=='switch')return null;
  if(r.result!=='turn'){
   const level=a.level;
   r.xp=r.result==='win'?(12+4*e.level)*(b.arena?2:1):8+2*e.level;
   a.xp+=r.xp;
   while(a.level<250&&a.xp>=threshold(a)){a.xp-=threshold(a);a.level++;a.hp=max(a)}
   a.xp=Math.min(a.xp,threshold(a)-1);
   r.levelUp=a.level>level;
   if(b.arena){
    const gym=b.arena;
    b.earnings+=r.gold;
    if(b.round<2){
     b.round++;b.enemy=mon(gym.team[b.round],gym.level+b.round*2);
     r.result='next';return r;
    }
    const {key,type,town,leader}=gym;
    r.first=!s.badges.some(b=>b.key===key);
    if(r.first)s.badges.push({key,type,town,leader,t:now});
    s.gold+=gym.bonus;r.total=b.earnings+gym.bonus;
   }else s.cooldown[b.slot]=now+45000;
   s.battle=null;
  }else{
   r.enemySpecial=random()<.6;
   r.taken=hit(e,a,r.enemySpecial,random);
   if(!a.hp){
    const i=s.team.findIndex(m=>m.hp>0);
    if(i<0){r.result='loss';s.battle=null;heal(s)}
    else{r.switched=true;r.previous=i;[s.team[i],s.team[0]]=[s.team[0],s.team[i]]}
   }
  }
  return r;
 }
 return {extra,areas,minLevel,wildForm,wildKind,wildLevel,arenaFor,startArena,rivals,types,ids,stats,lines,previous,partner,canEvolve,evolve,prices,key,prepare,gift,price,sell,usePotion,potion,max,threshold,fresh,open,start,odds,factor,turn,progress,claim,buy,lead,heal,valid};
})();
if(typeof module!=='undefined')module.exports=Adventure;
