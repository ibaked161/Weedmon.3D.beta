'use strict';
// Online leaderboard and cloud save, following the main game (src/online.js).
// The key is public by design: it can only call the checked w3_* functions in
// quelle/supabase/online.sql. The beta has its own tables, so codes and scores
// never mix with those of the main game.
function createOnline({s,save,values}){
 const url='https://hkkdukxogzzafrosercd.supabase.co/rest/v1/rpc/',key='sb_publishable_OiPAqMuNXvZaOYwuWualEg_NSS3EuMM';
 const offline=()=>navigator.onLine===false;
 async function rpc(fn,body){
  const stop=new AbortController(),timer=setTimeout(()=>stop.abort(),9000),text=JSON.stringify(body);
  try{
   // keepalive lets the last save finish while the app moves to the background.
   const r=await fetch(url+fn,{method:'POST',headers:{apikey:key,'Content-Type':'application/json'},body:text,signal:stop.signal,keepalive:text.length<50000});
   const answer=await r.text();
   if(!r.ok){
    let message;try{message=JSON.parse(answer).message}catch{}
    const e=Error(message||'Fehler '+r.status);e.server=true;throw e;
   }
   return answer?JSON.parse(answer):null;
  }finally{clearTimeout(timer)}
 }
 const explain=e=>!e.server?(offline()?'Keine Internetverbindung.':'Der Server ist gerade nicht erreichbar.'):
  /vergeben/.test(e.message)?'Dieser Name ist schon vergeben.':/nicht erlaubt/.test(e.message)?'Dieser Name ist nicht erlaubt.':String(e.message).slice(0,90);
 const random=n=>Array.from(crypto.getRandomValues(new Uint8Array(n)));
 const hex=n=>random(n).map(b=>b.toString(16).padStart(2,'0')).join('');
 const count=n=>Math.max(0,Math.trunc(Number(n))||0);

 // ---------- Leaderboard ----------
 const id=s.online;
 if(!id||typeof id!=='object'||!/^[0-9a-f-]{36}$/.test(id.id)||typeof id.secret!=='string'||typeof id.name!=='string')delete s.online;
 function nameProblem(name){
  if(name.length<2)return 'Bitte mindestens 2 Zeichen eingeben.';
  if(name.length>14)return 'Höchstens 14 Zeichen.';
  return /^[\p{L}\p{N} _.!?-]+$/u.test(name)?'':'Nur Buchstaben, Zahlen und _ . ! ? -';
 }
 const rank={
  top:{},place:{},error:'',loading:false,fetched:0,sent:'',last:0,
  async submit(force=false,who=s.online){
   if(!who||offline())return;
   const v=values(),sig=JSON.stringify(v);
   if(who===s.online&&(sig===this.sent||!force&&Date.now()-this.last<60000))return;
   this.last=Date.now();
   await rpc('w3_submit',{p_player:who.id,p_secret:who.secret,p_name:who.name,p_caught:v.caught,p_fights:v.fights,p_wins:v.wins,p_species:v.species});
   this.sent=sig;
  },
  // The name becomes public with this step, so it only happens on request.
  async join(name){
   name=name.trim().replace(/\s+/g,' ');
   const problem=nameProblem(name);
   if(problem)return problem;
   const h=hex(16),who={id:[h.slice(0,8),h.slice(8,12),'4'+h.slice(13,16),'a'+h.slice(17,20),h.slice(20)].join('-'),secret:hex(24),name};
   try{await this.submit(true,this.pending?.name===name?this.pending:this.pending=who)}
   catch(e){return explain(e)}
   s.online=this.pending;s.name=name;save();cloud.save(true);return '';
  },
  async refresh(sort){
   if(this.loading)return;
   this.loading=true;this.error='';
   try{
    // A rejected report must not hide the list.
    await this.submit(true).catch(()=>{});
    const [top,place]=await Promise.all([rpc('w3_top',{p_sort:sort,p_limit:50}),s.online?rpc('w3_rank',{p_player:s.online.id,p_sort:sort}):null]);
    this.top[sort]=(Array.isArray(top)?top:[]).slice(0,50).map(r=>({name:String(r?.name??'?').slice(0,14),caught:count(r?.caught),fights:count(r?.fights),species:count(r?.species)}));
    this.place[sort]=Number.isInteger(place)?place:null;this.fetched=Date.now();
   }catch(e){this.error=explain(e)}
   this.loading=false;
  }
 };

 // ---------- Cloud save ----------
 const letters='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',format=/^[A-HJ-NP-Z2-9]{4}(-[A-HJ-NP-Z2-9]{4}){3}$/;
 const normal=c=>String(c).toUpperCase().replace(/[^A-HJ-NP-Z2-9]/g,'').slice(0,16).replace(/(.{4})(?=.)/g,'$1-');
 if(!s.cloud||!format.test(s.cloud.code))delete s.cloud;
 let device;
 // Tells two devices with the same code apart. Created with the first upload.
 function deviceId(){
  if(!device)try{
   const slot='weedmon.3d.beta.geraet';
   device=localStorage.getItem(slot);
   if(!device)localStorage.setItem(slot,device=hex(9));
  }catch{device=device||hex(9)}
  return device;
 }
 // Compare without the bookkeeping, so that opening the game is no progress.
 function fingerprint(state){
  let h=5381;
  for(const c of JSON.stringify({...state,cloud:0}))h=(h*33^c.codePointAt(0))>>>0;
  return h;
 }
 const cloud={
  conflict:null,error:'',busy:false,last:0,frozen:false,
  async save(force=false,overwrite=false){
   if(!s.cloud||this.busy||this.frozen||offline())return false;
   if(this.conflict&&!overwrite)return false;
   if(!force&&Date.now()-this.last<120000)return false;
   save();
   // Another tab has newer progress, or this device cannot store anything.
   if(!$('unsaved').hidden){this.error='Dieser Spielstand ist auf dem Gerät nicht gespeichert.';return false}
   const mark=fingerprint(s);
   if(mark===s.cloud.mark&&!overwrite){this.error='';return true}
   const data={...s};delete data.cloud;
   this.busy=true;
   try{
    const r=await rpc('w3_cloud_save',{p_code:s.cloud.code,p_data:data,p_dev:deviceId(),p_base:count(s.cloud.rev),p_force:overwrite});
    if(r?.conflict){this.conflict=r;ask();return false}
    if(r?.skipped){this.error='Gerade erst gesichert. Versuch es gleich noch einmal.';return false}
    Object.assign(s.cloud,{rev:count(r.rev),mark,saved:Date.now()});
    this.conflict=null;this.error='';this.last=Date.now();save();return true;
   }catch(e){this.error=explain(e);return false}
   finally{this.busy=false}
  },
  async enable(){
   if(!s.cloud){
    const code=random(16).map(b=>letters[b%32]).join('').replace(/(.{4})(?=.)/g,'$1-');
    s.cloud={code,rev:0};
    if(!await this.save(true)){delete s.cloud;save();return false}
   }
   return true;
  },
  async check(){
   if(!s.cloud||this.busy||this.frozen||this.conflict||offline())return;
   try{
    const r=await rpc('w3_cloud_info',{p_code:s.cloud.code});
    if(r&&r.dev!==deviceId()&&r.rev>count(s.cloud.rev)){this.conflict=r;ask()}
   }catch{ /* Try again when the game is opened the next time. */ }
  },
  // Look first, replace later: the player sees what the code belongs to.
  async find(input){
   const code=normal(input);
   if(!format.test(code))throw Error('Der Code hat das Format XXXX-XXXX-XXXX-XXXX.');
   let r;
   try{r=await rpc('w3_cloud_load',{p_code:code})}catch(e){throw Error(explain(e))}
   if(!r)throw Error('Zu diesem Code gibt es keinen Spielstand. Codes aus dem Hauptspiel gelten hier nicht.');
   if(!Adventure.valid(r.data))throw Error('Dieser Spielstand passt nicht zu deiner Spielversion. Lade das Spiel neu.');
   return {code,...r};
  },
  use({code,data,rev,updated}){
   const state={...data,cloud:{code,rev:count(rev),saved:Date.parse(updated)||Date.now()}};
   state.cloud.mark=fingerprint(state);
   this.frozen=true;
   try{localStorage.setItem(Adventure.key,JSON.stringify(state))}
   catch{this.frozen=false;throw Error('Auf diesem Gerät kann nichts gespeichert werden.')}
   // The running game notices the foreign save and will not write over it.
   location.reload();
  }
 };
 const when=t=>new Date(t).toLocaleString('de-DE',{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});
 function ask(){
  if($('cloudAsk'))return;
  const d=document.createElement('dialog');d.id='cloudAsk';
  const add=(tag,text)=>{const e=document.createElement(tag);e.textContent=text;d.append(e);return e};
  add('h2','☁️ Neuerer Spielstand gefunden');
  add('p','Mit deinem Cloud-Code wurde auf einem anderen Gerät weitergespielt (gesichert am '+when(cloud.conflict.updated)+').');
  add('p','Bis du dich entscheidest, sichert dieses Gerät nichts in die Cloud.');
  const load=add('button','Neueren Spielstand laden'),keep=add('button','Diesen hier behalten'),later=add('button','Später entscheiden'),note=add('p','');
  note.setAttribute('role','status');load.className='main';
  const buttons=[load,keep,later],lock=on=>buttons.forEach(b=>b.disabled=on);
  load.onclick=async()=>{
   lock(true);note.textContent='Lade Spielstand …';
   try{cloud.use(await cloud.find(s.cloud.code))}catch(e){lock(false);note.textContent=e.message}
  };
  keep.onclick=async()=>{
   if(!keep.dataset.sure){keep.dataset.sure=1;keep.textContent='Sicher? Der Fortschritt vom anderen Gerät geht verloren';return}
   lock(true);note.textContent='Sichere …';
   if(await cloud.save(true,true))d.close();
   else{lock(false);note.textContent=cloud.error||'Das hat nicht geklappt. Versuch es noch einmal.'}
  };
  later.onclick=()=>d.close();
  d.onclose=()=>d.remove();
  document.body.append(d);d.showModal();
 }
 const quietly=p=>p.catch(()=>{});
 setInterval(()=>{quietly(rank.submit());cloud.save()},20000);
 setTimeout(()=>cloud.check(),2500);
 document.addEventListener('visibilitychange',()=>{
  if(document.hidden){quietly(rank.submit(true));cloud.save(true)}
  else cloud.check();
 });
 return {rank,cloud,ask,when,normal};
}
