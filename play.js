'use strict';
// Adapt the existing preview to the adventure. No changes to the Blender passes.
gameplay=(()=>{
 const A=Adventure,store=A.open(()=>window.localStorage),s=store.state;
 A.prepare(s);field.restore(s);land.restoreLoot(s.treasure);look=s.look;
 const network=healerNetwork(s,MW);
 function syncPartner(){
  // The first Mon in the team walks with you, including after a swap in battle.
  partnerKind=index(s.team[0]);
  canvas.setAttribute('aria-label','Die Welt mit '+species[partnerKind][0]+' erkunden');
 }
 const index=m=>A.ids.indexOf(m.id);
 syncPartner();
 const dialog=$('play'),content=$('content'),leave=$('leave');
 const name=m=>A.rivals[m.id]?.[0]||species[index(m)][0];
 function save(){
  syncPartner();travel.remember();
  s.position=[Math.floor(hero.x),Math.floor(hero.y)];
  $('unsaved').hidden=store.save();phone.badge();
  const ready=s.team.some(A.canEvolve)||s.reserve.some(A.canEvolve);
  $('team').classList.toggle('canEvolve',ready);
  $('team').setAttribute('aria-label',ready?'Team · Entwicklung möglich':'Team');
 }
 function suspend(){if(fast.active)fast.finish();else save()}
 window.addEventListener('pagehide',suspend);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)suspend()});
 function ready(){
  save();
  if(s.battle?.arena){
   rooms.restore();
   loadArena(s.battle.arena,()=>{
    if(rooms.arrive())rooms.draw(0);
    fight('Dein Arenakampf geht weiter.');
   });
  }else if(s.battle)fight('Dein Kampf geht weiter.');
  else if(store.isNew)customize(true);
  else if(rooms.restore())return;
  else if(!onSquare())message(MW.isCave(hero.x,hero.y)?'Tippe auf die Treppen oder öffne die Höhlenkarte':'Tippe auf den Boden zum Laufen oder öffne die Weltkarte',3600);
  else message('Arenen findest du unter Handy → Orden',5000);
 }
 function close(){
  if(s.battle){A.turn(s,'run');save()}
  dialog.close();
 }
 leave.onclick=close;
 dialog.oncancel=e=>{e.preventDefault();if(!s.battle?.arena)close();else if(arena)concede()};
 dialog.onclose=()=>{last=0;prev=performance.now();frames=0};
 function screen(kicker,title,battle=false,handset=false){
  dialog.classList.toggle('handset',handset);
  dialog.classList.remove('launcher');
  (handset?$('phoneBar'):dialog.querySelector('header')).append(leave);
  content.scrollTop=0;
  quiet();
  $('appBack').hidden=true;
  $('eyebrow').textContent=kicker;$('heading').textContent=title;
  dialog.classList.toggle('battle',battle);
  leave.hidden=battle;
  content.replaceChildren();dialog.scrollTop=0;
  if(!dialog.open)dialog.showModal();
 }
 function el(tag,cls='',text='',parent=content){
  const node=document.createElement(tag);node.className=cls;node.textContent=text;parent.append(node);return node;
 }
 const box=(cls='box',parent)=>el('div',cls,'',parent);
 function button(label,fn,cls='wide',parent,disabled=false,sub=''){
  const b=el('button',cls,label,parent);b.disabled=disabled;b.onclick=fn;
  if(sub)el('small','',sub,b);
  return b;
 }
 function art(parent,size=120){
  const c=el('canvas','','',parent);c.width=c.height=size;return c.getContext('2d');
 }
 function drawMon(g,m,col=0,x=0,y=0,size=120,mirror=false){
  paintMon(g,index(m),col,x,y,size,mirror);
 }
 function health(m,parent){
  const bar=box('hp',parent),ratio=m.hp/A.max(m);
  el('i',ratio<=.25?'low':'','',bar).style.width=100*ratio+'%';
 }
 const vitals=m=>'Lv. '+m.level+' · '+m.hp+' / '+A.max(m)+' KP';
 const bag=()=>s.gold+' Taler · '+s.stones+' Fangsteine · '+s.potions+' Tränke';
 const titles=['Erste Kämpfe','Sammelfieber','Beide Aufgaben geschafft'];
 function objective(){
  if(s.quest===2)return 'Alle Aufgaben in Sonnenruh erledigt.';
  const count=A.progress(s),goal=[3,4][s.quest];
  return count>=goal?'Belohnung bei Ruben abholen':(s.quest===0?'Siege gegen wilde Mons':'Verschiedene Arten')+' · '+count+' / '+goal;
 }
 function customize(first,back){
  screen(first?'Sonnenruh · Neues Abenteuer':'Mein Profil',back?'Outfits':'Deine Figur',false,!!back);
  if(back){$('appBack').hidden=false;$('appBack').onclick=back}
  let choice=look;
  const form=el('form','creator'),stage=box('heroStage',form);
  const g=art(stage,320),select=box('grid',form),colors=box('grid',form);
  const buttons=[];
  function option(label,parent,test,fn){
   const b=button(label,()=>{choice=fn();refresh()},'',parent);
   b.type='button';buttons.push([b,test]);
  }
  option('Trainer',select,()=>choice%2===0,()=>choice&2);
  option('Trainerin',select,()=>choice%2===1,()=>choice|1);
  option('Neon Scout',colors,()=>choice<2,()=>choice&1);
  option('Nachtblau',colors,()=>choice>=2,()=>choice|2);
  function refresh(){
   const [sheet,row]=costume(choice,0);
   g.clearRect(0,0,320,320);g.drawImage(sheet,2,row*240+2,236,236,-25,0,370,370);
   for(const [b,test] of buttons){
    b.setAttribute('aria-pressed',test());b.disabled=!wardrobe.naturalWidth;
   }
  }
  refresh();
  if(!wardrobe.naturalWidth)el('small','','Weitere Outfits konnten nicht geladen werden.',form);
  el('label','caption','Dein Name',form).htmlFor='heroName';
  const input=el('input','','',form);input.id='heroName';input.value=s.name;
  input.maxLength=14;input.placeholder='Name eingeben';input.autocomplete='off';
  button(first?'Mit Laubfenn starten':'Speichern',null,'wide main',form);
  if(s.online){input.disabled=true;el('small','','Dein Name steht in der Rangliste und bleibt fest.',form)}
  if(first)button('☁️ Ich habe schon einen Spielstand',()=>{
   screen('Sonnenruh','Spielstand laden');$('appBack').hidden=false;$('appBack').onclick=()=>customize(true);
   leave.hidden=true;
   el('p','','Gib den Cloud-Code von deinem anderen Gerät ein. Du findest ihn dort im Handy unter Einstellungen → Cloud-Speicher.');
   phone.loader(content,false);
  },'wide',form).type='button';
  form.onsubmit=e=>{
   e.preventDefault();s.name=s.online?.name||input.value.trim();s.look=look=choice;save();
   if(first){close();message('Tippe auf Ruben, ein Haus oder ein Mon',5000)}
   else if(back)back();else team();
  };
 }
 function team(){
  screen(locationName()+' · '+s.wins+' Siege',s.name?s.name+' · Team':'Mein Team');
  const q=box();el('b','',titles[s.quest],q);el('small','',objective(),q);
  el('small','',bag()+(s.super?' · '+s.super+' Supersteine':''));
  button('Reittiere',()=>travel.show(),'wide gymRoute',undefined,false,'Reiten · Schwimmen · Fliegen  ›').id='riders';
  function members(list,reserve){
   if(!list.length)return;
   el('div','caption',reserve?'Reserve · '+list.length:'Team · '+list.length+' / 6');
   list.forEach((m,i)=>{
    const main=!reserve&&!i,row=box('box row member'+(main?' active':''));
    drawMon(art(row),m);
    const info=box('',row);el('b','',name(m),info);el('small','',vitals(m),info);health(m,info);
    el('small','',m.level===250?'Maximallevel':m.xp+' / '+A.threshold(m)+' EP',info);
    if(field.friend(m))el('small','','Freundschaft · '+field.friend(m)+' / 255',info);
    if(skills(m.id).length)el('small','status',skills(m.id).map(k=>travelNames[k]).join(' · '),info);
    const line=A.lines[m.id];
    if(line&&!A.canEvolve(m))el('small','','Entwicklung ab Lv. '+line.level,info);
    if(main)el('span','status','Aktiv',row);
    else button(reserve?'Tauschen':'Einsetzen',()=>{A.lead(s,i,reserve);save();team()},'',row,!m.hp);
    if(A.canEvolve(m))offer(m);
   });
  }
  members(s.team,false);members(s.reserve,true);
  el('small','','Das aktive Mon kämpft zuerst und begleitet dich auf der Karte.');
  button('Figur & Name ändern',()=>customize(false),'wide').id='editHero';
  el('small','wide',$('unsaved').hidden?'Spielstand lokal auf diesem Gerät gespeichert.':'Speichern nicht möglich. Dein Fortschritt gilt nur für diese Sitzung.');
 }
 $('team').onclick=team;
 function talk(i,notice='',local=null){
  const n=local||MW.npcs[i];
  screen(local?local.home.label:n.id==='ruben'?'Aufgabe · '+titles[s.quest]:n.id==='jost'?'Silberfluss':'Sonnenruh',n.name);
  const row=box('box row portraitRow'),g=art(row);
  const [sheet,r,c]=npcFrame(i,local);
  g.drawImage(sheet,c*240+2,r*240+2,236,236,0,0,120,120);
  const lines={
   ruben:['Zeig mir, was ihr zusammen könnt! Gewinnt drei Kämpfe gegen wilde Weedmons.','Wie viele Arten kennst du schon? Sammle vier verschiedene Weedmons.','Was für ein Team! Ihr habt euch die Pause am Silberfluss verdient.'][s.quest],
   lina:'Ich versorge alle deine Weedmons, auch die in der Reserve. Das kostet dich nichts.',
   mira:'Mit einem Fangstein kannst du wilde Weedmons fangen. Schwäche sie zuerst im Kampf!',
   tom:'Blubbi liebt Wasser. Mit Laubfenns Blatthieb hast du einen Vorteil.',
   elli:'Tippe auf „Mons“ und wische über das Bild. Dort kannst du dir auch die Entwicklungen ansehen.',
   jost:'Auf dem Weg zur Brücke triffst du Mooskrabb. Gegen seinen Steinpanzer helfen Wasser und Natur.'
  };
  const welcome=local?.role==='elder'?'Willkommen in '+local.home.name+'! Das Heilhaus hat ein rotes Dach, der Laden ein blaues.':'Von hier aus findest du weitere Orte über die Weltkarte im Handy.';
  el('p','',local?(n.role==='healer'?lines.lina:n.role==='merchant'?lines.mira:welcome):lines[n.id],row);
  if(notice)el('p','status',notice);
  if(n.id==='ruben'&&s.quest<2){
   const q=box();el('b','',objective(),q);
   el('small','',s.quest===0?'60 Taler und 2 Heiltränke':'40 Taler und 3 Supersteine',q);
   if(A.progress(s)>=[3,4][s.quest]){
    const reward=s.quest===0?'60 Taler und 2 Heiltränke':'40 Taler und 3 Supersteine';
    button('Belohnung abholen',()=>{if(A.claim(s)){save();talk(i,'Erhalten · '+reward)}},'wide main');return;
   }
  }
  if(n.role==='healer'){
   const here=network.place(n.home);
   if(network.learn(n.home)){
    save();el('p','status',here.name+' als Reiseziel freigeschaltet.');
   }
   button('Team heilen',()=>{A.heal(s);save();close();message('Alle Weedmons sind wieder fit!')},'wide main');
   button('Schnellreise',()=>fast.menu(here,()=>talk(i,'',local)),'wide gymRoute',undefined,false,'Zu einem anderen Heiler  ›').id='fastTravel';
   const others=s.healers.length-1;
   el('p','guideHint',others?others+(others===1?' Reiseziel':' Reiseziele')+' · Kostenlose Reise':'Besuche ein weiteres Heilhaus, um die erste Verbindung freizuschalten.');return;
  }
  if(n.role==='merchant'){
   el('p','',s.gold+' Taler');
   for(const [key,label] of [['stones','Fangstein'],['super','Superstein'],['potions','Heiltrank']]){
    const r=box('box row'),price=A.prices[key];
    const info=box('',r);el('b','',label,info);el('small','',s[key]+' im Beutel',info);
    button(price+' Taler',()=>{if(A.buy(s,key)){save();talk(i,label+' gekauft.',local)}},'main',r,s.gold<price||s[key]>=420);
   }
   return;
  }
  button('Weiter',close,'wide main');
 }
 let badge;
 function tapHint(x,y){
  if(!badge||Math.hypot(x-badge.x,y-badge.y)>20)return false;
  talk(0);return true;
 }
 function hint(t){
  phone.draw(t);
  badge=null;
  if(s.quest===2||!npcs[0].hit)return;
  const [x,y,,h]=npcs[0].hit,done=A.progress(s)>=[3,4][s.quest];
  badge={x,y:y-h-10+sin(t*3)*1.5};
  ctx.save();ctx.translate(badge.x,badge.y);
  ellipse(0,0,11,11,'#14352f');ellipse(0,0,9.5,9.5,done?'#adf7b7':'#ffe094');
  ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#15372c';ctx.font='bold 15px sans-serif';ctx.fillText(done?'✓':'!',0,1);ctx.restore();
 }
 const slotOf=m=>m.slot??wild.indexOf(m);
 const resting=m=>s.cooldown[slotOf(m)]>Date.now();
 function challenge(m){
  const from=A.ids[selected],preview=$('previewEvo');
  preview.hidden=!A.lines[from]&&!A.previous[from];
  preview.onclick=()=>{dex.close();showEvolution(A.previous[from]||from,true,()=>{close();showMon(selected,m)})};
  const button=$('challenge');button.hidden=!m;button.onclick=null;
  const moves=skills(from).map(k=>travelNames[k]);
  if(moves.length)$('description').textContent+=' · '+moves.join(' / ');
  if(!m)return;
  let level=null;
  if(m.slot!=null){
   const x=Math.floor(m.homeX),y=Math.floor(m.homeY);
   level=encounterLevel(x,y);
  }
  button.textContent='Gegen '+species[m.kind][0]+' kämpfen'+(level?' · Lv. '+level:'');
  button.onclick=()=>{
   if(!A.start(s,slotOf(m),m.kind,Date.now(),level))return;
   dex.close();save();fight('Schwäche dein Gegenüber, um die Fangchance zu erhöhen.');
  };
 }
 function plate(m,side,stage){
  const p=box('plate '+side,stage);
  el('b','',name(m),p);el('small','',vitals(m),p);health(m,p);
 }
 let arena,lastFrame=-1,impact=0;
 function animate(now){
  if(!s.battle||!arena)return;
  const frame=minimal?0:Math.floor(now/65);
  if(lastFrame===frame)return;
  const g=arena,a=s.team[0],e=s.battle.enemy;
  lastFrame=monReady(index(a))&&monReady(index(e))?frame:-1;
  const bg=night>.5&&dark.naturalWidth?dark:day;
  // Use the same render for battles on the village square and by the bridge.
  if(s.battle.arena){
   g.drawImage(ArenaArt.image('room6'),85,289,790,527,0,0,720,480);
  }else if(s.battle.slot>=9&&$('terrain').width>1){
   const terrain=$('terrain'),w=Math.min(terrain.width,terrain.height*1.5);
   g.drawImage(terrain,(terrain.width-w)/2,(terrain.height-w/1.5)/2,w,w/1.5,0,0,720,480);
  }else g.drawImage(bg,s.battle.slot>=6?2530:770,657,816,544,0,0,720,480);
  g.fillStyle='#062e2a36';g.fillRect(0,0,720,480);
  const kick=minimal?0:Math.max(0,1-(now-impact)/300);
  for(const [m,x,y,base,mirror] of [[e,528,168,287,false],[a,193,318,322,true]]){
   // Large wings and antlers leave less room for the body in the picture.
   const size=base*({mw310:1.28,hagelhirsch:1.12}[m.id]||1);
   g.fillStyle='#18302255';g.beginPath();g.ellipse(x,y+size*.22,size*.31,size*.071,0,0,2*PI);g.fill();
   const k=index(m),col=minimal?0:Math.floor(now*(species[k]?.[3]||8)/1000)%8;
   drawMon(g,m,col,x-size/2+kick*24,y-size/2-kick*12,size,mirror);
  }
 }
 function fight(log){
  const b=s.battle,a=s.team[0],e=b.enemy;
  const gym=b.arena;
  screen(gym?gym.town+' · '+gym.type+' · '+(b.round+1)+' / 3':'Wildes Weedmon · '+statsType(e),name(e)+' · Lv. '+e.level,true);
  const stage=box('arena');arena=art(stage,720);arena.canvas.height=480;lastFrame=-1;
  plate(e,'enemy',stage);plate(a,'ally',stage);animate(performance.now());
  const controls=box('controls'),status=el('p','',log,controls);status.id='log';status.setAttribute('role','status');
  const grid=box('grid',controls);
  const action=(id,label,desc,disabled=false,cls='')=>button(label,()=>act(id),cls,grid,disabled,desc);
  const f=A.factor(a,e);
  action('special',A.stats[a.id][4],statsType(a)+(f>1?' · stark':f<1?' · schwach':''),false,'main');
  action('basic','Ansturm','Neutral');
  if(!gym)action('stones','Fangstein × '+s.stones,Math.round(A.odds(b)*100)+' % Fangchance',!s.stones);
  action('potions','Heiltrank × '+s.potions,'+'+A.potion(a)+' KP',!s.potions||a.hp>=A.max(a));
  if(s.superpotion)action('superpotion','Supertrank × '+s.superpotion,'Alle KP',a.hp>=A.max(a));
  if(gym){
   button('Wechseln',chooseFighter,'',grid,!s.team.slice(1).some(m=>m.hp>0));
   const quit=button('Aufgeben',concede,'',grid);
   if(grid.children.length%2)quit.style.gridColumn='1 / -1';
   return;
  }
  if(s.super)action('super','Superstein × '+s.super,Math.round(A.odds(b,true)*100)+' % Fangchance');
  const run=action('run','Fliehen','');
  if(grid.children.length%2)run.style.gridColumn='1 / -1';
 }
 function statsType(m){return A.stats[m.id][0]}
 function loadArena(gym,show){
  arena=null;
  screen('Arena · '+gym.town,gym.leader,!!s.battle);
  const note=el('p','','Die Arena wird vorbereitet …');
  ArenaArt.load(gym).then(()=>{
   if(dialog.open&&note.isConnected)show();
  },()=>{
   if(!dialog.open||!note.isConnected)return;
   note.textContent='Die Arena konnte nicht geladen werden. Dein Spielstand bleibt erhalten.';
   button('Erneut versuchen',()=>loadArena(gym,show),'wide main');
   if(s.battle)button('Kampf aufgeben',close);
  });
 }
 function gymInfo(town){
  const gym=A.arenaFor(town,MW.hash);
  loadArena(gym,()=>{
   const won=s.badges.some(b=>b.key===gym.key);
   screen(gym.type+'-Arena · '+gym.town,gym.leader);
   const intro=box('box row captain');
   art(intro,180).drawImage(ArenaArt.image('leaders'),gym.portrait*240+38,2,164,203,17,0,146,180);
   const bio=box('',intro);
   el('b','',won?'Bereit für eine Revanche?':'Drei Mons, ein Orden',bio);
   el('small','',won?'Deinen Orden hast du schon. Du kannst erneut EP und Taler verdienen.':'Besiege mein Team und hol dir den '+gym.type+'-Orden!',bio);
   const line=box('lineup');
   gym.team.forEach((id,i)=>{
    const card=box('',line);drawMon(art(card,180),{id},0,0,0,180);
    el('b','',name({id}),card);el('small','','Lv. '+(gym.level+i*2),card);
   });
   const good=[...new Set(A.ids.filter(id=>A.factor({id},{id:gym.team[0]})>1).map(id=>A.stats[id][0]))];
   const tip=good.length?'Stark gegen '+gym.type+' · '+good.reverse().join(' und '):'Natur und Stein nehmen weniger Elektro-Schaden';
   el('p','guideHint',tip+'. Bei einem Sieg bekommst du zusätzlich '+gym.bonus+' Taler.');
   const active=s.team[0];el('small','','Dein Start-Mon · '+name(active)+' · '+vitals(active));
   button(won?'Rückkampf':'Herausfordern',()=>{
    if(!A.startArena(s,town,MW.hash))return;
    save();fight(gym.leader+' schickt '+name(s.battle.enemy)+' in den Kampf.');
   },'wide main').id='challengeGym';
   button('Team ansehen',team,'wide');
  });
 }
 function chooseFighter(){
  arena=null;
  screen('Arenakampf','Mon wechseln',true);
  el('p','guideHint','Der Wechsel kostet einen Zug. Das neue Mon wird direkt angegriffen.');
  s.team.forEach((m,i)=>{
   const row=box('box row member');drawMon(art(row),m);
   const info=box('',row);el('b','',name(m),info);el('small','',vitals(m),info);health(m,info);
   if(i)button('Einsetzen',()=>act('switch',i),'',row,!m.hp);
   else el('span','status','Aktiv',row);
  });
  button('Zurück',()=>fight('Dein Zug.'),'wide');
 }
 function concede(){
  arena=null;
  screen('Arena · '+s.battle.arena.town,'Kampf aufgeben?',true);
  el('p','','Beim nächsten Versuch beginnst du wieder mit dem ersten Gegner. Verdiente EP und Taler behältst du.');
  button('Weiterkämpfen',()=>fight('Dein Zug.'),'wide main');
  button('Ja, aufgeben',close);
 }
 function gymResult(gym,r,a){
  arena=null;
  const won=r.result==='win';
  screen('Arena · '+gym.town,won?(r.first?gym.type+'-Orden erhalten!':'Rückkampf gewonnen!'):'Dein Team ist erschöpft');
  if(won){
   const prize=box('prize');
   ArenaArt.medal(art(prize,320),gym.type);
   el('b','',gym.leader+' besiegt',prize);
   el('p','status','+'+r.total+' Taler insgesamt · davon '+gym.bonus+' Bonus');
   el('small','',name(a)+' erhält für den letzten Sieg '+r.xp+' EP.'+(r.levelUp?' Jetzt Level '+a.level+'!':''));
   if(A.canEvolve(a))offer(a);
   button('Meine Orden',phone.medals,'wide main');
  }else{
   el('p','','Dein Team wurde geheilt. Trainiere unterwegs oder wähle ein anderes Start-Mon und fordere '+gym.leader+' erneut heraus.');
   button('Team ansehen',team,'wide main');
  }
  button('Zurück in die Arena',close,'wide');
 }
 function act(id,swap=0){
  if(!s.battle)return;
  const e=s.battle.enemy,gym=s.battle.arena,r=A.turn(s,id,Math.random,Date.now(),swap);
  const a=s.team[0];
  if(!r)return;
  save();
  if(r.result==='run'){close();return}
  if(r.result==='next'){
   fight(name(e)+' besiegt! +'+r.xp+' EP · +'+r.gold+' Taler. Jetzt kämpft '+name(s.battle.enemy)+'.');return;
  }
  if(gym&&r.result!=='turn'){gymResult(gym,r,a);return}
  if(r.result==='turn'){
   const log=id==='switch'?'Mon gewechselt.':r.dealt?name(e)+' verliert '+r.dealt+' KP.':r.healed?'+'+r.healed+' KP geheilt.':name(e)+' bricht aus!';
   impact=performance.now();
   fight(log+' '+name(r.switched?s.team[r.previous]:a)+' verliert '+r.taken+' KP.'+(r.switched?' '+name(s.team[0])+' übernimmt.':''));
   return;
  }
  const won=r.result==='win',caught=r.result==='catch';
  screen('Kampf beendet',won?'Sieg über '+name(e):caught?name(e)+' gefangen!':'Team erschöpft');
  const row=box('row box portraitRow');drawMon(art(row),caught?e:a);
  const text=box('',row);
  if(r.result==='loss')el('p','','Lina hat dein Team wieder geheilt. Probiere einen anderen Gegner!',text);
  else{
   el('b','',won?'+'+r.gold+' Taler':r.reserve?'In deiner Reserve':'Neu im Team',text);
   el('p','',name(a)+' +'+r.xp+' EP'+(r.levelUp?' · Level '+a.level+'!':''),text);
   el('p','status',objective());
  }
  if(r.result!=='loss'&&A.canEvolve(a))offer(a);
  button('Weiter',close,'wide main');button('Team ansehen',team);
 }
 function offer(m){
  button(name(m)+' entwickeln',()=>{
   if(!A.canEvolve(m))return;
   const dest={id:A.lines[m.id].into,level:m.level};
   screen('Entwicklung · Level '+m.level,name(m)+' → '+name(dest));
   const row=box('box row portraitRow');
   drawMon(art(row),m);el('b','status','→',row);drawMon(art(row),dest);
   const desc=box();
   el('b','',A.stats[dest.id][4]+' · Stärke '+A.stats[dest.id][5],desc);
   el('small','','Max. KP '+A.max(m)+' → '+A.max(dest)+' · Angriff '+A.stats[m.id][2]+' → '+A.stats[dest.id][2]+' · Abwehr '+A.stats[m.id][3]+' → '+A.stats[dest.id][3],desc);
   el('p','','Level und EP bleiben erhalten. Die Entwicklung ist endgültig.');
   button('Jetzt entwickeln',()=>{
    const result=A.evolve(s,m);
    if(!result)return;
    save();showEvolution(result.from,false,team);
   },'wide main').id='confirmEvo';
   button('Später',team);
  },'wide evolveButton');
 }
 function showEvolution(from,preview,done){
  const into=A.lines[from].into;
  screen(preview?'Vorschau · Entwicklung':'Entwicklung',name({id:from})+' verwandelt sich');
  const g=art($('content'),640);g.canvas.id='evoStage';
  const notice=el('p','evoNote',preview?'Vorschau ohne Änderung am Spielstand.':'Dein Mon entwickelt sich …');
  notice.setAttribute('role','status');
  const finish=button('Überspringen',null,'wide main');finish.id='evoNext';
  playEvolution(g,from,into,drawMon,finish,()=>{
   $('heading').textContent=name({id:into})+(preview?'':' ist da!');
   notice.textContent=name({id:from})+' → '+name({id:into})+' · '+A.stats[into][4];
   finish.textContent=preview?'Zurück zu Mons':'Zum Team';finish.onclick=done;
  });
 }
 function collector(){
  screen('Weedmon-Ankauf · '+s.gold+' Taler','Sammler Bodo');
  const reserve=s.reserve.filter(m=>!A.partner(m.id));
  el('p','',reserve.length?'Welches Mon aus deiner Reserve möchtest du verkaufen?':'Ich kaufe Mons aus deiner Reserve. Wenn sechs Mons im Team sind, landen weitere Fänge dort. Dein Starter bleibt bei dir.');
  for(const m of reserve){
   const row=box('row box member');drawMon(art(row),m);
   const desc=box('',row);el('b','',name(m),desc);el('small','','Level '+m.level,desc);
   button(A.price(m)+' Taler',()=>{
    screen('Sammler Bodo','Verkauf bestätigen');
    el('p','',name(m)+' (Lv. '+m.level+') für '+A.price(m)+' Taler abgeben? Du kannst das Mon nicht zurückkaufen.');
    button('Verkaufen',()=>{if(A.sell(s,m))save();collector()},'wide main');
    button('Behalten',collector);
   },'',row);
  }
  if(s.exhibits.length){
   el('div','caption','In Bodos Vitrinen');
   for(const m of s.exhibits){
    const row=box('row box member');drawMon(art(row),m);el('b','',name(m)+' · Lv. '+m.level,row);
   }
  }
 }
 function visit(id,local){
  if(id===6){gymInfo(local);return}
  if(local){talk(id<2?id+1:3,'',local);return}
  if(id===0||id===1){talk(id+1);return}
  if(id===5){collector();return}
  if(id===3){
   screen('Wohnhaus','Theo');
   el('p','','Siehst du die grüne Dachspitze neben Miras Laden? Dort stellt Bodo seine zuletzt gekauften Mons aus.');
   button('Danke!',close,'wide main');return;
  }
  const which=id===2?'oak':'south';
  screen('Wohnhaus','Fundstück');
  el('p','',A.gift(s,which)?(id===2?'Du hast 11 Taler gefunden!':'Du hast 2 Fangsteine gefunden!'):s.gifts.includes(which)?'Hier hast du schon alles eingesammelt.':'Du brauchst Platz für zwei Fangsteine.');
  save();button('Weiter',close,'wide main');
 }
 function explore(d){
  const x=Math.floor(d.x),y=Math.floor(d.y),c=d.c;
  if(c.secret)return phone.inspect(c.secret);
  go(x,y,false,()=>{
   if(Math.hypot(hero.x-x-.5,hero.y-y-.5)>1.49)return;
   if(c.object==='chest'){
    if(s.treasure.includes(c.chest)){message('Diese Truhe ist leer.');return}
    s.treasure.push(c.chest);s.gold+=35;save();message('Höhlenschatz · 35 Taler gefunden!');return;
   }
   let dest;
   if(c.object==='cave')dest=MW.caveInfo(c.cave).spawn;
   else{
    const {entrance,L}=MW.caveFromPoint(x,y);
    if(!entrance)return;
    if(c.object==='exit')dest=entrance;
    else if(c.object==='up')dest=MW.caveInfo(entrance,L-1).down;
    else if(c.object==='down')dest=MW.caveInfo(entrance,L+1).spawn;
   }
   if(!dest||!MW.walk(dest.x,dest.y))return;
   phone.clear(true);hero.x=follow.x=fox.x=dest.x+.5;hero.y=fox.y=dest.y+.5;
   follow.y=hero.y-.96;trail=[{x:hero.x,y:hero.y}];save();
   message(MW.isCave(dest.x,dest.y)?locationName()+' · Tippe auf die Treppen':locationName());
  });
 }
 const travel=createTravel({s,screen,button,box,el,art,name,drawMon,save,close,team});
 const [px,py]=travel.restore();
 for(const slot of Object.keys(s.cooldown))if(s.cooldown[slot]<=Date.now())delete s.cooldown[slot];
 if(MW.passable(px,py,travel.mode)){
  hero.x=follow.x=px+.5;hero.y=py+.5;follow.y=hero.y-.96;
  fox.x=hero.x-1.13;fox.y=hero.y+.08;trail=[{...fox}];
 }
 rooms=createRooms(s,save,visit,drawMon,network);
 const fast=createFastTravel({s,network,save,screen,close,button,el,box});
 const online=createOnline({s,save,values:()=>onlineValues(s)});
 const phone=createPhone({online,s,fast,travel,customize,save,screen,close,el,box,button,art,drawMon,health,vitals,name,objective,titles,resting});
 return {fast,travel,ready,save,explore,challenge,hint,tapHint,resting,talk,animate,phone};
})();
