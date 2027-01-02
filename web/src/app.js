/* Fringe — gamified, modular learning. Modules are JSON files the user imports. */
(function(){
"use strict";
const KEY='fringe.state.v1';
const $=(s,r=document)=>r.querySelector(s);
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const today=()=>{const d=new Date();return Math.floor((d.getTime()-d.getTimezoneOffset()*6e4)/864e5)};
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
const BOX_DAYS=[0,1,2,4,8,16,32];
const MAXBOX=6;

/* ---------------- state ---------------- */
function fresh(){return{v:1,modules:{},order:[],prog:{},lessons:{},xp:0,days:{},streak:0,best:0,lastDay:null,badges:{},crowns:{},
  settings:{goal:150,sound:true,haptic:true,retention:0.9,cap:100,think:true,autoUpd:true},rl:{},calcHist:[],stats:{answered:0,correct:0,bestCombo:0,committee:0,bosses:0,perfect:0}}}
let S;
try{S=JSON.parse(localStorage.getItem(KEY))||fresh()}catch(e){S=fresh()}
S=Object.assign(fresh(),S);S.settings=Object.assign(fresh().settings,S.settings);S.stats=Object.assign(fresh().stats,S.stats);
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){toast('Storage full — could not save')}}

/* ---------------- levels ---------------- */
const TITLES=[[1,'Photon'],[3,'Undergrad'],[5,'Lab Rat'],[8,'First-Year'],[11,'Bench Jockey'],[14,'Qualifier'],[18,'Candidate'],[23,'ABD'],[28,'Defender'],[34,'Doctor'],[42,'Postdoc'],[52,'PI'],[65,'Fellow']];
const xpFor=L=>50*L*(L-1);              // total XP to reach level L
const levelOf=xp=>Math.max(1,Math.floor((1+Math.sqrt(1+xp/12.5))/2));
function titleOf(L){let t=TITLES[0][1];for(const [l,n] of TITLES)if(L>=l)t=n;return t}

/* ---------------- badges ---------------- */
const BADGES=[
 ['first','✨','First light','Answer a question correctly'],
 ['import','📦','Module loader','Import a module'],
 ['read5','📖','Reader','Finish 5 lessons'],
 ['read20','📚','Bookworm','Finish 20 lessons'],
 ['combo10','🔥','On a roll','10-answer combo'],
 ['combo25','☄️','Phase locked','25-answer combo'],
 ['perfect','💯','Flawless','100% on a practice set'],
 ['streak3','📅','Habit','3-day streak'],
 ['streak7','🗓️','Week locked','7-day streak'],
 ['streak30','🏛️','Allan-stable','30-day streak'],
 ['boss','👑','Boss slayer','Beat a unit boss'],
 ['boss5','🏰','Kingdom','Beat 5 unit bosses'],
 ['master','⭐','Mastery','Get 3 stars on a unit'],
 ['math10','🧮','Number cruncher','Get 10 math questions right'],
 ['nohint','🧠','No training wheels','Finish a 10-question set without hints, all correct'],
 ['c100','🎯','Century','100 correct answers'],
 ['c500','🛰️','Five hundred','500 correct answers'],
 ['lvl10','🚀','Level 10','Reach level 10'],
 ['owl','🦉','Night shift','Study between midnight and 4 am'],
 ['goal','⚡','Daily goal','Hit your daily XP goal']];
function award(id){if(S.badges[id])return;S.badges[id]=Date.now();const b=BADGES.find(x=>x[0]===id);if(b){pendingBadges.push(b);toast(b[1]+' Badge: '+b[2]);sfx('badge')}}
let pendingBadges=[];

/* ---------------- xp / streak ---------------- */
function addXP(n){
  n=Math.round(n);if(n<=0)return;
  const before=levelOf(S.xp);S.xp+=n;const d=today();
  S.days[d]=(S.days[d]||0)+n;
  if(S.lastDay!==d){S.streak=(S.lastDay===d-1)?S.streak+1:1;S.lastDay=d;S.best=Math.max(S.best,S.streak)}
  if(S.streak>=3)award('streak3');if(S.streak>=7)award('streak7');if(S.streak>=30)award('streak30');
  if(S.days[d]>=S.settings.goal)award('goal');
  const h=new Date().getHours();if(h<4)award('owl');
  const after=levelOf(S.xp);if(after>before){levelUps.push(after);sfx('level')}
  if(after>=10)award('lvl10');
  save();
}
let levelUps=[];
function streakAlive(){return S.lastDay!=null&&today()-S.lastDay<=1?S.streak:0}

/* ---------------- sound / haptics ---------------- */
let actx;
function sfx(kind){
  if(!S.settings.sound)return;
  try{actx=actx||new (window.AudioContext||window.webkitAudioContext)();
    const seq={ok:[[660,.06],[990,.09]],bad:[[220,.14]],badge:[[523,.07],[659,.07],[784,.07],[1047,.14]],level:[[392,.08],[523,.08],[659,.08],[784,.08],[1047,.2]],tick:[[880,.03]]}[kind]||[[440,.05]];
    let t=actx.currentTime;
    for(const [f,d] of seq){const o=actx.createOscillator(),g=actx.createGain();o.type=kind==='bad'?'sawtooth':'triangle';o.frequency.value=f;
      g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(.12,t+.01);g.gain.exponentialRampToValueAtTime(.0001,t+d);
      o.connect(g).connect(actx.destination);o.start(t);o.stop(t+d+.02);t+=d*.9}
  }catch(e){}
}
function buzz(ms){if(!S.settings.haptic)return;try{if(window.AndroidBridge&&AndroidBridge.vibrate)AndroidBridge.vibrate(ms);else if(navigator.vibrate)navigator.vibrate(ms)}catch(e){}}

/* ---------------- UI helpers ---------------- */
function ask(msg,yes,label){const o=document.createElement('div');o.style.cssText='position:fixed;inset:0;background:#000a;z-index:40;display:grid;place-items:end center;padding:16px';
  o.innerHTML=`<div class="card" style="max-width:520px;width:100%;margin-bottom:24px"><p style="margin-top:0">${esc(msg)}</p><div class="row"><button class="btn" data-n>Cancel</button><button class="btn pri" data-y>${esc(label||'OK')}</button></div></div>`;
  document.body.appendChild(o);o.onclick=e=>{if(e.target===o||e.target.closest('[data-n]'))o.remove();else if(e.target.closest('[data-y]')){o.remove();yes()}}}
function toast(msg){const t=document.createElement('div');t.className='toast';t.textContent=msg;document.body.appendChild(t);setTimeout(()=>t.remove(),2600)}
function floatText(s){const f=document.createElement('div');f.className='float';f.textContent=s;document.body.appendChild(f);setTimeout(()=>f.remove(),1000)}
function confetti(){
  const c=document.createElement('canvas');c.className='fx';c.width=innerWidth;c.height=innerHeight;document.body.appendChild(c);
  const g=c.getContext('2d'),cols=['#3fd0ff','#7c5cff','#ffd23f','#36d399','#ff5c7a'];
  const P=Array.from({length:140},()=>({x:Math.random()*c.width,y:-20-Math.random()*c.height*.5,vx:(Math.random()-.5)*3,vy:2+Math.random()*4,r:3+Math.random()*5,a:Math.random()*6,col:cols[Math.random()*5|0]}));
  let n=0;(function f(){g.clearRect(0,0,c.width,c.height);for(const p of P){p.x+=p.vx;p.y+=p.vy;p.vy+=.05;p.a+=.1;g.fillStyle=p.col;g.save();g.translate(p.x,p.y);g.rotate(p.a);g.fillRect(-p.r,-p.r/2,p.r*2,p.r);g.restore()}
    if(++n<160)requestAnimationFrame(f);else c.remove()})();
}

/* ---------------- markdown + math ---------------- */
function tex(src,display){try{return katex.renderToString(src,{displayMode:display,throwOnError:false,strict:'ignore'})}catch(e){return '<code>'+esc(src)+'</code>'}}
function inline(s){
  // s already html-escaped, math replaced with tokens
  return s.replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/(^|[^*])\*([^*\s][^*]*)\*/g,'$1<i>$2</i>');
}
function diagOf(id){for(const k in S.modules){const d=S.modules[k].diagrams;if(d&&d[id])return d[id]}return null}
const svgURI=svg=>'data:image/svg+xml;charset=utf-8,'+encodeURIComponent(svg);
function diagHTML(D,opts){opts=opts||{};// image + optional masks over the labels
  const masks=opts.mask?D.boxes.map((b,i)=>i!==opts.ask?'':`<g class="dm${i===opts.ask?' tgt':''}" data-b="${i}"><rect x="${b.x}" y="${b.y}" width="${b.w}" height="${b.h}" rx="6"/>${i===opts.ask?`<text x="${b.x+b.w/2}" y="${b.y+b.h/2}" dominant-baseline="central" text-anchor="middle">?</text>`:''}</g>`).join(''):'';
  return `<div class="diag"><img src="${svgURI(D.svg)}" alt="${esc(D.title||'diagram')}">${masks?`<svg class="dov" viewBox="0 0 ${D.w} ${D.h}" preserveAspectRatio="xMidYMid meet">${masks}</svg>`:''}</div>`}
function imgSrc(id){for(const k in S.modules){const im=S.modules[k].images;if(im&&im[id])return im[id]}return null}
function md(src,opts){
  opts=opts||{};const M=[];const W=[];const CODE=[];
  src=String(src||'').replace(/^:::(\w+)[ \t]*(.*)\n([\s\S]*?)\n:::[ \t]*$/gm,(_,kind,title,inner)=>{const body=md(inner);
      M.push(kind==='details'?`<details class="mdx"><summary>${mdi(title||'Details')}</summary>${body}</details>`:`<div class="callout ${esc(kind)}">${title?`<div class="ct">${mdi(title)}</div>`:''}${body}</div>`);return '\n\u0001'+(M.length-1)+'\u0001\n'})
    .replace(/`([^`\n]+)`/g,(_,c)=>{CODE.push(c);return '\u0003'+(CODE.length-1)+'\u0003'})
    .replace(/\[\[sim:([\w-]+)((?:\s+[\w-]+=[^\s\]]+)*)\]\]/g,(_,id,o)=>{M.push(`<div class="widget" data-w="__sim" data-sim="${esc(id)}" data-opts="${esc((o||'').trim())}"></div>`);return '\n\u0001'+(M.length-1)+'\u0001\n'})
    .replace(/\$\$([\s\S]+?)\$\$/g,(_,m)=>{M.push(tex(m.trim(),true));return '\u0001'+(M.length-1)+'\u0001'})
    .replace(/\$([^\$\n]+?)\$/g,(_,m)=>{M.push(tex(m,false));return '\u0001'+(M.length-1)+'\u0001'})
    .replace(/\[\[widget:([a-z0-9_-]+)((?:\s+[\w-]+=[^\s\]]+)*)\]\]/gi,(_,w,o)=>{W.push(w+(o||''));return '\u0002'+(W.length-1)+'\u0002'})
    .replace(/\[\[diagram:([\w-]+)\]\]/g,(_,id)=>{const D=diagOf(id);M.push(D?diagHTML(D):`<span class="dim">[missing diagram ${esc(id)}]</span>`);return '\u0001'+(M.length-1)+'\u0001'})
    .replace(/!\[([^\]]*)\]\(img:([\w-]+)\)/g,(_,alt,id)=>{const src=imgSrc(id);M.push(src?`<img class="fig" alt="${esc(alt)}" src="${src}">`:`<span class="dim">[missing figure ${esc(id)}]</span>`);return '\u0001'+(M.length-1)+'\u0001'});
  const lines=esc(src).split('\n');let out='',i=0;
  const para=[];const flush=()=>{if(para.length){out+='<p>'+inline(para.join(' '))+'</p>';para.length=0}};
  while(i<lines.length){
    const L=lines[i];
    if(/^\s*$/.test(L)){flush();i++;continue}
    let m;
    if((m=L.match(/^(#{1,3})\s+(.*)/))){flush();const h=m[1].length+1;out+=`<h${h}>${inline(m[2])}</h${h}>`;i++;continue}
    if(/^\u0002\d+\u0002\s*$/.test(L.trim())){flush();out+=L.trim();i++;continue}
    if(/^&gt;\s?/.test(L)){flush();const q=[];while(i<lines.length&&/^&gt;\s?/.test(lines[i])){q.push(lines[i].replace(/^&gt;\s?/,''));i++}out+='<blockquote>'+inline(q.join(' '))+'</blockquote>';continue}
    if(/^\s*[-*]\s+/.test(L)){flush();out+='<ul>';while(i<lines.length&&/^\s*[-*]\s+/.test(lines[i])){out+='<li>'+inline(lines[i].replace(/^\s*[-*]\s+/,''))+'</li>';i++}out+='</ul>';continue}
    if(/^\s*\d+[.)]\s+/.test(L)){flush();out+='<ol>';while(i<lines.length&&/^\s*\d+[.)]\s+/.test(lines[i])){out+='<li>'+inline(lines[i].replace(/^\s*\d+[.)]\s+/,''))+'</li>';i++}out+='</ol>';continue}
    if(/^\s*\|/.test(L)){flush();const rows=[];while(i<lines.length&&/^\s*\|/.test(lines[i])){rows.push(lines[i]);i++}
      const cells=r=>r.trim().replace(/^\|/,'').replace(/\|$/,'').split('|').map(c=>inline(c.trim()));
      let h='<table>';rows.forEach((r,k)=>{if(/^\s*\|?\s*:?-{2,}/.test(r))return;const tg=k===0?'th':'td';h+='<tr>'+cells(r).map(c=>`<${tg}>${c}</${tg}>`).join('')+'</tr>'});out+=h+'</table>';continue}
    para.push(L);i++;
  }
  flush();
  out=out.replace(/<p>\u0001(\d+)\u0001<\/p>/g,(_,k)=>M[+k]).replace(/\u0001(\d+)\u0001/g,(_,k)=>M[+k]).replace(/\u0002(\d+)\u0002/g,(_,k)=>{const [w,...o]=W[+k].trim().split(/\s+/);return `<div class="widget" data-w="${esc(w)}" data-opts="${esc(o.join(' '))}"></div>`});
  out=out.replace(/\u0003(\d+)\u0003/g,(_,k)=>`<code>${esc(CODE[+k])}</code>`);
  if(opts.inline)out=out.replace(/^<p>([\s\S]*)<\/p>$/,'$1');
  return out;
}
const mdi=s=>md(s,{inline:true});

/* ---------------- modules ---------------- */
const APP_VERSION=20;
const Q_TYPES=['mcq','tf','numeric','oral','card','diagram','multi','order','match'];
const APP_CAPS=['sims-v1','sim-line','sim-param','sim-map','sim-bars','sim-ode','sim-fft','sim-hist','sim-stack','sim-rays','sim-animate','md-callouts','md-details','widget-opts',
  'q-multi','q-order','q-match','q-numeric-template','q-diagram','diagrams','images','glossary','lesson-key','lesson-symbols',...['comb','aom','mzi','iq','db','alias','rbw','servo','poincare','lorentz','nbudget','avgsim','allan'].map(w=>'widget-'+w)];
function instQ(q){const env={};
  for(const [k,v] of Object.entries(q.vars||{})){
    if(Array.isArray(v)){const [a,b,st]=v;let x=a+(b-a)*Math.random();if(st)x=Math.round((x-a)/st)*st+a;env[k]=+x.toPrecision(12)}
    else if(v&&Array.isArray(v.choices))env[k]=v.choices[Math.floor(Math.random()*v.choices.length)];
    else if(v&&typeof v==='object'){const lg=v.log;let x=lg?v.min*Math.pow(v.max/v.min,Math.random()):v.min+(v.max-v.min)*Math.random();if(v.step)x=Math.round(x/v.step)*v.step;if(v.sig)x=+x.toPrecision(v.sig);env[k]=x}
    else env[k]=evalExpr(v,env)}
  for(const [k,ex] of Object.entries(q.let||{}))env[k]=evalExpr(ex,env);
  const ans=evalExpr(q.expr,env);if(!isFinite(ans))throw Error('answer expression gave '+ans);
  const E2=Object.assign({answer:ans},env);
  const I=s=>s==null?s:String(s).replace(/\{\{([^}|]+)(?:\|(\d+))?\}\}/g,(m0,ex,sig,off,str)=>{const inMath=((str.slice(0,off).match(/\$/g)||[]).length%2)===1;
    let v;try{v=evalExpr(ex,E2)}catch(e){return '⚠'+e.message}const t=fmtSig(v,+sig||4);const mm=t.match(/^(-?[\d.]+)×10<sup>(-?\d+)<\/sup>$/);
    if(!mm)return t;const tex=`${mm[1]}\\times10^{${mm[2]}}`;return inMath?tex:`$${tex}$`});
  return Object.assign({},q,{prompt:I(q.prompt),hint:I(q.hint),solution:I(q.solution),answer:ans,_env:env})}
function validate(m){
  if(!m||typeof m!=='object')throw Error('Not a JSON object');
  if(m.format!=='fringe-module')throw Error('Missing "format": "fringe-module"');
  if(!m.id||!m.title)throw Error('Module needs "id" and "title"');
  if(!Array.isArray(m.units)||!m.units.length)throw Error('Module needs a non-empty "units" array');
  const ids=new Set();const skipped=[];
  m.units.forEach((u,ui)=>{
    if(!u.id||!u.title)throw Error(`Unit #${ui+1} needs id and title`);
    u.lessons=u.lessons||[];u.questions=u.questions||[];
    u.questions.forEach((q,qi)=>{
      if(!q.id)q.id=u.id+'-q'+qi;
      if(ids.has(q.id))throw Error('Duplicate question id '+q.id);ids.add(q.id);
      if(!Q_TYPES.includes(q.type)){skipped.push(q.id);return}
      if(q.type==='diagram'){const D=(m.diagrams||{})[q.diagram];if(!D||!Array.isArray(D.boxes)||!D.boxes[q.ask])throw Error(`Question ${q.id}: diagram "${q.diagram}" or box ${q.ask} missing`)}
      if(q.type==='mcq'&&(!Array.isArray(q.choices)||typeof q.answer!=='number'))throw Error(`Question ${q.id}: mcq needs choices[] and answer index`);
      if(q.type==='numeric'&&typeof q.answer!=='number'&&!(q.vars&&q.expr))throw Error(`Question ${q.id}: numeric needs a numeric answer, or vars + expr`);
      if(q.type==='numeric'&&q.vars&&q.expr){try{instQ(q)}catch(e){throw Error(`Question ${q.id}: ${e.message}`)}}
      if(q.type==='multi'&&(!Array.isArray(q.choices)||!Array.isArray(q.answers)))throw Error(`Question ${q.id}: multi needs choices[] and answers[]`);
      if(q.type==='order'&&(!Array.isArray(q.items)||q.items.length<2))throw Error(`Question ${q.id}: order needs items[] (in the correct order)`);
      if(q.type==='match'&&(!Array.isArray(q.pairs)||q.pairs.length<2))throw Error(`Question ${q.id}: match needs pairs[[left,right],...]`);
      if(q.type==='card'&&typeof q.answer!=='string')throw Error(`Question ${q.id}: card needs answer text`);
      if(q.type==='tf'&&typeof q.answer!=='boolean')throw Error(`Question ${q.id}: tf needs boolean answer`);
    });
    u.questions=u.questions.filter(q=>Q_TYPES.includes(q.type));
  });
  m._skipped=skipped.length;m._missing=(m.requires||[]).filter(r=>!APP_CAPS.includes(r));
  if(m.sims)for(const [id,sp] of Object.entries(m.sims)){if(!sp||typeof sp!=='object')throw Error('Sim '+id+' must be an object');
    try{Object.values(sp.vars||{}).forEach(cx);(sp.readouts||[]).forEach(r=>cx(r.expr))}catch(e){throw Error('Sim '+id+': '+e.message)}}
  return m;
}
function importText(text,opt){opt=opt||{};
  let m;try{m=validate(JSON.parse(text))}catch(e){toast('Import failed: '+e.message);return false}
  const existed=!!S.modules[m.id];S.modules[m.id]=m;if(!S.order.includes(m.id))S.order.push(m.id);
  award('import');save();toast((existed?'Updated ':'Imported ')+m.title+' ('+m.units.length+' units)');
  if(m._skipped||(m._missing&&m._missing.length))setTimeout(()=>toast(`⚠ ${m._skipped?m._skipped+' question(s) use a newer question type':''}${m._skipped&&m._missing.length?'; ':''}${m._missing.length?'needs: '+m._missing.join(', '):''}. Update Fringe, then re-import this module.`),2600);
  if(m.minApp&&m.minApp>APP_VERSION)setTimeout(()=>toast(`This module needs feature level ${m.minApp}+ (this app has ${APP_VERSION}). Some parts may not show.`),5200);
  if(!opt.stay)go('home',{},true);return true;
}
window.fringeImportText=t=>importText(t);

/* ---------- Update check (GitHub releases of netadmindave/Fringe) ---------- */
const UPD_API='https://api.github.com/repos/netadmindave/Fringe/releases/latest';
const _http={};let _hid=0,UPD=null,updBusy=false;
window.fringeHttp=(id,ok,body)=>{const p=_http[id];delete _http[id];if(p)ok?p.res(body):p.rej(Error(body||'network error'))};
function httpGet(url){
  if(window.AndroidBridge&&AndroidBridge.httpGet)return new Promise((res,rej)=>{const id='h'+(++_hid);_http[id]={res,rej};AndroidBridge.httpGet(id,url)});
  return fetch(url).then(r=>{if(!r.ok)throw Error('HTTP '+r.status);return r.text()});
}
function appBuild(){try{if(window.AndroidBridge&&AndroidBridge.appBuild)return +AndroidBridge.appBuild()||0}catch(e){}return 0}
function openUrl(u){if(window.AndroidBridge&&AndroidBridge.openUrl)AndroidBridge.openUrl(u);else window.open(u,'_blank')}
function verCmp(a,b){const x=String(a||'0').split('.').map(n=>parseInt(n)||0),y=String(b||'0').split('.').map(n=>parseInt(n)||0);
  for(let i=0;i<Math.max(x.length,y.length);i++){const d=(x[i]||0)-(y[i]||0);if(d)return d>0?1:-1}return 0}
async function checkUpdates(silent){
  if(updBusy)return;updBusy=true;if(route.name==='settings')render();
  try{
    const rel=JSON.parse(await httpGet(UPD_API));
    const build=parseInt(String(rel.tag_name||'').replace(/\D/g,''))||0,mine=appBuild();
    const apk=(rel.assets||[]).find(a=>/\.apk$/i.test(a.name));
    const mods=[],avail=[];
    for(const a of rel.assets||[]){const mm=a.name.match(/^(.+)\.fringe\.json$/);if(!mm)continue;const id=mm[1],inst=S.modules[id];
      if(!inst){avail.push({id,url:a.browser_download_url});continue}
      try{const txt=await httpGet(a.browser_download_url),nm=JSON.parse(txt);
        if(verCmp(nm.moduleVersion,inst.moduleVersion)>0)mods.push({id,title:nm.title||id,from:inst.moduleVersion||'1',to:nm.moduleVersion,text:txt})}catch(e){}}
    UPD={when:Date.now(),build,mine,tag:rel.tag_name,apk:apk&&apk.browser_download_url,app:mine>0&&build>mine,mods,avail};
    S.settings.updLast=Date.now();save();
    const n=(UPD.app?1:0)+mods.length;
    if(n)toast(UPD.app?`Fringe build ${build} is available${mods.length?` (+${mods.length} module update${mods.length>1?'s':''})`:''}. See Settings.`:`${mods.length} module update${mods.length>1?'s':''} available. See Settings.`);
    else if(!silent)toast('Everything is up to date');
  }catch(e){if(!silent)toast('Update check failed: '+e.message)}
  finally{updBusy=false;if(route.name==='settings')render()}
}
function updCard(){
  const mine=appBuild(),last=S.settings.updLast?new Date(S.settings.updLast).toLocaleString():'never';
  let res='';
  if(UPD){
    if(UPD.app)res+=`<div class="sw"><div><b>🆕 Fringe build ${UPD.build} is available</b><div class="dim">You have build ${UPD.mine}. Android asks to install it over this version; your progress and modules are kept.</div></div><button class="btn sm" id="updApk">Download</button></div>`;
    else if(UPD.mine)res+=`<div class="sw"><div>✅ App is up to date (build ${UPD.mine})</div></div>`;
    UPD.mods.forEach(m=>res+=`<div class="sw"><div><b>${esc(m.title)}</b><div class="dim">v${esc(m.from)} → v${esc(m.to)}</div></div><button class="btn sm" data-updmod="${esc(m.id)}">Update</button></div>`);
    if(UPD.mods.length>1)res+=`<button class="btn" id="updAll" style="margin-top:8px">Update all modules (${UPD.mods.length})</button>`;
    if(!UPD.mods.length)res+=`<div class="sw"><div>✅ Installed modules are up to date</div></div>`;
    if(UPD.avail.length)res+=`<div class="dim" style="margin-top:8px">Also in this release (not installed):</div>`+UPD.avail.map(a=>`<div class="sw"><div>${esc(a.id)}</div><button class="btn sm" data-updnew="${esc(a.id)}">Install</button></div>`).join('');
  }
  return `<h2>Updates</h2><div class="card">
  <div class="sw"><div><span>${mine?`App build ${mine}`:'Web version'}</span><div class="dim">Last checked: ${esc(last)}</div></div><button class="btn sm" id="updChk" ${updBusy?'disabled':''}>${updBusy?'Checking…':'Check now'}</button></div>
  <div class="sw"${res?'':' style="border:0"'}><div><span>Check automatically</span><div class="dim">Once a day when the app opens. Only contacts GitHub.</div></div><input type="checkbox" id="updAuto" ${S.settings.autoUpd?'checked':''}></div>
  ${res}</div>`;
}
function bindUpd(){
  $('#updChk').onclick=()=>checkUpdates(false);
  $('#updAuto').onchange=e=>{S.settings.autoUpd=e.target.checked;save()};
  const a=$('#updApk');if(a)a.onclick=()=>openUrl(UPD.apk);
  const inst=id=>{const m=UPD.mods.find(x=>x.id===id);if(m&&importText(m.text,{stay:true}))UPD.mods=UPD.mods.filter(x=>x!==m)};
  document.querySelectorAll('[data-updmod]').forEach(b=>b.onclick=()=>{inst(b.dataset.updmod);render()});
  const all=$('#updAll');if(all)all.onclick=()=>{UPD.mods.slice().forEach(m=>inst(m.id));render()};
  document.querySelectorAll('[data-updnew]').forEach(b=>b.onclick=async()=>{const x=UPD.avail.find(v=>v.id===b.dataset.updnew);b.disabled=true;b.textContent='…';
    try{if(importText(await httpGet(x.url),{stay:true}))UPD.avail=UPD.avail.filter(v=>v!==x)}catch(e){toast('Download failed: '+e.message)}render()});
}
function pickFile(accept,cb){const inp=document.createElement('input');inp.type='file';inp.accept=accept||'.json,application/json,*/*';
  inp.onchange=()=>{const f=inp.files[0];if(!f)return;const r=new FileReader();r.onload=()=>cb(String(r.result));r.readAsText(f)};inp.click()}
function saveFile(name,text){
  if(window.AndroidBridge&&AndroidBridge.saveFile){AndroidBridge.saveFile(name,text);return}
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'application/json'}));a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500);
}

const P=(mid,qid)=>S.prog[mid+'/'+qid];
function qState(mid,q){return P(mid,q.id)||{b:0,d:0,n:0,c:0}}
const KNOWN_AT=3;
// streak of consecutive clean correct answers; migrate old progress once (box ≈ consecutive rights; a past miss costs one)
function streakOf(st){if(!st)return 0;if(st.s==null)st.s=st.l===0?0:Math.max(0,st.b-(st.n>st.c?1:0));return st.s}
const isKnown=(mid,q)=>{const st=P(mid,q.id);return !!(st&&(st.k||(st.k==null&&streakOf(st)>=KNOWN_AT&&(st.k=1))))};
const kindOf=q=>q.kind||(q.type==='numeric'?'math':'concept');
function autoQs(u,kind){return u.questions.filter(q=>q.type!=='oral'&&(!kind||kindOf(q)===kind))}
function openQs(mid,qs){return qs.filter(q=>!isKnown(mid,q))}
function knownCount(mid,units){let n=0;for(const u of units)for(const q of u.questions)if(isKnown(mid,q))n++;return n}
function oralQs(u){return u.questions.filter(q=>q.type==='oral')}
// Mastery: first correct answer = 70%, each later correct review adds 10% (100% after three). Wrong last time = 20%. Unseen = 0. Oral questions are excluded.
function qScore(st){if(!st||!st.n)return 0;if(st.k)return 1;const last=st.l!=null?st.l:(st.c>0?2:0);if(last===0)return .2;return Math.min(1,.6+.1*st.b)}
function unitMastery(mid,u,kind){const qs=autoQs(u,kind);if(!qs.length)return kind?null:0;let s=0;for(const q of qs)s+=isKnown(mid,q)?1:qScore(P(mid,q.id));return s/qs.length}
function moduleMastery(m){if(!m.units.length)return 0;return m.units.reduce((a,u)=>a+unitMastery(m.id,u),0)/m.units.length}
function stars(p){return p>=.9?3:p>=.7?2:p>=.4?1:0}
function lessonDone(mid,uid,lid){return !!S.lessons[mid+'/'+uid+'/'+lid]}
// Module activity: practice answers and lesson visits (reviews don't count). Modules idle for
// INACTIVE_DAYS are left out of Review until you practice them again; their schedule keeps running.
const INACTIVE_DAYS=30;
function markActive(mid){(S.act||(S.act={}))[mid]=today()}
function lastActive(mid){const a=S.act||(S.act={});if(a[mid]!=null)return a[mid];let best=null;const pre=mid+'/';
  for(const k in S.prog)if(k.startsWith(pre)){const st=S.prog[k];const d=st.lr!=null?st.lr:(st.n?st.d-(BOX_DAYS[st.b]||1):null);if(d!=null&&(best==null||d>best))best=d}
  for(const k in S.lessons)if(k.startsWith(pre)){const d=Math.floor((S.lessons[k]-new Date().getTimezoneOffset()*6e4)/864e5);if(best==null||d>best)best=d}
  if(best!=null)a[mid]=best;return best}
function modActive(mid){const d=lastActive(mid);return d==null||today()-d<=INACTIVE_DAYS}
function dueItems(filter){const d=today(),out=[];
  for(const mid of S.order){const m=S.modules[mid];if(!m)continue;for(const u of m.units)for(const q of u.questions){
    const st=P(mid,q.id);if(st&&st.n>0&&st.d<=d&&!isKnown(mid,q)&&(!filter||filter(q)))out.push({mid,u,q,st})}}
  return out}

/* ---------------- router ---------------- */
let route={name:'home',p:{}};const hist=[];
function go(name,p,replace){arranging=false;document.querySelectorAll('.calcwrap,.padwrap').forEach(x=>x.remove());if(!replace&&route.name!=='quiz')hist.push(route);route={name,p:p||{}};stopTimers();render();scrollTo(0,0)}
let quitOK=false;
function back(){if(route.name==='quiz'&&sess&&!sess.done&&!quitOK){ask('Quit this session? Answers so far are kept.',()=>{quitOK=true;back();quitOK=false},'Quit');return true}
  if(!hist.length){if(route.name!=='home'){route={name:'home',p:{}};render();return true}return false}
  route=hist.pop();stopTimers();render();return true}
window.fringeBack=()=>back();
let timers=[];function stopTimers(){timers.forEach(clearInterval);timers=[]}

function topbar(title,right){return `<div class="top"><button class="back" data-a="back">←</button><div class="title">${title}</div>${right||''}</div>`}
function nav(on){return `<div class="nav"><button data-go="home" class="${on==='home'?'on':''}"><b>🏠</b>Home</button><button data-go="review" class="${on==='review'?'on':''}"><b>🔁</b>Review</button><button data-go="stats" class="${on==='stats'||on==='problems'?'on':''}"><b>📊</b>Stats</button><button data-go="badges" class="${on==='badges'?'on':''}"><b>🏅</b>Badges</button><button data-go="settings" class="${on==='settings'?'on':''}"><b>⚙️</b>Settings</button></div>`}

/* ---------------- reading & focus ---------------- */
const FONTS={system:['System default','system-ui,-apple-system,"Segoe UI",Roboto,sans-serif'],dys:['OpenDyslexic','"OpenDyslexic",system-ui,sans-serif'],
  atk:['Atkinson Hyperlegible','"Atkinson Hyperlegible",system-ui,sans-serif'],lex:['Lexend','"Lexend",system-ui,sans-serif']};
function rp(){return Object.assign({font:'system',size:100,lh:1.5,spacing:false,focus:false,symkey:true,keyidea:true},S.reading||{})}
function applyReading(){const r=rp(),de=document.documentElement;de.style.setProperty('--ui-font',(FONTS[r.font]||FONTS.system)[1]);
  de.style.fontSize=(16*r.size/100)+'px';de.style.setProperty('--lh',r.lh);de.classList.toggle('wide-sp',!!r.spacing)}
// Symbol key: module-level "glossary" {latex: meaning} plus lesson-level "symbols" [[latex, meaning], ...]
function normTex(t){return String(t).replace(/\\mu\s*\\(?:text|mathrm)\{[^}]*\}/g,' ').replace(/\\\s*\\Omega/g,' ').replace(/\s+/g,'').replace(/_\{([A-Za-z0-9])\}/g,'_$1').replace(/\^\{([A-Za-z0-9])\}/g,'^$1').replace(/\\(left|right|big|Big)/g,'')}
function mathOf(text){const out=[];String(text||'').replace(/\$\$([\s\S]+?)\$\$|\$([^$\n]+?)\$/g,(_,a,b)=>{out.push(a||b);return ''});return out.map(normTex).join(' ; ')}
const _symRe=new Map();
function symbolsFor(text,mod,extra){const m=mathOf(text),mPlain=m.replace(/\\(text|mathrm|operatorname)\{[^}]*\}/g,' ');const seen=new Set(),out=[];
  const add=(k,v)=>{const nk=normTex(k);if(seen.has(nk))return;seen.add(nk);out.push([k,v])};
  (extra||[]).forEach(([k,v])=>add(k,v));
  const g=(mod&&mod.glossary)||{};for(const k in g){const nk=normTex(k);let re=_symRe.get(nk);
    if(!re){const e=nk.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');const hasSub=/[_^]/.test(nk);re=new RegExp('(?<![A-Za-z\\\\_^])'+e+(hasSub?'(?![A-Za-z0-9])':'(?![A-Za-z_])'));_symRe.set(nk,re)}
    if(re.test(/\\(text|mathrm|operatorname)/.test(nk)?m:mPlain))add(k,g[k])}
  return out}
function symTable(list){if(!list.length)return '';return `<table class="symtab"><tbody>${list.map(([k,v])=>`<tr><td class="symk">${(()=>{try{return katex.renderToString(k,{throwOnError:false})}catch(e){return esc(k)}})()}</td><td>${mdi(v)}</td></tr>`).join('')}</tbody></table>`}
function render(){
  const app=$('#app');const f=SCREENS[route.name]||SCREENS.home;app.innerHTML=f(route.p);
  app.querySelectorAll('[data-a="back"]').forEach(b=>b.onclick=()=>back());
  document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>{const n=b.dataset.go;if(n==='review')startReview();else go(n,{},route.name===n)});
  app.querySelectorAll('.widget[data-w]').forEach(mountWidget);
  (BIND[route.name]||(()=>{}))(route.p);
}

/* ---------------- screens ---------------- */
const SCREENS={},BIND={};

SCREENS.home=()=>{
  const L=levelOf(S.xp),lo=xpFor(L),hi=xpFor(L+1),pct=Math.round(100*(S.xp-lo)/(hi-lo));
  const td=S.days[today()]||0,g=S.settings.goal,gp=Math.min(1,td/g);
  const rp=reviewPlan(),due=rp.all.length;
  const ids=S.order.filter(id=>S.modules[id]);
  const mods=ids.map((id,k)=>{const m=S.modules[id],mm=moduleMastery(m);
    const nq=m.units.reduce((a,u)=>a+u.questions.length,0),nl=m.units.reduce((a,u)=>a+u.lessons.length,0);
    return `<div class="card tap" data-mod="${esc(id)}" style="border-left:5px solid ${esc(m.color||'#3fd0ff')}"><div class="unit"><div class="ic">${esc(m.icon||'📘')}</div><div class="bd"><div class="nm">${esc(m.title)}</div><div class="dim">${m.units.length} units · ${nl} lessons · ${nq} questions</div><div class="bar ok" style="margin-top:6px"><i style="width:${Math.round(mm*100)}%"></i></div></div><div class="dim">${Math.round(mm*100)}%</div></div>${arranging?`<div class="arr"><button class="btn sm" data-mv="top" data-id="${esc(id)}" ${k===0?'disabled':''}>⤒ Top</button><button class="btn sm" data-mv="up" data-id="${esc(id)}" ${k===0?'disabled':''}>↑</button><button class="btn sm" data-mv="down" data-id="${esc(id)}" ${k===ids.length-1?'disabled':''}>↓</button></div>`:''}</div>`}).join('');
  return `
  <div class="hero">
    <div class="lvl"><div class="lvbadge" style="--p:${pct}%"><span>${L}</span></div>
      <div style="flex:1"><div style="font-weight:800;font-size:1.2rem">${titleOf(L)}</div><div class="dim">${S.xp-lo} / ${hi-lo} XP to level ${L+1}</div><div class="bar" style="margin-top:6px"><i style="width:${pct}%"></i></div></div>
      <svg class="ring" viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" fill="none" stroke="#2a3a6a" stroke-width="4"/><circle cx="18" cy="18" r="15" fill="none" stroke="${gp>=1?'#36d399':'#ffb547'}" stroke-width="4" stroke-dasharray="${(94.2*gp).toFixed(1)} 94.2" transform="rotate(-90 18 18)" stroke-linecap="round"/><text x="18" y="22" text-anchor="middle" font-size="11" fill="#e8ecff" font-weight="700">⚡</text></svg>
    </div>
    <div class="chips"><span class="chip">🔥 ${streakAlive()} day${streakAlive()===1?'':'s'}</span><span class="chip">⚡ ${td}/${g} today</span><span class="chip">🏅 ${BADGES.filter(b=>S.badges[b[0]]).length}/${BADGES.length}</span><span class="chip">👑 ${Object.keys(S.crowns).length}</span></div>
  </div>
  <div style="margin-top:12px"><button class="btn pri" data-go="review">🔁 Review${due?` (${Math.min(due,rp.left)} today${due>rp.left?` · ${due} due`:''})`:''}</button></div>
  ${leeches().length?`<button class="btn" data-go="problems" style="margin-top:8px">🩹 Problem questions (${leeches().length})</button>`:''}
  <div class="hrow"><h2>Modules</h2>${ids.length>1?`<button class="btn sm ghost" id="arrange" style="width:auto">${arranging?'✓ Done':'⇅ Arrange'}</button>`:''}</div>
  ${mods||`<div class="card empty">No modules yet.<br>Import a <b>.json</b> module file to start learning.</div>`}
  <div class="grid2"><button class="btn" id="imp">📥 Import module</button><button class="btn" id="paste">📋 Paste JSON</button></div>
  ${nav('home')}`;
};
BIND.home=()=>{
  document.querySelectorAll('[data-mod]').forEach(c=>c.onclick=e=>{if(arranging||e.target.closest('[data-mv]'))return;go('module',{mid:c.dataset.mod})});
  if($('#arrange'))$('#arrange').onclick=()=>{arranging=!arranging;render()};
  document.querySelectorAll('[data-mv]').forEach(b=>b.onclick=e=>{e.stopPropagation();const id=b.dataset.id,o=S.order.filter(x=>S.modules[x]);const i=o.indexOf(id);if(i<0)return;
    o.splice(i,1);const j=b.dataset.mv==='top'?0:b.dataset.mv==='up'?Math.max(0,i-1):Math.min(o.length,i+1);o.splice(j,0,id);
    S.order=o.concat(S.order.filter(x=>!S.modules[x]));save();sfx('tick');render()});
  $('#imp').onclick=()=>pickFile(null,importText);
  $('#paste').onclick=()=>go('paste');
};

SCREENS.paste=()=>`${topbar('Paste module JSON')}<textarea id="pj" placeholder='{"format":"fringe-module", ...}'></textarea><div style="height:10px"></div><button class="btn pri" id="go">Import</button>`;
BIND.paste=()=>{$('#go').onclick=()=>importText($('#pj').value)};

SCREENS.module=({mid})=>{
  const m=S.modules[mid];if(!m)return SCREENS.home();
  const units=m.units.map((u,i)=>{const p=unitMastery(mid,u),st=stars(p),lr=u.lessons.filter(l=>lessonDone(mid,u.id,l.id)).length;
    return `<div class="card tap" data-u="${i}"><div class="unit"><div class="ic">${esc(u.icon||'🔹')}</div><div class="bd"><div class="nm">${esc(u.title)} ${S.crowns[mid+'/'+u.id]?'👑':''}</div>
    <div class="dim">${u.lessons.length?`${lr}/${u.lessons.length} lessons · `:''}${u.questions.length} ${u.questions.every(q=>q.type==='card')?'cards':'questions'}</div><div class="bar ok" style="margin-top:6px"><i style="width:${Math.round(p*100)}%"></i></div></div><div class="stars">${'★'.repeat(st)}${'☆'.repeat(3-st)}</div></div></div>`}).join('');
  return `${topbar(esc(m.title))}<div class="card"><div class="muted">${mdi(m.description||'')}</div><div class="dim" style="margin-top:6px">v${esc(m.moduleVersion||'1')} ${m.author?'· '+esc(m.author):''}</div></div>
  ${(()=>{const hc=m.units.some(u=>autoQs(u,'concept').length),hm=m.units.some(u=>autoQs(u,'math').length);
    return `<div class="${hc&&hm?'grid2':''}">${hc?'<button class="btn pri" id="mixc">💡 Concepts mix</button>':''}${hm?'<button class="btn pri" id="mixm">🧮 Math mix</button>':''}</div>`})()}${units}`;
};
BIND.module=({mid})=>{
  document.querySelectorAll('[data-u]').forEach(c=>c.onclick=()=>go('unit',{mid,ui:+c.dataset.u}));
  const m=S.modules[mid];if($('#mixc'))$('#mixc').onclick=()=>startPractice(mid,m.units,'Concepts · '+m.title,'concept');
  if($('#mixm'))$('#mixm').onclick=()=>startPractice(mid,m.units,'Math · '+m.title,'math');
};

SCREENS.unit=({mid,ui})=>{
  const m=S.modules[mid],u=m.units[ui];const p=unitMastery(mid,u),allRead=u.lessons.every(l=>lessonDone(mid,u.id,l.id));
  const ls=u.lessons.map((l,li)=>`<div class="card tap" data-l="${li}"><div class="unit"><div class="ic">${lessonDone(mid,u.id,l.id)?'✅':'📄'}</div><div class="bd"><div class="nm">${esc(l.title)}</div>${l.minutes?`<div class="dim">${l.minutes} min</div>`:''}</div></div></div>`).join('');
  const nOral=openQs(mid,oralQs(u)).length,nAuto=autoQs(u).length,nC=openQs(mid,autoQs(u,'concept')).length,nM=openQs(mid,autoQs(u,'math')).length;
  const tC=autoQs(u,'concept').length,tM=autoQs(u,'math').length;
  const pc=unitMastery(mid,u,'concept'),pm=unitMastery(mid,u,'math');
  const sub=(l,v,n)=>n?`<div style="margin-top:8px"><div class="row dim"><span>${l}</span><span style="text-align:right">${Math.round(v*100)}%</span></div><div class="bar ok"><i style="width:${Math.round(v*100)}%"></i></div></div>`:'';
  return `${topbar(esc(u.icon||'')+' '+esc(u.title))}
  ${u.summary?`<div class="card muted">${mdi(u.summary)}</div>`:''}
  <div class="card"><div class="row"><div><div class="dim">Mastery</div><div style="font-weight:800;font-size:1.3rem">${Math.round(p*100)}% <span class="stars">${'★'.repeat(stars(p))}${'☆'.repeat(3-stars(p))}</span></div></div>
  <div style="text-align:right">${S.crowns[mid+'/'+u.id]?'<span class="pill ok">👑 Boss beaten</span>':'<span class="pill">Boss not beaten</span>'}</div></div>
  ${sub('💡 Concepts',pc,tC)}${sub('🧮 Math',pm,tM)}
  ${(()=>{const k=knownCount(mid,[u]);return k?`<div class="row" style="margin-top:10px"><span class="dim">✓ ${k} of ${u.questions.length} known (skipped)</span><button class="btn sm ghost" id="unknown" style="width:auto">Reset known</button></div>`:''})()}</div>
  ${ls?`<h2>Lessons</h2>${ls}`:''}
  <h2>Play</h2>
  <div class="${tC&&tM?'grid2':''}">${tC?`<button class="btn pri" id="pc">💡 ${u.questions.some(q=>q.type==='card')?'Flashcards':'Concepts'} (${nC})</button>`:''}${tM?`<button class="btn pri" id="pm">🧮 Math (${nM})</button>`:''}</div><div style="height:8px"></div>
  ${oralQs(u).length?`<button class="btn" id="oral">${oralQs(u).every(q=>q.problem)?'📝 Past exam problems':'🗣️ Oral drill'} (${nOral})</button><div style="height:8px"></div>`:''}
  ${nAuto>=4?`<button class="btn gold" id="boss" ${allRead?'':'disabled'}>👹 Boss battle ${allRead?'':'(finish the lessons to unlock)'}</button>`:''}`;
};
BIND.unit=({mid,ui})=>{
  const m=S.modules[mid],u=m.units[ui];
  document.querySelectorAll('[data-l]').forEach(c=>c.onclick=()=>go('lesson',{mid,ui,li:+c.dataset.l}));
  if($('#unknown'))$('#unknown').onclick=()=>ask('Put the known questions in this unit back into rotation?',()=>{for(const q of u.questions){const st=P(mid,q.id);if(st){st.k=0;st.s=0}}save();render()},'Reset');
  if($('#pc'))$('#pc').onclick=()=>startPractice(mid,[u],'Concepts · '+u.title,'concept');
  if($('#pm'))$('#pm').onclick=()=>startPractice(mid,[u],'Math · '+u.title,'math');
  if($('#oral'))$('#oral').onclick=()=>startOral(mid,[u],'Oral drill · '+u.title,false);
  if($('#boss'))$('#boss').onclick=()=>startBoss(mid,u);
};

const lessonFocus={k:'',i:0,n:0};
SCREENS.lesson=({mid,ui,li})=>{
  const m=S.modules[mid],u=m.units[ui],l=u.lessons[li];const done=lessonDone(mid,u.id,l.id);
  const next=li+1<u.lessons.length;const r=rp();
  const key=l.key&&r.keyidea?`<div class="callout tip keyidea"><div class="ct">💡 Key idea</div>${md(l.key)}</div>`:'';
  const syms=r.symkey?symbolsFor(l.body+' '+(l.key||''),m,l.symbols):[];
  const symBox=syms.length?`<details class="mdx symbox" ${syms.length<=12?'open':''}><summary>🔤 What the symbols mean (${syms.length})</summary>${symTable(syms)}</details>`:'';
  // Focus mode: split at top-level headings into short sections shown one at a time
  let body;if(r.focus){const parts=String(l.body).split(/\n(?=#{1,2} )/).filter(x=>x.trim());lessonFocus.n=parts.length;if(lessonFocus.k!==mid+'/'+l.id){lessonFocus.k=mid+'/'+l.id;lessonFocus.i=0}
    const i=Math.min(lessonFocus.i,parts.length-1);
    body=`<div class="focusbar">${parts.map((_,j)=>`<span class="${j<i?'d':j===i?'c':''}"></span>`).join('')}</div><div class="lesson">${md(parts[i])}</div>
      <div class="grid2" style="margin-top:10px"><button class="btn" id="fprev" ${i?'':'disabled'}>← Back</button><button class="btn ${i<parts.length-1?'pri':''}" id="fnext" ${i<parts.length-1?'':'disabled'}>${i<parts.length-1?`Next part (${i+2}/${parts.length}) →`:'End of lesson'}</button></div>`;
    if(i<parts.length-1)return `${topbar(esc(l.title))}${key}${symBox}${body}`}
  else body=`<div class="lesson">${md(l.body)}</div>`;
  return `${topbar(esc(l.title))}${key}${symBox}${body}
  <div style="height:14px"></div><button class="btn pri" id="done">${done?'✅ Completed':'✔ Complete lesson  +25 XP'}</button><div style="height:8px"></div>
  <div class="grid2"><button class="btn" id="prac">🎯 Practice unit</button><button class="btn" id="next" ${next?'':'disabled'}>Next lesson →</button></div>`;
};
BIND.lesson=({mid,ui,li})=>{
  const m=S.modules[mid],u=m.units[ui],l=u.lessons[li];const k=mid+'/'+u.id+'/'+l.id;markActive(mid);save();
  if($('#fnext'))$('#fnext').onclick=()=>{lessonFocus.i++;render();window.scrollTo(0,0)};if($('#fprev'))$('#fprev').onclick=()=>{lessonFocus.i=Math.max(0,lessonFocus.i-1);render();window.scrollTo(0,0)};
  if(!$('#done'))return;
  const complete=()=>{if(!S.lessons[k]){S.lessons[k]=Date.now();addXP(25);floatText('+25 XP');sfx('ok');
    const n=Object.keys(S.lessons).length;if(n>=5)award('read5');if(n>=20)award('read20');save()}};
  $('#done').onclick=()=>{complete();render()};
  $('#prac').onclick=()=>{complete();startPractice(mid,[u],u.title)};
  $('#next').onclick=()=>{complete();go('lesson',{mid,ui,li:li+1},true)};
};

/* ---------------- sessions ---------------- */
let sess=null;
// Mixes (more than one unit) skew toward the earliest units you haven't learned yet: weight falls
// linearly from 1 (first unlearned unit) to MIX_LAST_W (last). Learned units (3-star mastery for
// this kind) drop to MIX_LAST_W and don't count, so the focus moves on as you master sections.
// Due and unseen questions are still favored within that; known questions are never picked.
const MIX_LAST_W=0.2,LEARNED=0.9;
function pickForPractice(mid,units,n,kind){
  const d=today();const pool=[];const N=units.length;
  const learned=units.map(u=>{const m=unitMastery(mid,u,kind);return m!=null&&m>=LEARNED});
  const open=learned.filter(x=>!x).length;let rank=0;
  units.forEach((u,ui)=>{let uw=1;if(N>1){if(learned[ui])uw=MIX_LAST_W;else{uw=open>1?1-(1-MIX_LAST_W)*rank/(open-1):1;rank++}}
    const qs=openQs(mid,autoQs(u,kind));if(N>1&&qs.length)uw/=qs.length; // each unit's total weight ∝ uw, whatever its size
    for(const q of qs){const st=qState(mid,q);
      const pri=st.n===0?1:(st.d<=d?0:2+st.b+Math.random());
      const tw=st.n===0?2:(st.d<=d?4:1/(1+st.b));
      pool.push({mid,u,q,pri:pri+Math.random()*.5,key:Math.pow(Math.random(),1/(tw*uw))})}});
  if(N>1){pool.sort((a,b)=>b.key-a.key);return shuffle(pool.slice(0,n))}
  pool.sort((a,b)=>a.pri-b.pri);return shuffle(pool.slice(0,n));
}
function newSess(kind,title,items,extra){sess=Object.assign({kind,title,items,i:0,combo:0,maxCombo:0,xp:0,right:0,wrong:0,answered:false,done:false,start:S.xp,grades:[]},extra||{});levelUps=[];pendingBadges=[];go('quiz')}
function startPractice(mid,units,title,kind){const it=pickForPractice(mid,units,10,kind);if(!it.length)return toast(knownCount(mid,units)?'All known here 🎉 — reset known questions on the unit page to drill again':'No questions here');newSess('practice',title,it,{pkind:kind})}
// Review: everything due, most at-risk first (lowest predicted recall), limited by the daily cap.
function reviewPlan(){const due=dueItems(q=>q.type!=='oral');const now=today();const all=due.filter(x=>modActive(x.mid)),paused={};
  due.forEach(x=>{if(!modActive(x.mid))paused[x.mid]=(paused[x.mid]||0)+1});
  all.forEach(x=>{fsrsMigrate(x.st);x.r=retNow(x.st,now)});all.sort((a,b)=>a.r-b.r);
  const done=(S.rl[now]||[])[4]||0,cap=S.settings.cap>0?S.settings.cap:Infinity;return {all,done,cap,left:Math.max(0,cap-done),paused}}
function startReview(){const p=reviewPlan();
  if(!p.all.length||!p.left){go('reviewEmpty',{},route.name==='reviewEmpty');return}
  newSess('review','Review',shuffle(p.all.slice(0,Math.min(20,p.left))))}
function pausedNote(p){const ids=Object.keys(p.paused||{});if(!ids.length)return '';const n=ids.reduce((a,k)=>a+p.paused[k],0);
  return `<div class="card dim" style="margin-top:10px">⏸ ${n} due question${n>1?'s':''} in module${ids.length>1?'s':''} you haven't used for ${INACTIVE_DAYS}+ days are left out of Review: ${ids.map(k=>'<b>'+esc((S.modules[k]||{}).title||k)+'</b>').join(', ')}. Practice or open a lesson in a module to bring its reviews back.</div>`}
SCREENS.reviewEmpty=()=>{const p=reviewPlan();
  const capped=p.all.length&&!p.left;const days=capped?Math.ceil(p.all.length/p.cap):0;
  return `${topbar('Review')}<div class="card empty"><div class="big">${capped?'🛑':'🧘'}</div>${capped?`Today's review cap (${p.cap}) is reached.<br><b>${p.all.length}</b> still due; at this pace that's about <b>${days} day${days>1?'s':''}</b> of catch-up. The most at-risk questions come first each day.<br><span class="dim">Raise the cap in Settings if you want to do more today.</span>`:`Nothing is due right now.<br>Questions come back when the scheduler predicts your recall has dropped to ${Math.round(100*(S.settings.retention||.9))}% (set in Settings).`}</div>${pausedNote(p)}${nav('review')}`};
function startBoss(mid,u){
  let qs=openQs(mid,autoQs(u));if(qs.length<4)qs=autoQs(u);qs=shuffle(qs).sort((a,b)=>(b.difficulty||1)-(a.difficulty||1)).slice(0,12);
  newSess('boss','Boss · '+u.title,shuffle(qs).map(q=>({mid,u,q})),{hearts:3,bossKey:mid+'/'+u.id});
}
function startOral(mid,units,title,committee){
  let it=[];for(const u of units)for(const q of openQs(mid,oralQs(u)))it.push({mid,u,q});
  it=shuffle(it);if(!it.length)return toast(knownCount(mid,units)?'All known here 🎉':'No oral questions here');newSess('oral',title,it);
}
SCREENS.committeeIntro=({mid})=>{
  const mods=mid?[S.modules[mid]]:S.order.map(i=>S.modules[i]).filter(Boolean);
  const n=mods.reduce((a,m)=>a+m.units.reduce((b,u)=>b+oralQs(u).length,0),0);
  return `${topbar('Committee mode')}<div class="card"><div class="big">🎓</div><p>Five open-ended questions, the kind a committee asks. For each one:</p>
  <ol><li>Answer <b>out loud</b> as if you were at the board. A clock runs, and about 2 minutes is a good target.</li><li>Reveal the model answer and tick the key points you actually said.</li><li>Grade yourself honestly. Weak answers come back sooner.</li></ol>
  <p class="dim">Questions are weighted toward the ones you've done worst on. ${n} oral questions are available.</p></div>
  <button class="btn gold" id="go" ${n?'':'disabled'}>Face the committee</button>`;
};
function startCommittee(mid){const mods=mid?[mid]:S.order.filter(i=>S.modules[i]);
  let it=[];for(const id of mods)for(const u of S.modules[id].units)for(const q of openQs(id,oralQs(u)))it.push({mid:id,u,q});
  it=it.map(x=>({...x,w:Math.random()*(2+5-Math.min(5,qState(x.mid,x.q).b))})).sort((a,b)=>b.w-a.w).slice(0,5);
  if(!it.length)return toast('No oral questions available');newSess('committee','Committee',it,{cmid:mid})}
BIND.committeeIntro=({mid})=>{$('#go').onclick=()=>startCommittee(mid)};

/* ---------------- FSRS-5 scheduler ----------------
   Each question keeps stability fs (days until recall probability falls to 90%), difficulty fd (1–10)
   and the day of its last review lr. Grades: 1 Again (wrong), 2 Hard (hinted, partial or guessed), 3 Good.
   The next review is placed where predicted recall drops to the desired retention (Settings). */
const FW=[0.40255,1.18385,3.173,15.69105,7.1949,0.5345,1.4604,0.0046,1.54575,0.1192,1.01925,1.9395,0.11,0.29605,2.2698,0.2315,2.9898,0.51655,0.6621];
const F_DECAY=-0.5,F_FACTOR=19/81;
const clampD=d=>Math.min(10,Math.max(1,d));
const fD0=g=>clampD(FW[4]-Math.exp(FW[5]*(g-1))+1);
function fRet(t,S){return Math.pow(1+F_FACTOR*t/S,F_DECAY)}
function fInterval(stab){const r=S.settings.retention||0.9;return Math.min(3650,Math.max(1,Math.round(stab/F_FACTOR*(Math.pow(r,1/F_DECAY)-1))))}
function fsrsMigrate(st){ // old Leitner progress → FSRS state, once
  if(st.fs!=null||!st.n)return;const iv=Math.max(1,BOX_DAYS[st.b]||1);st.fs=iv;st.fd=clampD(5+4*(1-(st.c||0)/Math.max(1,st.n)));st.lr=(st.d||today())-iv}
function retNow(st,now){if(st.fs==null)return st.n?0.5:1;return fRet(Math.max(0,now-(st.lr??now)),st.fs)}
function fsrsUpdate(st,g,now){
  if(st.fs==null){st.fs=FW[g-1];st.fd=fD0(g)}
  else{const t=Math.max(0,now-(st.lr??now)),Sv=st.fs,D=st.fd,R0=fRet(t,Sv);
    if(t===0)st.fs=Sv*Math.exp(FW[17]*(g-3+FW[18]));
    else if(g===1)st.fs=Math.min(Sv,FW[11]*Math.pow(D,-FW[12])*(Math.pow(Sv+1,FW[13])-1)*Math.exp(FW[14]*(1-R0)));
    else st.fs=Sv*(1+Math.exp(FW[8])*(11-D)*Math.pow(Sv,-FW[9])*(Math.exp(FW[10]*(1-R0))-1)*(g===2?FW[15]:1)*(g===4?FW[16]:1));
    const dd=-FW[6]*(g-3);st.fd=clampD(FW[7]*fD0(4)+(1-FW[7])*(D+dd*(10-D)/9))}
  st.fs=Math.max(0.1,st.fs);st.lr=now;
  st.d=now+(g===1?1:fInterval(st.fs));
}
const LEECH_AT=5;
function logReview(kind,ok,old){const d=today();const r=S.rl[d]||(S.rl[d]=[0,0,0,0,0]);r[0]++;if(ok)r[1]++;if(old){r[2]++;if(ok)r[3]++}if(kind==='review')r[4]++}
function schedule(mid,q,quality){ // quality: 0 wrong, 1 partial/hinted/guessed, 2 right
  const k=mid+'/'+q.id;const st=S.prog[k]||{b:0,d:0,n:0,c:0,s:0};streakOf(st);fsrsMigrate(st);const now=today();
  const old=st.n>0&&st.lr!=null&&now-st.lr>=1;if(!sess||sess.kind!=='review')markActive(mid);
  st.n++;st.l=quality;
  if(quality===2)st.s++;else if(quality===0)st.s=0;
  const newly=!st.k&&st.s>=KNOWN_AT;if(newly)st.k=1;
  if(quality===0&&st.c>0){st.lp=(st.lp||0)+1}
  let leech=false;if(!st.lx&&(st.lp||0)>=LEECH_AT&&!st.k){st.lx=1;leech=true}
  if(st.lx&&st.s>=3)st.lx=0;
  if(quality===2){st.b=Math.min(MAXBOX,st.b+1);st.c++}else if(quality===1){st.b=Math.max(1,st.b)}else st.b=1;
  fsrsUpdate(st,quality===2?3:quality===1?2:1,now);
  S.prog[k]=st;logReview(sess&&sess.kind,quality===2,old);return {newly,leech};
}
function gradeXP(q,quality){const d=q.difficulty||1;const base=q.type==='numeric'?15:['multi','order','match'].includes(q.type)?12:q.type==='oral'?20:q.type==='card'?8:10;
  return quality===2?base*d:quality===1?Math.round(base*d*.4):0}

SCREENS.quiz=()=>{
  if(!sess)return SCREENS.home();
  if(sess.done)return summaryHTML();
  const it=sess.items[sess.i];if(it.q.vars&&it.q.expr&&!it.inst){it.inst=true;try{it.q=instQ(it.q)}catch(e){}}const q=it.q;const pct=Math.round(100*sess.i/sess.items.length);
  const head=`<div class="qhead"><button class="qx" data-a="back">✕</button><div class="bar"><i style="width:${pct}%"></i></div>
    ${sess.kind==='boss'?`<span class="hearts">${'❤'.repeat(sess.hearts)}${'♡'.repeat(3-sess.hearts)}</span>`:''}<span class="combo">${sess.combo>=2?'🔥'+sess.combo:''}</span><button class="qx" id="padBtn" title="Scratchpad">✏️</button></div>`;
  const meta=`<div class="qmeta"><span class="pill">${esc(it.u.icon||'')} ${esc(it.u.title)}</span><span class="pill">${'◆'.repeat(q.difficulty||1)}</span>${q.tags?q.tags.map(t=>`<span class="pill">${esc(t)}</span>`).join(''):''}</div>`;
  let body='';
  if(q.type==='diagram'){const D=diagOf(q.diagram);
    if(!it.dch){const others=shuffle(D.boxes.map((b,i)=>i).filter(i=>i!==q.ask&&D.boxes[i].label!==D.boxes[q.ask].label)).slice(0,3);it.dch=shuffle([q.ask,...others])}
    const chs=it.dch.map(ci=>`<button class="choice" data-c="${ci}">${mdi(D.boxes[ci].label)}</button>`).join('');
    body=diagHTML(D,{mask:true,ask:q.ask})+(S.settings.think&&!it.shown?`<button class="btn" id="showCh">🤔 I have an answer in mind · show choices</button><div class="dim center" style="margin-top:6px">Name the hidden block first.</div><div id="chWrap" hidden>${chs}</div>`:chs)}
  else if(q.type==='mcq'){if(!it.order)it.order=q.noShuffle?q.choices.map((_,i)=>i):shuffle(q.choices.map((_,i)=>i));
    const chs=it.order.map(ci=>`<button class="choice" data-c="${ci}">${mdi(q.choices[ci])}</button>`).join('');
    body=S.settings.think&&!it.shown?`<button class="btn" id="showCh">🤔 I have an answer in mind · show choices</button><div class="dim center" style="margin-top:6px">Think of the answer first; recalling beats recognizing.</div><div id="chWrap" hidden>${chs}</div>`:chs}
  else if(q.type==='multi'){if(!it.order)it.order=q.noShuffle?q.choices.map((_,i)=>i):shuffle(q.choices.map((_,i)=>i));
    body=`<div class="dim" style="margin:0 2px 6px">Select all that apply${q.answers.length?'':' (possibly none)'}.</div>`+it.order.map(ci=>`<button class="choice mch" data-c="${ci}"><span class="tick">☐</span> ${mdi(q.choices[ci])}</button>`).join('')+`<button class="btn pri" id="sub">Check</button>`}
  else if(q.type==='order'){if(!it.order){let o;do{o=shuffle(q.items.map((_,i)=>i))}while(q.items.length>2&&o.every((v,i)=>v===i));it.order=o}it.picked=it.picked||[];
    body=`<div class="dim" style="margin:0 2px 6px">${mdi(q.orderHint||'Tap the items in the correct order.')}</div><div id="ordAns" class="ordans"></div><div id="ordPool"></div><div class="grid2"><button class="btn" id="ordUndo">↶ Undo</button><button class="btn pri" id="sub" disabled>Check</button></div>`}
  else if(q.type==='match'){if(!it.rights)it.rights=shuffle(q.pairs.map((_,i)=>i));
    body=`<div class="dim" style="margin:0 2px 6px">Match each item on the left.</div>`+q.pairs.map((pr,i)=>`<div class="mrow"><div class="ml">${mdi(pr[0])}</div><select class="inp msel" data-i="${i}"><option value="">—</option>${it.rights.map(r=>`<option value="${r}">${esc(String(q.pairs[r][1]).replace(/\$/g,''))}</option>`).join('')}</select></div>`).join('')+`<button class="btn pri" id="sub">Check</button>`}
  else if(q.type==='tf')body=`<div class="grid2"><button class="choice" data-c="1" style="text-align:center">True</button><button class="choice" data-c="0" style="text-align:center">False</button></div>`;
  else if(q.type==='numeric')body=`<div class="row"><input class="num" id="ans" inputmode="decimal" autocomplete="off" placeholder="Your answer">${q.unit?`<div style="flex:0 0 auto;font-weight:700" class="muted">${mdi(q.unit)}</div>`:''}</div>
    <div class="keys"><button class="btn sm" data-ins="e">×10ⁿ (e)</button><button class="btn sm" data-ins="-">−</button><button class="btn sm" id="abc">ABC</button><button class="btn sm" id="calc">🧮 Calc</button></div>
    <div class="dim" style="margin:6px 2px">Type 1.94e6 for 1.94×10⁶ · tolerance ±${fmtTol(q)}</div><button class="btn pri" id="sub">Check</button>`;
  else if(q.type==='card')body=`<div class="dim center">Think of your answer, then flip the card.</div><div style="height:10px"></div><button class="btn pri" id="flip">🔄 Show answer</button>`;
  else if(q.type==='oral')body=`<div class="timer" id="clk">0:00</div><div class="dim center">${q.problem?'Work it on paper, then reveal the full solution.':'Answer out loud, then reveal.'}</div><div style="height:10px"></div><button class="btn pri" id="rev">${q.problem?'Reveal worked solution':'Reveal model answer'}</button>`;
  const hint=q.hint?`<div id="hintArea">${it.hinted?`<div class="hint">${md('💡 '+q.hint)}</div>`:`<button class="btn sm ghost" id="hintBtn" style="margin-top:4px">💡 Show hint <span class="dim">(half XP, counts as Hard)</span></button>`}</div>`:'';
  const qs=rp().symkey?symbolsFor(q.prompt+' '+(q.choices||[]).join(' '),S.modules[it.mid],q.symbols):[];
  const qsym=qs.length?`<details class="mdx symbox qsym"><summary>🔤 Symbols (${qs.length})</summary>${symTable(qs)}</details>`:'';
  return `${head}<div class="qcard" id="qc">${meta}<div class="prompt">${md(q.prompt)}</div>${qsym}${hint}</div><div id="ansArea">${body}</div><div id="fbArea"></div>`;
};
function fmtTol(q){const t=q.tol!=null?q.tol:0.02;return q.atol!=null?q.atol+' abs':(+(t*100).toPrecision(2))+'%'}
function parseNum(s){s=String(s).trim().replace(/\s/g,'').replace(/,/g,'').replace(/[−–]/g,'-').replace(/[×x\*]10\^?\(?(-?\d+)\)?/i,'e$1').replace(/\^/,'');
  if(!/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(s))return NaN;return parseFloat(s)}
function fmtNum(x){if(x===0)return '0';const a=Math.abs(x);if(a>=1e5||a<1e-3){const e=Math.floor(Math.log10(a));const m=x/Math.pow(10,e);return `${+m.toFixed(3)}\\times10^{${e}}`}return String(+x.toPrecision(4))}

BIND.quiz=()=>{
  if(!sess)return;
  if(sess.done){bindSummary();return}
  const it=sess.items[sess.i],q=it.q;
  const pb=$('#padBtn');if(pb)pb.onclick=()=>openPad(it);
  const hb=$('#hintBtn');if(hb)hb.onclick=()=>{if(sess.answered)return;it.hinted=true;sess.hints=(sess.hints||0)+1;$('#hintArea').innerHTML=`<div class="hint">${md('💡 '+q.hint)}</div>`;sfx('tick')};
  const sc=$('#showCh');if(sc)sc.onclick=()=>{it.shown=true;sc.nextElementSibling.remove();sc.remove();$('#chWrap').hidden=false;sfx('tick')};
  if(q.type==='diagram'){const D=diagOf(q.diagram);
    document.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{if(sess.answered)return;const c=+b.dataset.c,ok=c===q.ask;
      document.querySelectorAll('.choice').forEach(x=>{const xc=+x.dataset.c;if(xc===q.ask)x.classList.add('right');else if(x===b)x.classList.add('wrong');else x.classList.add('dimc')});
      document.querySelectorAll('.dov g').forEach((g,i)=>setTimeout(()=>g.classList.add('off'),g.classList.contains('tgt')?0:120+60*i));
      finish(ok?2:0,ok?'':'**Answer:** '+D.boxes[q.ask].label)});
  }
  if(q.type==='mcq'||q.type==='tf'){
    document.querySelectorAll('.choice').forEach(b=>b.onclick=()=>{
      if(sess.answered)return;const c=+b.dataset.c;const ok=q.type==='mcq'?c===q.answer:(c===1)===q.answer;
      document.querySelectorAll('.choice').forEach(x=>{const xc=+x.dataset.c;const right=q.type==='mcq'?xc===q.answer:(xc===1)===q.answer;
        if(right)x.classList.add('right');else if(x===b)x.classList.add('wrong');else x.classList.add('dimc')});
      finish(ok?2:0,ok?'':(q.type==='mcq'?'**Answer:** '+q.choices[q.answer]:'The statement is **'+(q.answer?'true':'false')+'**.'));
    });
  }else if(q.type==='numeric'){
    const inp=$('#ans');setTimeout(()=>inp.focus(),50);
    const sub=()=>{if(sess.answered)return;const v=parseNum(inp.value);if(isNaN(v)){$('#qc').classList.add('shake');setTimeout(()=>$('#qc').classList.remove('shake'),400);return}
      const t=q.tol!=null?q.tol:0.02;const ok=q.atol!=null?Math.abs(v-q.answer)<=q.atol:Math.abs(v-q.answer)<=Math.abs(q.answer)*t+1e-300;
      inp.disabled=true;inp.style.borderColor=ok?'var(--ok)':'var(--bad)';$('#sub').remove();
      finish(ok?2:0,`Expected $${fmtNum(q.answer)}$${q.unit?' '+q.unit:''}`+(ok?'':`, you gave $${fmtNum(v)}$`));};
    $('#sub').onclick=sub;inp.onkeydown=e=>{if(e.key==='Enter')sub()};
    const keep=b=>{b.addEventListener('pointerdown',e=>e.preventDefault());b.addEventListener('mousedown',e=>e.preventDefault())};
    document.querySelectorAll('[data-ins]').forEach(b=>{keep(b);b.onclick=()=>{if(inp.disabled)return;
      const t=b.dataset.ins,a=inp.selectionStart??inp.value.length,z=inp.selectionEnd??a;inp.value=inp.value.slice(0,a)+t+inp.value.slice(z);
      try{inp.setSelectionRange(a+t.length,a+t.length)}catch(_){}inp.focus()}});
    const abc=$('#abc');keep(abc);
    abc.onclick=()=>{const txt=inp.inputMode!=='text';inp.inputMode=txt?'text':'decimal';abc.textContent=txt?'123':'ABC';inp.blur();setTimeout(()=>inp.focus(),80)};
    $('#calc').onclick=()=>{inp.blur();openCalc(v=>{if(!inp.disabled){inp.value=v}})};
  }else if(q.type==='multi'){
    document.querySelectorAll('.mch').forEach(b=>b.onclick=()=>{if(sess.answered)return;b.classList.toggle('sel');b.querySelector('.tick').textContent=b.classList.contains('sel')?'☑':'☐';sfx('tick')});
    $('#sub').onclick=()=>{if(sess.answered)return;const sel=new Set([...document.querySelectorAll('.mch.sel')].map(b=>+b.dataset.c)),ans=new Set(q.answers);
      let right=0,wrong=0;document.querySelectorAll('.mch').forEach(b=>{const c=+b.dataset.c,should=ans.has(c),did=sel.has(c);if(should===did)right++;else wrong++;
        b.classList.add(should?'right':did?'wrong':'dimc')});$('#sub').remove();
      const n=q.choices.length,ok=wrong===0;const quality=ok?2:(wrong===1&&n>=4)?1:0;
      finish(quality,ok?'':`**Correct set:** ${q.answers.length?q.answers.map(i=>q.choices[i]).join('; '):'none of them'}`)}
  }else if(q.type==='order'){
    const draw=()=>{$('#ordAns').innerHTML=it.picked.length?it.picked.map((k,n)=>`<div class="ordi">${n+1}. ${mdi(q.items[k])}</div>`).join(''):'<div class="dim center">Your order appears here</div>';
      $('#ordPool').innerHTML=it.order.filter(k=>!it.picked.includes(k)).map(k=>`<button class="choice" data-o="${k}">${mdi(q.items[k])}</button>`).join('');
      document.querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{if(sess.answered)return;it.picked.push(+b.dataset.o);sfx('tick');draw()});$('#sub').disabled=it.picked.length!==q.items.length};
    draw();$('#ordUndo').onclick=()=>{if(sess.answered)return;it.picked.pop();draw()};
    $('#sub').onclick=()=>{if(sess.answered)return;const pk=it.picked;let pos=0;pk.forEach((k,i)=>{if(k===i)pos++});
      let inv=0;for(let i=0;i<pk.length;i++)for(let j=i+1;j<pk.length;j++)if(pk[i]>pk[j])inv++;
      document.querySelectorAll('.ordi').forEach((d,i)=>d.classList.add(pk[i]===i?'right':'wrong'));$('#sub').remove();$('#ordUndo').remove();
      finish(inv===0?2:inv===1?1:0,inv===0?'':'**Correct order:**\n'+q.items.map((x,i)=>`${i+1}. ${x}`).join('\n'))}
  }else if(q.type==='match'){
    $('#sub').onclick=()=>{if(sess.answered)return;const sels=[...document.querySelectorAll('.msel')];if(sels.some(x=>x.value==='')){$('#qc').classList.add('shake');setTimeout(()=>$('#qc').classList.remove('shake'),400);return}
      let ok=0;sels.forEach(x=>{const i=+x.dataset.i,good=+x.value===i;if(good)ok++;x.disabled=true;x.style.borderColor=good?'var(--ok)':'var(--bad)'});$('#sub').remove();
      const n=q.pairs.length;finish(ok===n?2:ok>=Math.ceil(n/2)?1:0,ok===n?'':'**Correct matches:**\n'+q.pairs.map(p=>`- ${p[0]} → ${p[1]}`).join('\n'))}
  }else if(q.type==='card'){
    $('#flip').onclick=()=>{
      $('#ansArea').innerHTML=`<div class="sol"><div class="solh">📝 Answer</div><div class="lesson">${md(q.answer)}</div>${q.fix?`<div class="fixn">⚠️ <b>Corrected from the source:</b> ${mdi(q.fix)}</div>`:''}</div>
      <div class="row" style="gap:8px;margin-top:8px"><button class="btn sm" style="background:#ff5c7a33" data-g="0">😬 Didn't know</button><button class="btn sm" style="background:#ffb54733" data-g="1">🤔 Shaky</button><button class="btn sm" style="background:#36d39933" data-g="2">😎 Knew it</button></div>`;
      document.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{document.querySelectorAll('[data-g]').forEach(x=>x.disabled=true);finish(+b.dataset.g,'',true)});
    };
  }else if(q.type==='oral'){
    const t0=Date.now();const clk=$('#clk');timers.push(setInterval(()=>{const s=Math.floor((Date.now()-t0)/1000);clk.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');
      if(s===(q.problem?1200:120)){clk.style.color='var(--warn)';sfx('tick')}},500));
    $('#rev').onclick=()=>{stopTimers();const kps=q.keypoints||[];
      $('#ansArea').innerHTML=`<div class="fb neu"><h3 style="color:var(--ac)">${q.problem?'Worked solution':'Model answer'}</h3><div class="lesson">${md(q.model||'')}</div>
      ${kps.length?`<h3 style="color:var(--ac);margin-top:12px">${q.problem?'Final answers (tick what you got)':'Key points (tick what you said)'}</h3>`+kps.map((k,i)=>`<label class="kp"><input type="checkbox" data-k="${i}"><span>${mdi(k)}</span></label>`).join(''):''}
      ${q.followups&&q.followups.length?`<div class="follow"><b>Likely follow-up${q.followups.length>1?'s':''}:</b><ul>${q.followups.map(f=>`<li>${mdi(f)}</li>`).join('')}</ul></div>`:''}</div>
      <div class="dim center" id="sug"></div><div class="row" style="gap:8px;margin-top:8px"><button class="btn sm" style="background:#ff5c7a33" data-g="0">😬 Missed</button><button class="btn sm" style="background:#ffb54733" data-g="1">🤔 Partial</button><button class="btn sm" style="background:#36d39933" data-g="2">😎 Nailed</button></div>`;
      const upd=()=>{if(!kps.length)return;const n=document.querySelectorAll('.kp input:checked').length;const r=n/kps.length;$('#sug').textContent=`${n}/${kps.length} points → suggested: ${r>=.8?'Nailed':r>=.4?'Partial':'Missed'}`};
      document.querySelectorAll('.kp input').forEach(c=>c.onchange=upd);upd();
      document.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{const g=+b.dataset.g;sess.grades.push(g);
        document.querySelectorAll('[data-g]').forEach(x=>x.disabled=true);finish(g,'',true)});
    };
  }
};
function finish(quality,detail,oral){
  sess.answered=true;const it=sess.items[sess.i],q=it.q;
  const pk=it.mid+'/'+q.id;it.snap=S.prog[pk]?JSON.parse(JSON.stringify(S.prog[pk])):null;it.rlSnap=JSON.parse(JSON.stringify(S.rl[today()]||null));it.q0=quality;
  const sr=schedule(it.mid,q,it.hinted&&quality===2?1:quality);S.stats.answered++;if(sr.newly)setTimeout(()=>toast('✓ Known — '+KNOWN_AT+' right in a row, it won\'t be asked again'),400);if(sr.leech)setTimeout(()=>toast('🩹 Flagged as a problem question — see Stats → Problem questions'),sr.newly?2600:400);const hb=$('#hintBtn');if(hb)hb.remove();
  if(quality===2&&kindOf(q)==='math'&&q.type!=='oral'){S.stats.math=(S.stats.math||0)+1;if(S.stats.math>=10)award('math10')}
  let gained=0;
  if(quality===2){sess.combo++;sess.right++;S.stats.correct++;award('first');if(S.stats.correct>=100)award('c100');if(S.stats.correct>=500)award('c500')}
  else{if(quality===0){sess.combo=0;sess.wrong++;if(sess.kind==='boss')sess.hearts--}}
  sess.maxCombo=Math.max(sess.maxCombo,sess.combo);S.stats.bestCombo=Math.max(S.stats.bestCombo,sess.combo);
  if(sess.combo>=10)award('combo10');if(sess.combo>=25)award('combo25');
  const mult=1+0.1*Math.min(sess.combo,10);gained=Math.round(gradeXP(q,quality)*(quality===2?mult:1)*(it.hinted?.5:1));
  if(gained){sess.xp+=gained;addXP(gained);floatText('+'+gained+' XP')}
  save();
  if(quality===2){sfx('ok');buzz(15)}else if(quality===0){sfx('bad');buzz(120);const c=$('#qc');c&&c.classList.add('shake')}
  const head=quality===2?(sess.combo>=3?`Correct! 🔥 ${sess.combo} combo`:'Correct!'):quality===1?'Partial credit':'Not quite';
  const cls=quality===2?'ok':quality===1?'neu':'bad';
  const last=sess.i+1>=sess.items.length||(sess.kind==='boss'&&sess.hearts<=0);
  const sol=q.solution||q.explain;
  const fb=oral?`<div class="fb ${cls}"><h3>${head}</h3></div>`:`<div class="fb ${cls}"><h3>${head}</h3>${detail?`<div>${md(detail)}</div>`:''}</div>${sol?`<div class="sol"><div class="solh">📝 Solution</div><div class="lesson">${md(sol)}</div></div>`:''}`;
  const canGuess=quality===2&&!oral&&!it.hinted&&q.type!=='card';
  $('#fbArea').innerHTML=fb+(canGuess?`<button class="btn sm ghost" id="guess" style="margin-bottom:8px">🎲 I guessed · don't count it as known</button>`:'')+`<button class="btn pri" id="cont">${last?'Finish':'Continue'}</button>`;
  $('#fbArea').querySelectorAll('.widget[data-w]').forEach(mountWidget);
  const gb=$('#guess');if(gb)gb.onclick=()=>{const pk=it.mid+'/'+q.id;if(it.snap)S.prog[pk]=it.snap;else delete S.prog[pk];if(it.rlSnap)S.rl[today()]=it.rlSnap;else delete S.rl[today()];
    schedule(it.mid,q,1);it.guessed=true;save();gb.outerHTML='<div class="dim center" style="margin-bottom:8px">🎲 Marked as a guess: graded shaky, comes back sooner, doesn\'t count toward known.</div>';sfx('tick')};
  const qh=$('.qhead');if(qh){qh.querySelector('.combo').textContent=sess.combo>=2?'🔥'+sess.combo:'';const h=qh.querySelector('.hearts');if(h)h.textContent='❤'.repeat(Math.max(0,sess.hearts))+'♡'.repeat(3-Math.max(0,sess.hearts))}
  $('#cont').onclick=()=>{sess.i++;sess.answered=false;if(last)endSess();render();scrollTo(0,0)};
  setTimeout(()=>$('#cont')&&$('#cont').scrollIntoView({behavior:'smooth',block:'nearest'}),60);
}
function endSess(){
  sess.done=true;const n=sess.items.length;
  if(sess.kind==='boss'){sess.won=sess.hearts>0&&sess.right>=Math.ceil(.75*Math.min(sess.i,n));
    if(sess.won){if(!S.crowns[sess.bossKey]){S.crowns[sess.bossKey]=Date.now();S.stats.bosses++}addXP(150);sess.xp+=150;award('boss');if(S.stats.bosses>=5)award('boss5')}}
  if(sess.kind==='practice'&&sess.right===n&&n>=5){award('perfect');S.stats.perfect++;if(n>=10&&!sess.hints)award('nohint')}
  if(sess.kind==='committee'){S.stats.committee++;award('committee');const bonus=50+25*sess.grades.filter(g=>g===2).length;addXP(bonus);sess.xp+=bonus;
    if(sess.grades.length>=3&&sess.grades.every(g=>g===2))award('ace')}
  for(const mid of S.order){const m=S.modules[mid];if(m)for(const u of m.units)if(stars(unitMastery(mid,u))===3)award('master')}
  save();
}
function summaryHTML(){
  const n=sess.i,acc=n?Math.round(100*sess.right/n):0;
  let title=sess.kind==='boss'?(sess.won?'👑 Boss defeated!':'💀 The boss won this time'):sess.kind==='committee'?'🎓 Committee adjourned':acc===100?'💯 Flawless':'Session complete';
  const lv=levelUps.length?`<div class="card center" style="border-color:var(--gold)"><div class="big">🆙</div><b>Level ${levelUps[levelUps.length-1]}: ${titleOf(levelUps[levelUps.length-1])}</b></div>`:'';
  const bd=pendingBadges.length?`<div class="card"><b>New badges</b><div class="badges" style="margin-top:8px">${pendingBadges.map(b=>`<div class="badge on"><div class="e">${b[1]}</div><b>${b[2]}</b><span>${b[3]}</span></div>`).join('')}</div></div>`:'';
  const g=sess.grades;const com=sess.kind==='committee'||sess.kind==='oral'?`😎 ${g.filter(x=>x===2).length} nailed · 🤔 ${g.filter(x=>x===1).length} partial · 😬 ${g.filter(x=>x===0).length} missed`:'';
  return `<h1 class="center" style="margin-top:30px">${title}</h1><div class="big">+${sess.xp} XP</div>
  ${com?`<div class="card center" style="font-size:1.3rem">${com}</div>`:`<div class="grid2"><div class="card center"><div class="dim">Accuracy</div><b style="font-size:1.4rem">${acc}%</b></div><div class="card center"><div class="dim">Best combo</div><b style="font-size:1.4rem">🔥 ${sess.maxCombo}</b></div></div>`}${lv}${bd}<button class="btn pri" id="again">${sess.kind==='boss'&&!sess.won?'Try again':'Go again'}</button><div style="height:8px"></div><button class="btn" id="home">Done</button>`;
}
function bindSummary(){
  if(!sess.celebrated){sess.celebrated=true;if((sess.kind==='boss'&&sess.won)||levelUps.length||sess.right===sess.i&&sess.i>=5||sess.kind==='committee')confetti()}
  $('#home').onclick=()=>{const k=sess.kind;sess=null;hist.length?back():go('home',{},true)};
  $('#again').onclick=()=>{const s=sess;const mid=s.items[0].mid;const units=[...new Set(s.items.map(x=>x.u))];
    if(s.kind==='boss')startBoss(mid,units[0]);else if(s.kind==='review')startReview();else if(s.kind==='committee')startCommittee(s.cmid)
    else if(s.kind==='oral')startOral(mid,units,s.title,false);else startPractice(mid,units,s.title,s.pkind)};
}


/* ---------------- calculator ---------------- */
let arranging=false;let calcAns=null,calcExpr='',calcDeg=(()=>{try{return localStorage.getItem('fringe.calcDeg')!=='0'}catch(e){return true}})();
const CONSTS=[['c',299792458,'speed of light','m/s'],['h',6.62607015e-34,'Planck','J·s'],['ħ',1.054571817e-34,'reduced Planck','J·s'],['q',1.602176634e-19,'elementary charge','C'],['mₑ',9.1093837015e-31,'electron mass','kg'],
  ['ε₀',8.8541878128e-12,'vacuum permittivity','F/m'],['μ₀',1.25663706212e-6,'vacuum permeability','H/m'],['k_B',1.380649e-23,'Boltzmann','J/K'],['N_A',6.02214076e23,'Avogadro','1/mol'],['amu',1.66053906660e-27,'atomic mass unit','kg']];
const CFUN=['asin(','acos(','atan(','sin(','cos(','tan(','exp(','log(','ln(','√('];
const CTOK=[...CFUN,'Ans','amu','k_B','N_A','mₑ','ε₀','μ₀','ħ','π','c','h','q'];
function calcEval(src){
  let i=0;const s=src.replace(/\s/g,'');
  const eat=c=>{if(s.startsWith(c,i)){i+=c.length;return true}return false};
  const toR=x=>calcDeg?x*Math.PI/180:x,frR=x=>calcDeg?x*180/Math.PI:x;
  const startsVal=()=>i<s.length&&(/[0-9.(π√]/.test(s[i])||CTOK.some(t=>s.startsWith(t,i)));
  function expr(){let v=term();for(;;){if(eat('+'))v+=term();else if(eat('-')||eat('−'))v-=term();else return v}}
  function term(){let v=unary();for(;;){if(eat('×')||eat('*'))v*=unary();else if(eat('÷')||eat('/'))v/=unary();else if(startsVal())v*=power();else return v}}
  function unary(){if(eat('-')||eat('−'))return -unary();if(eat('+'))return unary();return power()}
  function power(){const b=primary();if(eat('^'))return Math.pow(b,unary());return b}
  function group(){const v=expr();eat(')');return v}
  function primary(){
    const m=s.slice(i).match(/^(\d+\.?\d*|\.\d+)(E[+\-−]?\d+)?/);
    if(m){i+=m[0].length;return parseFloat(m[0].replace('−','-').replace('E','e'))}
    if(eat('asin('))return frR(Math.asin(group()));
    if(eat('acos('))return frR(Math.acos(group()));
    if(eat('atan('))return frR(Math.atan(group()));
    if(eat('sin('))return Math.sin(toR(group()));
    if(eat('cos('))return Math.cos(toR(group()));
    if(eat('tan('))return Math.tan(toR(group()));
    if(eat('exp('))return Math.exp(group());
    if(eat('√('))return Math.sqrt(group());
    if(eat('log('))return Math.log10(group());
    if(eat('ln('))return Math.log(group());
    if(eat('π'))return Math.PI;
    if(eat('Ans'))return calcAns??0;
    for(const [k,v] of [...CONSTS].sort((x,y)=>y[0].length-x[0].length))if(eat(k))return v;
    if(eat('('))return group();
    throw Error('syntax');
  }
  const v=expr();if(i<s.length)throw Error('syntax');return v;
}
function calcFmt(x){if(!isFinite(x))return 'Error';const a=Math.abs(x);
  if(x!==0&&(a>=1e9||a<1e-4)){const e=Math.floor(Math.log10(a));let m=+(x/Math.pow(10,e)).toPrecision(9);return m+'E'+e}
  return String(+x.toPrecision(10))}
function openCalc(use){
  const o=document.createElement('div');o.className='calcwrap';
  const FN=[['sin(','cos(','tan(','ln(','exp('],['asin(','acos(','atan(','^2','10^(']];
  const LBL={'sin(':'sin','cos(':'cos','tan(':'tan','ln(':'ln','exp(':'eˣ','asin(':'sin⁻¹','acos(':'cos⁻¹','atan(':'tan⁻¹','^2':'x²','10^(':'10ˣ','√(':'√','log(':'log'};
  const K=[['C','⌫','(',')','÷'],['7','8','9','×','√('],['4','5','6','−','^'],['1','2','3','+','log('],['±','0','.','EE','π']];
  const key=k=>`<button class="ck${/^[0-9.]$/.test(k)?' n':/^[÷×−+^]$/.test(k)?' op':''}" data-k="${k}">${LBL[k]||k}</button>`;
  const ckey=c=>`<button class="ck cst" data-k="${c[0]}" title="${c[2]} = ${c[1]} ${c[3]}"><b>${c[0]}</b><small>${c[1].toExponential(3).replace('e+','E').replace('e','E')}</small></button>`;
  o.innerHTML=`<div class="calc"><div class="cdisp"><div class="ctop"><button class="cmode" id="cdeg"></button><span class="ctabs"><button class="ctab on" data-t="fn">f(x)</button><button class="ctab" data-t="cst">Const</button><button class="ctab" data-t="hist">History</button></span></div><div class="cexpr" id="cx"></div><div class="cres" id="cr"></div></div>
    <div class="cgrid cpanel" data-p="fn">${FN.flat().map(key).join('')}</div>
    <div class="cgrid cpanel" data-p="cst" hidden>${CONSTS.map(ckey).join('')}</div>
    <div class="cpanel chist" data-p="hist" hidden></div>
    <div class="cgrid" style="margin-top:6px">${K.flat().map(key).join('')}</div>
    <div class="cgrid" style="grid-template-columns:1fr 1fr 2fr;margin-top:6px"><button class="ck" data-k="close">Close</button><button class="ck" data-k="Ans">Ans</button><button class="ck op" data-k="=">=</button></div>
    <button class="btn pri" id="cuse" style="margin-top:8px">Use result as answer</button></div>`;
  document.body.appendChild(o);
  let done=false;const cx=o.querySelector('#cx'),cr=o.querySelector('#cr'),cdeg=o.querySelector('#cdeg');
  const showMode=()=>{cdeg.textContent=calcDeg?'DEG':'RAD'};showMode();
  cdeg.onclick=e=>{e.stopPropagation();calcDeg=!calcDeg;try{localStorage.setItem('fringe.calcDeg',calcDeg?'1':'0')}catch(_){}showMode();show();sfx('tick')};
  o.querySelectorAll('.ctab').forEach(t=>t.onclick=e=>{e.stopPropagation();o.querySelectorAll('.ctab').forEach(x=>x.classList.toggle('on',x===t));o.querySelectorAll('.cpanel').forEach(p=>p.hidden=p.dataset.p!==t.dataset.t);sfx('tick')});
  const show=()=>{cx.textContent=calcExpr||'0';let r='';try{if(calcExpr)r='= '+calcFmt(calcEval(calcExpr))}catch(e){r=''}cr.textContent=r};
  const toggleSign=()=>{let m=calcExpr.match(/E([−-]?)(\d*)$/);if(m){calcExpr=calcExpr.slice(0,calcExpr.length-m[0].length)+'E'+(m[1]?'':'−')+m[2];return}
    m=calcExpr.match(/(\d+\.?\d*|\.\d+)(E[−-]?\d+)?$/);if(!m){calcExpr+='−';return}
    const st=calcExpr.length-m[0].length,pre=calcExpr.slice(0,st);
    if(/(^|[(×÷+−^])−$/.test(pre))calcExpr=pre.slice(0,-1)+m[0];else calcExpr=pre+'−'+m[0]};
  const isVal=k=>/^[0-9.(]$/.test(k)||k==='10^('||CTOK.includes(k);
  const hp=o.querySelector('.chist');
  const renderHist=()=>{const H=S.calcHist||[];hp.innerHTML=H.length?H.map((h,i)=>`<div class="hrowc"><button class="hx" data-he="${i}" title="Load this expression">${esc(h.e)}</button><button class="hv" data-hv="${i}" title="Insert this result">= ${esc(h.r)}</button></div>`).join('')+`<button class="btn sm ghost" data-hclr="1" style="margin-top:6px">Clear history</button>`:'<div class="dim center" style="padding:14px">Results you calculate (with = or "Use result") appear here. Tap a result to insert it, or an expression to load it.</div>'};
  const pushHist=(e,v)=>{const r=calcFmt(v);const H=S.calcHist||(S.calcHist=[]);if(H[0]&&H[0].e===e&&H[0].r===r)return;H.unshift({e,r});if(H.length>30)H.length=30;save();renderHist()};
  renderHist();
  o.addEventListener('click',e=>{
    const hv=e.target.closest('[data-hv]'),he=e.target.closest('[data-he]'),hc=e.target.closest('[data-hclr]');
    if(hv||he||hc){e.stopPropagation();if(hc){S.calcHist=[];save();renderHist();return}const h=S.calcHist[+(hv||he).dataset[hv?'hv':'he']];
      if(he){calcExpr=h.e;done=false}else{if(done||!calcExpr)calcExpr='';else if(/[0-9.)πcqhₑ₀]$|[A-Za-z]$/.test(calcExpr))calcExpr+='×';calcExpr+=h.r;done=false}show();sfx('tick');return}
    const b=e.target.closest('[data-k]');if(e.target===o){o.remove();return}if(!b)return;const k=b.dataset.k;
    if(done&&isVal(k)){calcExpr='';}done=false;
    if(k==='close'){o.remove();return}
    if(k==='C')calcExpr='';
    else if(k==='⌫'){const t=CTOK.find(t=>calcExpr.endsWith(t))||(calcExpr.endsWith('10^(')?'10^(':null);calcExpr=t?calcExpr.slice(0,-t.length):calcExpr.slice(0,-1)}
    else if(k==='±')toggleSign();
    else if(k==='EE'){if(!/\d$/.test(calcExpr))calcExpr+='1';if(!/E[−-]?\d*$/.test(calcExpr))calcExpr+='E'}
    else if(k==='='){try{const v=calcEval(calcExpr);calcAns=v;pushHist(calcExpr,v);calcExpr=calcFmt(v);done=true}catch(err){cr.textContent='Syntax error';return}}
    else{if(k==='10^('&&/[0-9.]$/.test(calcExpr))calcExpr+='×';calcExpr+=k}
    show();sfx('tick')});
  o.querySelector('#cuse').onclick=()=>{try{const v=calcEval(calcExpr);calcAns=v;if(!done)pushHist(calcExpr,v);use(calcFmt(v).replace('E','e'));o.remove()}catch(e){cr.textContent='Syntax error'}};
  show();
}

/* ---------------- scratchpad ---------------- */
// A finger/pen drawing pad over the question. Strokes are kept with the question for this session.
function openPad(it){
  const o=document.createElement('div');o.className='padwrap';
  o.innerHTML=`<div class="padbar"><button data-p="pen" class="on">✒️</button><button data-p="red">🔴</button><button data-p="blue">🔵</button><button data-p="erase">🧽</button><button data-p="undo">↶</button><button data-p="clear">🗑</button><button data-p="peek">👁</button><button data-p="close">✕</button></div><canvas></canvas>`;
  document.body.appendChild(o);const cv=o.querySelector('canvas'),g=cv.getContext('2d');it.strokes=it.strokes||[];
  let tool={c:'#e8ecff',w:2.2,er:false};const dpr=window.devicePixelRatio||1;
  const size=()=>{const r=cv.getBoundingClientRect();cv.width=r.width*dpr;cv.height=r.height*dpr;g.setTransform(dpr,0,0,dpr,0,0);redraw()};
  const line=st=>{g.globalCompositeOperation=st.er?'destination-out':'source-over';g.strokeStyle=st.c;g.lineWidth=st.er?22:st.w;g.lineCap='round';g.lineJoin='round';g.beginPath();st.p.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));if(st.p.length===1)g.lineTo(st.p[0][0]+.1,st.p[0][1]);g.stroke();g.globalCompositeOperation='source-over'};
  const redraw=()=>{g.clearRect(0,0,cv.width,cv.height);it.strokes.forEach(line)};
  let cur=null;const pt=e=>{const r=cv.getBoundingClientRect();return [e.clientX-r.left,e.clientY-r.top]};
  cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);cur={c:tool.c,w:e.pointerType==='pen'?1.6+2*(e.pressure||.5):tool.w,er:tool.er,p:[pt(e)]};it.strokes.push(cur);line(cur)};
  cv.onpointermove=e=>{if(!cur)return;cur.p.push(pt(e));const n=cur.p.length;g.globalCompositeOperation=cur.er?'destination-out':'source-over';g.strokeStyle=cur.c;g.lineWidth=cur.er?22:cur.w;g.lineCap='round';g.beginPath();g.moveTo(...cur.p[n-2]);g.lineTo(...cur.p[n-1]);g.stroke();g.globalCompositeOperation='source-over'};
  cv.onpointerup=cv.onpointercancel=()=>{cur=null};
  o.querySelector('.padbar').onclick=e=>{const b=e.target.closest('[data-p]');if(!b)return;const k=b.dataset.p;
    if(['pen','red','blue','erase'].includes(k)){o.querySelectorAll('[data-p]').forEach(x=>x.classList.toggle('on',x===b));tool={c:k==='red'?'#ff5c7a':k==='blue'?'#3fd0ff':'#e8ecff',w:2.2,er:k==='erase'}}
    else if(k==='undo'){it.strokes.pop();redraw()}else if(k==='clear'){it.strokes.length=0;redraw()}
    else if(k==='peek'){o.classList.toggle('peek');b.classList.toggle('on')}else if(k==='close'){window.removeEventListener('resize',size);o.remove()}};
  window.addEventListener('resize',size);requestAnimationFrame(size);
}

/* ---------------- badges / settings ---------------- */
SCREENS.badges=()=>{
  const tot=Object.keys(S.prog).length;const acc=S.stats.answered?Math.round(100*S.stats.correct/S.stats.answered):0;
  const days=[];const d0=today();for(let i=27;i>=0;i--){const x=S.days[d0-i]||0;days.push(x)}const mx=Math.max(S.settings.goal,...days);
  const heat=`<div style="display:grid;grid-template-columns:repeat(14,1fr);gap:4px">${days.map(x=>`<div title="${x} XP" style="aspect-ratio:1;border-radius:4px;background:${x?`rgba(63,208,255,${.2+.8*x/mx})`:'#1d2a50'}"></div>`).join('')}</div>`;
  return `${topbar('Badges & stats')}<div class="grid2"><div class="card center"><div class="dim">Total XP</div><b style="font-size:1.3rem">${S.xp}</b></div><div class="card center"><div class="dim">Best streak</div><b style="font-size:1.3rem">🔥 ${S.best}</b></div>
  <div class="card center"><div class="dim">Accuracy</div><b style="font-size:1.3rem">${acc}%</b></div><div class="card center"><div class="dim">Questions seen</div><b style="font-size:1.3rem">${tot}</b></div></div>
  <div class="card"><div class="dim" style="margin-bottom:6px">Last 4 weeks</div>${heat}</div>
  <div class="badges">${BADGES.map(b=>`<div class="badge ${S.badges[b[0]]?'on':''}"><div class="e">${b[1]}</div><b>${b[2]}</b><span>${b[3]}</span></div>`).join('')}</div>${nav('badges')}`;
};
/* ---------------- stats ---------------- */
function allQs(){const out=[];for(const mid of S.order){const m=S.modules[mid];if(!m)continue;m.units.forEach((u,ui)=>u.questions.forEach(q=>out.push({mid,m,u,ui,q,st:P(mid,q.id)})))}return out}
function leeches(){return allQs().filter(x=>x.st&&x.st.lx&&!isKnown(x.mid,x.q))}
SCREENS.stats=()=>{
  const now=today(),Q=allQs();let n=0,c=0,known=0;Q.forEach(x=>{if(x.st){n+=x.st.n;c+=x.st.c||0}if(isKnown(x.mid,x.q))known++});
  let r30=[0,0];for(let d=now-29;d<=now;d++){const r=S.rl[d];if(r){r30[0]+=r[2];r30[1]+=r[3]}}
  const tr=r30[0]?Math.round(100*r30[1]/r30[0])+'%':'—';const tdy=S.rl[now]||[0,0,0,0,0];const cap=S.settings.cap||0;
  // heatmap: 26 weeks, columns = weeks, rows = weekday
  const W=26,end=now,start=now-((new Date().getDay()+6)%7)-(W-1)*7;let cells='';let mx=1;
  for(let d=start;d<=end;d++){const v=(S.rl[d]||[0])[0]||(S.days[d]?1:0);mx=Math.max(mx,v)}
  for(let d=start;d<=end;d++){const v=(S.rl[d]||[0])[0]||(S.days[d]?1:0);const lv=v?Math.ceil(4*v/mx):0;cells+=`<i class="hm${lv}" title="${v}"></i>`}
  // forecast 14 days
  const fc=new Array(14).fill(0);Q.forEach(x=>{if(x.st&&x.st.n&&!isKnown(x.mid,x.q)&&x.q.type!=='oral'&&modActive(x.mid)){const k=Math.max(0,x.st.d-now);if(k<14)fc[k]++}});const fm=Math.max(1,...fc);
  const fbars=fc.map((v,i)=>`<div class="fcb"><div style="height:${Math.round(70*v/fm)}px" title="${v}"></div><span>${i===0?'now':'+'+i}</span><b>${v||''}</b></div>`).join('');
  // per module / unit
  const modRows=S.order.filter(id=>S.modules[id]).map(id=>{const m=S.modules[id];let mn=0,mc=0,mk=0,mt=0;
    const units=m.units.map(u=>{let un=0,uc=0,uk=0;u.questions.forEach(q=>{const st=P(id,q.id);if(st){un+=st.n;uc+=st.c||0}if(isKnown(id,q))uk++});mn+=un;mc+=uc;mk+=uk;mt+=u.questions.length;
      return `<tr><td>${esc(u.icon||'')} ${esc(u.title)}</td><td>${un?Math.round(100*uc/un)+'%':'—'}</td><td>${uk}/${u.questions.length}</td></tr>`}).join('');
    return `<details class="card"><summary><b>${esc(m.icon||'')} ${esc(m.title)}</b><div class="dim">${mn} answers · ${mn?Math.round(100*mc/mn):0}% correct · ${mk}/${mt} known · ${Math.round(100*moduleMastery(m))}% mastery</div></summary><table><tr><th>Unit</th><th>Correct</th><th>Known</th></tr>${units}</table></details>`}).join('');
  // hardest
  const hard=Q.filter(x=>x.st&&x.st.n>=2&&!isKnown(x.mid,x.q)&&x.q.type!=='oral').map(x=>({...x,score:(x.st.lp||0)*2+(x.st.n-(x.st.c||0))/x.st.n})).sort((a,b)=>b.score-a.score).slice(0,8).filter(x=>x.score>0.3);
  const nl=leeches().length;
  return `${topbar('Stats')}
  <div class="chips"><span class="chip">📝 ${n} answers</span><span class="chip">✅ ${n?Math.round(100*c/n):0}% correct</span><span class="chip" title="Correct on questions you hadn't seen for at least a day, last 30 days">🧠 true retention ${tr}</span><span class="chip">✓ ${known} known</span><span class="chip">🔁 ${tdy[4]}${cap?'/'+cap:''} reviews today</span></div>
  ${nl?`<button class="btn" data-go="problems" style="margin-top:10px">🩹 Problem questions (${nl})</button>`:''}
  <h2>Activity · last 26 weeks</h2><div class="card"><div class="heat">${cells}</div><div class="dim" style="margin-top:6px">Each square is a day; darker = more answers. Current streak 🔥 ${streakAlive()} · best ${S.best||0}.</div></div>
  ${pausedNote(reviewPlan())}<h2>Due forecast · next 14 days</h2><div class="card"><div class="fc">${fbars}</div><div class="dim" style="margin-top:6px">Overdue questions are counted in "now". Desired retention ${Math.round(100*(S.settings.retention||.9))}%.</div></div>
  ${hard.length?`<h2>Hardest questions</h2>${hard.map(x=>`<div class="card"><div class="dim">${esc(x.m.icon||'')} ${esc(x.u.title)} · ${x.st.n-(x.st.c||0)} wrong of ${x.st.n}${x.st.lp?` · ${x.st.lp} lapses`:''}</div><div class="clamp">${md(x.q.prompt)}</div></div>`).join('')}<button class="btn" id="drillHard">🎯 Drill these ${hard.length}</button>`:''}
  <h2>By module</h2>${modRows||'<div class="card empty">No modules yet.</div>'}
  ${nav('stats')}`};
BIND.stats=()=>{const b=$('#drillHard');if(b)b.onclick=()=>{const Q=allQs().filter(x=>x.st&&x.st.n>=2&&!isKnown(x.mid,x.q)&&x.q.type!=='oral').map(x=>({...x,score:(x.st.lp||0)*2+(x.st.n-(x.st.c||0))/x.st.n})).sort((a,b)=>b.score-a.score).slice(0,8).filter(x=>x.score>0.3);
  newSess('practice','Hardest questions',shuffle(Q.map(x=>({mid:x.mid,u:x.u,q:x.q}))))}};
SCREENS.problems=()=>{const L=leeches();
  return `${topbar('Problem questions')}<div class="card dim">Questions you've missed ${LEECH_AT}+ times after once getting them right. Re-read the lesson behind each one, then drill them. A question leaves this list after 3 correct answers in a row.</div>
  ${L.length?`<button class="btn pri" id="drillL">🎯 Drill all ${L.length}</button>`+L.map((x,i)=>`<div class="card"><div class="dim">${esc(x.m.icon||'')} ${esc(x.m.title)} · ${esc(x.u.title)} · ${x.st.lp} lapses</div><div class="clamp">${md(x.q.prompt)}</div>${x.u.lessons.length?`<button class="btn sm" data-les="${i}" style="margin-top:6px">📖 Open the lesson</button>`:''}</div>`).join(''):'<div class="card empty">🎉 None right now.</div>'}
  ${nav('problems')}`};
BIND.problems=()=>{const L=leeches();const d=$('#drillL');if(d)d.onclick=()=>newSess('practice','Problem questions',shuffle(L.map(x=>({mid:x.mid,u:x.u,q:x.q}))));
  document.querySelectorAll('[data-les]').forEach(b=>b.onclick=()=>{const x=L[+b.dataset.les];go('lesson',{mid:x.mid,ui:x.ui,li:0})})};
SCREENS.settings=()=>{
  const mods=S.order.filter(i=>S.modules[i]).map(id=>{const m=S.modules[id];return `<div class="sw"><div><b>${esc(m.icon||'')} ${esc(m.title)}</b><div class="dim">${esc(m.id)} · v${esc(m.moduleVersion||'1')}</div></div><button class="btn sm" data-del="${esc(id)}">Remove</button></div>`}).join('');
  return `${topbar('Settings')}<div class="card">
  <div class="sw"><span>Daily XP goal</span><select id="goal" style="width:120px">${[50,100,150,250,400].map(v=>`<option ${v===S.settings.goal?'selected':''}>${v}</option>`).join('')}</select></div>
  <div class="sw"><span>Sound effects</span><input type="checkbox" id="snd" ${S.settings.sound?'checked':''}></div>
  <div class="sw" style="border:0"><span>Haptics</span><input type="checkbox" id="hap" ${S.settings.haptic?'checked':''}></div></div>
  <h2>Studying</h2><div class="card">
  <div class="sw"><div><span>Think before choices</span><div class="dim">Hide multiple-choice options until you've thought of an answer</div></div><input type="checkbox" id="think" ${S.settings.think?'checked':''}></div>
  <div class="sw"><div><span>Desired retention</span><div class="dim">Higher = more reviews, fewer forgotten</div></div><select id="ret" style="width:110px">${[0.8,0.85,0.9,0.95].map(v=>`<option value="${v}" ${v===(S.settings.retention||.9)?'selected':''}>${Math.round(v*100)}%</option>`).join('')}</select></div>
  <div class="sw" style="border:0"><div><span>Daily review cap</span><div class="dim">Backlogs spread over several days, most at-risk first</div></div><select id="cap" style="width:110px">${[25,50,100,200,0].map(v=>`<option value="${v}" ${v===S.settings.cap?'selected':''}>${v||'No cap'}</option>`).join('')}</select></div></div>
  <h2>Reading & focus</h2><div class="card">
  <div class="sw"><div><span>Font</span><div class="dim" style="font-family:${(FONTS[rp().font]||FONTS.system)[1]}">The quick brown fox: b d p q 0 O 1 l I</div></div><select id="rfont" style="width:170px">${Object.entries(FONTS).map(([k,v])=>`<option value="${k}" ${rp().font===k?'selected':''}>${v[0]}</option>`).join('')}</select></div>
  <div class="sw"><span>Text size</span><select id="rsize" style="width:110px">${[90,100,110,120,135].map(v=>`<option value="${v}" ${rp().size===v?'selected':''}>${v}%</option>`).join('')}</select></div>
  <div class="sw"><span>Line spacing</span><select id="rlh" style="width:130px">${[[1.5,'Normal'],[1.75,'Relaxed'],[2,'Loose']].map(([v,n])=>`<option value="${v}" ${rp().lh===v?'selected':''}>${n}</option>`).join('')}</select></div>
  <div class="sw"><div><span>Extra letter & word spacing</span><div class="dim">Helps some readers with dyslexia</div></div><input type="checkbox" id="rsp" ${rp().spacing?'checked':''}></div>
  <div class="sw"><div><span>Focus mode for lessons</span><div class="dim">Show one short section at a time</div></div><input type="checkbox" id="rfocus" ${rp().focus?'checked':''}></div>
  <div class="sw"><div><span>Key idea box</span><div class="dim">One-line summary at the top of each lesson</div></div><input type="checkbox" id="rkey" ${rp().keyidea?'checked':''}></div>
  <div class="sw" style="border:0"><div><span>Symbol key</span><div class="dim">List what each symbol means (lessons and questions)</div></div><input type="checkbox" id="rsym" ${rp().symkey?'checked':''}></div></div>
  ${updCard()}
  <h2>Modules</h2><div class="card">${mods||'<div class="dim">None imported.</div>'}</div>
  <h2>Backup</h2><div class="grid2"><button class="btn" id="exp">💾 Export progress</button><button class="btn" id="imp">📂 Restore progress</button></div>
  <h2>Authoring</h2><button class="btn" id="spec">📐 Module format</button><div class="dim center" style="margin-top:8px">Module feature level ${APP_VERSION} · supports ${Q_TYPES.length} question types and ${APP_CAPS.filter(c=>c.startsWith('sim-')).length} sim plot types</div>
  <h2>Known questions</h2><div class="card"><div class="dim">A question is marked known after ${KNOWN_AT} correct answers in a row (without a hint) and is left out of practice, review and boss battles.</div><button class="btn" id="unknownAll" style="margin-top:8px">Reset all known (${S.order.filter(i=>S.modules[i]).reduce((a,id)=>a+knownCount(id,S.modules[id].units),0)})</button></div>
  <h2>Danger</h2><button class="btn" id="reset" style="color:var(--bad)">Reset all progress</button>
  <p class="dim center" style="margin-top:18px">Fringe · learning modules are plain JSON files</p>${nav('settings')}`;
};
BIND.settings=()=>{
  bindUpd();
  $('#goal').onchange=e=>{S.settings.goal=+e.target.value;save()};
  $('#snd').onchange=e=>{S.settings.sound=e.target.checked;save()};
  $('#hap').onchange=e=>{S.settings.haptic=e.target.checked;save()};
  $('#think').onchange=e=>{S.settings.think=e.target.checked;save()};
  const setR=(k,v)=>{S.reading=Object.assign(rp(),{[k]:v});save();applyReading();render()};
  $('#rfont').onchange=e=>setR('font',e.target.value);$('#rsize').onchange=e=>setR('size',+e.target.value);$('#rlh').onchange=e=>setR('lh',+e.target.value);
  $('#rsp').onchange=e=>setR('spacing',e.target.checked);$('#rfocus').onchange=e=>setR('focus',e.target.checked);$('#rkey').onchange=e=>setR('keyidea',e.target.checked);$('#rsym').onchange=e=>setR('symkey',e.target.checked);
  $('#ret').onchange=e=>{S.settings.retention=+e.target.value;save();toast('New reviews will use '+Math.round(100*S.settings.retention)+'% retention')};
  $('#cap').onchange=e=>{S.settings.cap=+e.target.value;save()};
  document.querySelectorAll('[data-del]').forEach(b=>b.onclick=()=>{const id=b.dataset.del;ask('Remove module "'+S.modules[id].title+'"? Your progress on it is kept, so re-importing restores it.',()=>{delete S.modules[id];S.order=S.order.filter(x=>x!==id);save();render()},'Remove')});
  $('#exp').onclick=()=>{const {modules,...rest}=S;saveFile('fringe-progress-'+new Date().toISOString().slice(0,10)+'.json',JSON.stringify({format:'fringe-progress',...rest}))};
  $('#imp').onclick=()=>pickFile(null,t=>{try{const o=JSON.parse(t);if(o.format!=='fringe-progress')throw Error('not a progress file');delete o.format;const mods=S.modules,ord=S.order;S=Object.assign(fresh(),o,{modules:mods,order:ord});save();toast('Progress restored');render()}catch(e){toast('Restore failed: '+e.message)}});
  $('#spec').onclick=()=>go('spec');
  $('#unknownAll').onclick=()=>ask('Put every known question back into rotation?',()=>{for(const st of Object.values(S.prog)){st.k=0;st.s=0}save();render()},'Reset');
  $('#reset').onclick=()=>{ask('Erase ALL XP, badges, streaks and question history? Modules stay installed.',()=>{const mods=S.modules,ord=S.order;S=fresh();S.modules=mods;S.order=ord;save();toast('Progress reset');render()},'Erase')};
};
SCREENS.spec=()=>`${topbar('Module format')}<div class="lesson">${md(SPEC)}</div>`;
const SPEC=`A module is one JSON file. Import it from **Home → Import module**, or open a .json file with Fringe from a file manager. Re-importing a module with the same \`id\` updates it and keeps your progress.

| Field | Meaning |
|---|---|
| \`format\` | always \`"fringe-module"\` |
| \`id\`, \`title\` | unique id and display name |
| \`description\`, \`icon\`, \`color\`, \`author\`, \`moduleVersion\` | optional |
| \`units[]\` | each has \`id\`, \`title\`, \`icon\`, \`summary\`, \`lessons[]\`, \`questions[]\` |

**Lessons** have \`id\`, \`title\`, \`minutes\` and \`body\`. The body is Markdown (headings, lists, tables, \`>\` callouts) with LaTeX: \`$...$\` inline and \`$$...$$\` display. Embed a built-in simulator with \`[[widget:comb]]\`, \`[[widget:aom]]\`, \`[[widget:mzi]]\`, \`[[widget:iq]]\`, \`[[widget:db]]\`, \`[[widget:alias]]\`, \`[[widget:rbw]]\`, \`[[widget:poincare]]\`, \`[[widget:servo]]\`, \`[[widget:lorentz]]\`, \`[[widget:nbudget]]\`, \`[[widget:avgsim]]\` or \`[[widget:allan]]\` (in lessons, prompts or solutions), and a labeled diagram with \`[[diagram:ID]]\`. **Diagram questions** (\`type: \"diagram\"\`, \`diagram\`, \`ask\`) hide one labeled box of a module-level diagram (\`diagrams: {ID: {svg, w, h, boxes:[{x,y,w,h,label}]}}\`) and ask you to name it.

**Questions** all have \`id\`, \`type\`, \`prompt\`, and optional \`difficulty\` (1–3), \`explain\`, \`hint\`, \`tags\` and \`kind\` (\`"concept"\` or \`"math"\`; if left out, numeric questions count as math and the rest as concepts):
- \`mcq\`: \`choices[]\` plus \`answer\` (0-based index)
- \`tf\`: \`answer\` true or false
- \`numeric\`: \`answer\` number, \`unit\`, plus \`tol\` (relative, default 0.02) or \`atol\` (absolute)
- Optional \`solution\`: a detailed worked solution (Markdown + LaTeX), shown after the answer in place of \`explain\`.
- Figures: put data-URI images in the module's top-level \`images\` object and reference them in Markdown as \`![caption](img:ID)\`.
- \`card\`: flashcard with \`answer\` (Markdown + LaTeX) and optional \`fix\` note; self-graded Didn't know / Shaky / Knew it, counts as a concept question.
- \`diagram\`: \`diagram\` (an id in the module's \`diagrams\`) and \`ask\` (box index). The box is hidden and you pick its label from four.
- \`multi\`: \`choices[]\` and \`answers[]\` (select all that apply). \`order\`: \`items[]\` in the right order. \`match\`: \`pairs\` of [left, right].
- **Numeric templates:** \`vars\` (ranges like \`[5,25,0.5]\`), optional \`let\`, and \`expr\` for the answer; write \`{{L|3}}\` in the prompt or solution to insert values. New numbers every attempt.
- \`oral\`: \`model\` answer, \`keypoints[]\`, \`followups[]\`. These are self-graded in each unit's Oral drill and don't count toward mastery.

**Simulations without app updates:** define \`"sims": {"ID": {...}}\` at module level and embed \`[[sim:ID]]\` (optionally \`[[sim:ID L=13]]\` to set a starting value). A sim has \`params\` (sliders, selects, toggles), \`vars\` (expressions), \`plots\` (\`line\`, \`param\`, \`map\`, \`bars\`, \`ode\`, \`fft\`, \`hist\` Monte Carlo, \`stack\` thin films, \`rays\` paraxial trace), \`readouts\` and a \`note\`, with optional \`animate\`. Expressions support math, \`sum(k,1,N,…)\`, physical constants, optics helpers (Fresnel, Sellmeier, etalon, Gaussian beams, Planck) and random numbers. Markdown also supports \`:::note\`/\`:::tip\`/\`:::warn\` callouts and \`:::details\` collapsibles. The **Sim Gallery** module shows every feature; the full reference is docs/MODULE_FORMAT.md in the GitHub repo.

Reviews are scheduled with **FSRS**: each question has a stability (days until recall drops to your target retention, set in Settings) and a difficulty. A correct answer grows its stability; a correct answer after a hint, or one you mark **I guessed**, counts as Hard; a wrong answer is a lapse and brings it back tomorrow. Questions you miss ${LEECH_AT} times become **problem questions** (see Stats). The daily review cap spreads a backlog over several days, most-forgotten first. Modules you haven't practiced or opened a lesson in for 30 days are left out of Review until you use them again. Mastery counts a question at 70% after the first correct answer, plus 10% for each later correct review, reaching 100% after three. After ${KNOWN_AT} correct answers in a row (no hint), a question is marked known: it counts as 100% and is skipped by practice, review, oral drills and boss battles. You can reset known questions per unit or in Settings.`;

/* ---------------- widgets ---------------- */
function mkCanvas(el,h){const c=document.createElement('canvas');const w=Math.min(700,el.clientWidth||340);const dpr=window.devicePixelRatio||1;c.width=w*dpr;c.height=h*dpr;c.style.height=h+'px';el.appendChild(c);const g=c.getContext('2d');g.scale(dpr,dpr);return {c,g,w,h}}
function slider(el,label,min,max,step,val,fmt,on){const l=document.createElement('label');const s=document.createElement('input');s.type='range';s.min=min;s.max=max;s.step=step;s.value=val;
  const sp=document.createElement('span');sp.style.color='#e8ecff';sp.style.fontWeight='700';sp.textContent=fmt(+val);l.append(document.createTextNode(label+': '),sp,s);el.appendChild(l);const upd=()=>{sp.textContent=fmt(+s.value);on()};s.oninput=upd;return {get v(){return +s.value},upd}}
function axis(g,x0,x1,y,col){g.strokeStyle=col||'#2a3a6a';g.lineWidth=1;g.beginPath();g.moveTo(x0,y);g.lineTo(x1,y);g.stroke()}
const WIDGETS={
 comb(el){
  el.innerHTML='<div class="wt">Frequency comb + CW laser beat note</div>';const {g,w,h}=mkCanvas(el,220);
  const fr=slider(el,'f_rep',90,110,0.1,100,v=>v.toFixed(1)+' MHz',draw),f0=slider(el,'f_ceo',-50,50,1,20,v=>v+' MHz',draw),
        dl=slider(el,'Laser offset from 194.000 THz',-300,300,1,37,v=>v+' MHz',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const frep=fr.v*1e6,fceo=f0.v*1e6,nuL=194e12+dl.v*1e6;
    const n=Math.round((nuL-fceo)/frep),fn=n*frep+fceo,fb=nuL-fn;const fbA=Math.abs(fb),fb2=frep-fbA;
    g.clearRect(0,0,w,h);g.font='11px system-ui';
    // optical panel
    const span=5.5*frep,x=f=>20+(w-40)*((f-(nuL-span/2))/span);
    axis(g,10,w-10,95);g.fillStyle='#a8b3da';g.fillText('optical (zoomed ±2.75 f_rep around laser)',12,14);
    for(let k=n-4;k<=n+4;k++){const f=k*frep+fceo,X=x(f);if(X<10||X>w-10)continue;g.strokeStyle=k===n?'#ffd23f':'#3fd0ff';g.lineWidth=k===n?3:2;g.beginPath();g.moveTo(X,95);g.lineTo(X,40);g.stroke();
      if(k===n){g.fillStyle='#ffd23f';g.fillText('n',X-3,34)}}
    const XL=x(nuL);g.strokeStyle='#ff5c7a';g.lineWidth=3;g.beginPath();g.moveTo(XL,95);g.lineTo(XL,25);g.stroke();g.fillStyle='#ff5c7a';g.fillText('laser',XL+4,30);
    // RF panel
    const y2=200,xr=f=>20+(w-40)*f/(1.05*frep);axis(g,10,w-10,y2);g.fillStyle='#a8b3da';g.fillText('RF photocurrent spectrum (0 … f_rep)',12,122);
    const lines=[[fbA,'#ff5c7a','f_b'],[fb2,'#ff8a3d','f_rep−f_b'],[frep,'#3fd0ff','f_rep']];
    for(const [f,c,t] of lines){const X=xr(f);g.strokeStyle=c;g.lineWidth=3;g.beginPath();g.moveTo(X,y2);g.lineTo(X,y2-(t==='f_rep'?60:45));g.stroke();g.fillStyle=c;g.fillText(t,t==='f_rep'?Math.min(X+4,w-34):Math.min(X-10,w-70),y2-(t==='f_rep'?50:49))}
    out.innerHTML=`Nearest tooth n = <b>${n.toLocaleString()}</b>, f<sub>n</sub> = n·f<sub>rep</sub>+f<sub>ceo</sub>. Beat: <b>${(fbA/1e6).toFixed(2)} MHz</b> (laser is ${fb>=0?'above':'below'} tooth n). Its alias against tooth n${fb>=0?'+1':'−1'} sits at ${(fb2/1e6).toFixed(2)} MHz. Changing f<sub>rep</sub> by 1 Hz moves the tooth by n×1 Hz ≈ ${(n/1e6).toFixed(2)} MHz.`}
  draw();},
 aom(el){
  el.innerHTML='<div class="wt">Acousto-optic modulator (Bragg regime)</div>';const {g,w,h}=mkCanvas(el,210);
  const fa=slider(el,'RF drive frequency',40,120,1,80,v=>v+' MHz',draw),pw=slider(el,'RF power / P_sat',0,2,.01,1,v=>v.toFixed(2),draw),vs=slider(el,'Acoustic velocity',600,6000,10,4200,v=>v+' m/s',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const f=fa.v*1e6,lam=1.55e-6,v=vs.v,th=lam*f/(2*v),eta=Math.pow(Math.sin(Math.PI/2*Math.sqrt(pw.v)),2);
    g.clearRect(0,0,w,h);const cx=w*0.42,cy=105;
    g.fillStyle='#1d2a50';g.fillRect(cx-40,cy-60,80,120);g.fillStyle='#a8b3da';g.font='11px system-ui';g.fillText('crystal',cx-20,cy+75);
    for(let i=0;i<8;i++){g.strokeStyle='#3fd0ff55';g.beginPath();g.moveTo(cx-40+i*10+((Date.now()/50)%10),cy-60);g.lineTo(cx-40+i*10+((Date.now()/50)%10),cy+60);g.stroke()}
    g.strokeStyle='#ff5c7a';g.lineWidth=4;g.beginPath();g.moveTo(10,cy+Math.tan(th)*(cx-10));g.lineTo(cx,cy);g.stroke();
    const L=w-cx-20,ang=Math.min(.6,2*th*6);
    g.globalAlpha=Math.max(.15,1-eta);g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+L,cy-Math.tan(th)*L);g.stroke();
    g.globalAlpha=Math.max(.1,eta);g.strokeStyle='#ffd23f';g.beginPath();g.moveTo(cx,cy);g.lineTo(cx+L,cy-Math.tan(th)*L-Math.tan(ang)*L);g.stroke();g.globalAlpha=1;
    g.fillStyle='#ffd23f';g.fillText('+1: ν + f_RF',w-90,cy-Math.tan(th)*L-Math.tan(ang)*L-6);g.fillStyle='#ff5c7a';g.fillText('0: ν',w-40,cy-Math.tan(th)*L+16);
    // efficiency curve
    const x0=10,y0=h-8,W=110,H=50;g.strokeStyle='#2a3a6a';g.strokeRect(x0,y0-H,W,H);g.strokeStyle='#36d399';g.beginPath();for(let i=0;i<=100;i++){const p=2*i/100,e=Math.pow(Math.sin(Math.PI/2*Math.sqrt(p)),2);g.lineTo(x0+W*i/100,y0-H*e)}g.stroke();
    g.fillStyle='#ffd23f';g.beginPath();g.arc(x0+W*pw.v/2,y0-H*eta,4,0,7);g.fill();g.fillStyle='#a8b3da';g.fillText('η vs P',x0+2,y0-H-3);
    out.innerHTML=`Bragg angle θ<sub>B</sub> ≈ λf/(2v) = <b>${(th*1e3).toFixed(2)} mrad</b>; the 0/+1 orders separate by 2θ<sub>B</sub> = ${(2*th*1e3).toFixed(2)} mrad. Optical shift = <b>+${fa.v} MHz</b>, exactly the RF frequency. Diffraction efficiency η = sin²(π/2·√(P/P<sub>sat</sub>)) = <b>${(eta*100).toFixed(0)}%</b>.`}
  draw();timers.push(setInterval(draw,120));},
 mzi(el){
  el.innerHTML='<div class="wt">Mach–Zehnder with balanced detection</div>';const {g,w,h}=mkCanvas(el,200);
  const ph=slider(el,'Phase difference Δφ',0,4*Math.PI,.01,1,v=>(v/Math.PI).toFixed(2)+'π',draw),ra=slider(el,'Arm power ratio P₂/P₁',0,1,.01,1,v=>v.toFixed(2),draw),
        rin=slider(el,'Common-mode intensity noise',0,0.3,.01,.1,v=>(v*100).toFixed(0)+'%',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const r=ra.v,V=2*Math.sqrt(r)/(1+r);g.clearRect(0,0,w,h);g.font='11px system-ui';
    const N=200;const yA=60,yB=140,amp=35;axis(g,10,w-10,yA+amp);axis(g,10,w-10,yB);
    g.fillStyle='#a8b3da';g.fillText('I₊ and I₋ vs time (with intensity noise)',12,14);g.fillText('balanced I₊ − I₋',12,yB-amp-8);
    const sig=[[1,'#3fd0ff'],[-1,'#ff8a3d']];
    for(const [s,c] of sig){g.strokeStyle=c;g.beginPath();for(let i=0;i<N;i++){const n=1+rin.v*Math.sin(i*.9)*Math.cos(i*.37);const I=.5*n*(1+s*V*Math.cos(ph.v));g.lineTo(10+(w-20)*i/N,yA+amp-2*amp*I*.9)}g.stroke()}
    g.strokeStyle='#36d399';g.beginPath();for(let i=0;i<N;i++){const n=1+rin.v*Math.sin(i*.9)*Math.cos(i*.37);const d=n*V*Math.cos(ph.v);g.lineTo(10+(w-20)*i/N,yB-amp*.9*d)}g.stroke();
    out.innerHTML=`Visibility V = 2√(P₁P₂)/(P₁+P₂) = <b>${V.toFixed(3)}</b>. I<sub>±</sub> ∝ 1 ± V cos Δφ. The difference is 2V cos Δφ: twice the signal, and the common-mode intensity noise on the DC part cancels. The noise is still multiplied onto the fringe term itself.`}
  draw();},
 db(el){
  el.innerHTML='<div class="wt">Power ↔ voltage in 50 Ω</div>';
  const pw=slider(el,'Power',-100,35,0.5,-20,v=>v.toFixed(1)+' dBm',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  const eng=(x,u)=>{const a=Math.abs(x);const p=[[1,''],[1e-3,'m'],[1e-6,'µ'],[1e-9,'n'],[1e-12,'p']];for(const [f,n] of p){if(a>=f||f===1e-12)return (x/f).toPrecision(3)+' '+n+u}return x+u};
  function draw(){const dbm=pw.v,P=1e-3*Math.pow(10,dbm/10),Vr=Math.sqrt(50*P),Vpp=2*Math.SQRT2*Vr,dbv=20*Math.log10(Vr);
    out.innerHTML=`<b>${dbm.toFixed(1)} dBm</b> = ${eng(P,'W')} &nbsp;·&nbsp; ${eng(Vr,'V')} rms &nbsp;·&nbsp; <b>${eng(Vpp,'V')} pp</b> (sine) &nbsp;·&nbsp; ${dbv.toFixed(1)} dBV<br>
    On a <b>1 MΩ</b> scope input, the same 50 Ω source shows about <b>${eng(2*Vpp,'V')} pp</b> (twice, +6 dB).<br>
    ${P>1?'<span style="color:#ff5c7a">Above +30 dBm: exceeds the 8563E maximum safe input.</span>':Vr>5?'<span style="color:#ff5c7a">Above 5 V rms: exceeds the Rigol 50 Ω limit.</span>':'Within the 8563E (≤ +30 dBm) and Rigol 50 Ω (≤ 5 V rms) limits.'}`}
  draw();},
 alias(el){
  el.innerHTML='<div class="wt">Sampling and aliasing</div>';const {g,w,h}=mkCanvas(el,200);
  const fs=slider(el,'Sample rate',10,300,1,60,v=>v+' MSa/s',draw),fsig=slider(el,'Signal frequency',1,250,0.5,25,v=>v+' MHz',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const F=fsig.v,S=fs.v,ny=S/2;let k=Math.round(F/S),fa=Math.abs(F-k*S);
    g.clearRect(0,0,w,h);g.font='11px system-ui';const T=8/Math.max(1,Math.min(F,fa||F))*1;const tw=Math.min(T,40/S*4);const tmax=Math.max(tw,8/S);
    const X=t=>10+(w-20)*t/tmax,Y=v=>78-52*v;axis(g,10,w-10,78);
    g.strokeStyle='#3fd0ff55';g.lineWidth=1;g.beginPath();for(let i=0;i<=600;i++){const t=tmax*i/600;g.lineTo(X(t),Y(Math.cos(2*Math.PI*F*t)))}g.stroke();
    g.strokeStyle='#ffd23f';g.lineWidth=2;g.beginPath();const sgn=(F-k*S)>=0?1:-1;for(let i=0;i<=600;i++){const t=tmax*i/600;g.lineTo(X(t),Y(Math.cos(2*Math.PI*sgn*fa*t)))}g.stroke();
    g.fillStyle='#ff5c7a';for(let n=0;n*1/S<=tmax;n++){const t=n/S;g.beginPath();g.arc(X(t),Y(Math.cos(2*Math.PI*F*t)),3,0,7);g.fill()}
    // frequency axis
    const y2=185,xf=f=>10+(w-20)*f/(Math.max(F,S)*1.1);axis(g,10,w-10,y2);g.strokeStyle='#a8b3da';g.setLineDash([3,3]);g.beginPath();g.moveTo(xf(ny),y2);g.lineTo(xf(ny),y2-40);g.stroke();g.setLineDash([]);
    g.fillStyle='#a8b3da';g.fillText('fs/2',xf(ny)+3,y2-30);
    g.strokeStyle='#3fd0ff';g.lineWidth=3;g.beginPath();g.moveTo(xf(F),y2);g.lineTo(xf(F),y2-30);g.stroke();
    g.strokeStyle='#ffd23f';g.beginPath();g.moveTo(xf(fa),y2);g.lineTo(xf(fa),y2-22);g.stroke();g.lineWidth=1;
    g.fillStyle='#a8b3da';g.fillText('true signal (faint) · samples (red) · what they look like (yellow)',12,14);g.fillText('frequency',12,y2-46);
    out.innerHTML=F<ny?`Signal is below Nyquist (${ny.toFixed(1)} MHz): it is represented correctly at <b>${F} MHz</b>.`
      :`Signal is above Nyquist (${ny.toFixed(1)} MHz). The samples are identical to a <b>${fa.toFixed(1)} MHz</b> signal: |${F} − ${k}×${S}| = ${fa.toFixed(1)} MHz. Filter it out before sampling, or sample faster.`}
  draw();},
 rbw(el){
  el.innerHTML='<div class="wt">Spectrum analyzer: RBW, attenuation and the noise floor</div>';const {g,w,h}=mkCanvas(el,210);
  const RB=[1,3,10,30,100,300,1e3,3e3,1e4,3e4,1e5,3e5,1e6,2e6];const fmtF=v=>v>=1e6?(v/1e6)+' MHz':v>=1e3?(v/1e3)+' kHz':v+' Hz';
  const rb=slider(el,'RBW',0,RB.length-1,1,10,v=>fmtF(RB[v]),draw),at=slider(el,'Input attenuation',0,70,10,10,v=>v+' dB',draw),
        sp=slider(el,'Span',4,8,0.1,6.3,v=>fmtF(+(Math.pow(10,v)).toPrecision(2)),draw),sig=slider(el,'Beat level at input',-80,10,1,-25,v=>v+' dBm',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const R=RB[rb.v],A=at.v,S=Math.pow(10,sp.v),P=sig.v,mixer=P-A;const floor=-151+10*Math.log10(R)+A;const comp=mixer>-5;
    const top=Math.max(P+10,floor+20),bot=Math.min(floor-10,top-100),Y=v=>15+(h-30)*(top-v)/(top-bot);
    g.clearRect(0,0,w,h);g.font='11px system-ui';g.strokeStyle='#2a3a6a';for(let i=0;i<=10;i++){const yy=15+(h-30)*i/10;g.beginPath();g.moveTo(10,yy);g.lineTo(w-10,yy);g.stroke()}
    g.strokeStyle='#ffd23f';g.lineWidth=1.5;g.beginPath();let seed=1;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
    for(let i=0;i<=400;i++){const f=(i/400-0.5)*S;const pk=P+10*Math.log10(Math.exp(-Math.pow(f/(R*0.6),2))+1e-30);const n=floor+5*Math.log10(-Math.log(rnd()+1e-9)+1e-3);
      const v=10*Math.log10(Math.pow(10,pk/10)+Math.pow(10,n/10));g.lineTo(10+(w-20)*i/400,Math.min(h-15,Math.max(15,Y(v))))}g.stroke();g.lineWidth=1;
    g.fillStyle='#a8b3da';g.fillText(`10 dB/div · span ${fmtF(+S.toPrecision(2))} · bucket ${fmtF(+(S/600).toPrecision(2))}`,12,12);
    const st=2.5*S/(R*R);const sw=st>=1?st.toFixed(1)+' s':st>=1e-3?(st*1e3).toFixed(1)+' ms':(st*1e6).toFixed(0)+' µs';
    out.innerHTML=`Displayed floor ≈ DANL(−151 dBm/Hz) + 10·log10(RBW) + attenuation = <b>${floor.toFixed(0)} dBm</b>. SNR ≈ <b>${(P-floor).toFixed(0)} dB in ${fmtF(R)}</b>.
     Mixer level ${mixer} dBm ${comp?'<span style="color:#ff5c7a">— above −5 dBm: compression and false harmonics. Add attenuation.</span>':mixer>-30?'(OK, but distortion products may show).':'(clean).'}
     Sweep time ≈ 2.5·Span/RBW² ≈ <b>${sw}</b>${st<0.05?' (the analyzer won\'t go below ~50 ms)':''}. ${R<S/600?'RBW is narrower than one display bucket: use the peak detector so the peak isn\'t missed.':''}`}
  draw();},
 avgsim(el){
  el.innerHTML='<div class="wt">Averaging fixes noise, not bias</div>';const {g,w,h}=mkCanvas(el,200);
  const sg=slider(el,'Noise per reading σ',0.2,3,0.1,1,v=>(+v).toFixed(1),draw),bi=slider(el,'Hidden bias',-2,2,0.1,0.6,v=>(+v).toFixed(1),draw),
        nn=slider(el,'Readings N',1,3,0.05,1.3,v=>Math.round(Math.pow(10,v)),draw);
  const b=document.createElement('button');b.className='btn';b.textContent='🎲 New data';b.style.marginTop='6px';b.onclick=()=>{seed=Math.random()*1e9|0;draw()};el.appendChild(b);
  const out=document.createElement('div');out.className='out';el.appendChild(out);let seed=12345;
  function rnd(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}
  function gauss(){let u=0,v=0;while(!u)u=rnd();v=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)}
  function draw(){const s0=seed;const N=Math.round(Math.pow(10,nn.v)),S=sg.v,B=bi.v;const xs=[];for(let i=0;i<N;i++)xs.push(B+S*gauss());seed=s0;
    const m=xs.reduce((a,x)=>a+x,0)/N,sd=N>1?Math.sqrt(xs.reduce((a,x)=>a+(x-m)**2,0)/(N-1)):S,se=sd/Math.sqrt(N);
    g.clearRect(0,0,w,h);const lo=-6,hi=6,X=v=>20+(w-40)*(v-lo)/(hi-lo);g.font='11px system-ui';
    const bins=new Array(48).fill(0);xs.forEach(x=>{const k=Math.floor((x-lo)/(hi-lo)*48);if(k>=0&&k<48)bins[k]++});const bm=Math.max(1,...bins);
    bins.forEach((c,k)=>{const x=X(lo+(hi-lo)*k/48),bw=(w-40)/48;g.fillStyle='#2a3a6a';g.fillRect(x,150-110*c/bm,bw-1,110*c/bm)});
    g.strokeStyle='#36d399';g.lineWidth=2;g.beginPath();g.moveTo(X(0),20);g.lineTo(X(0),158);g.stroke();g.fillStyle='#36d399';g.fillText('true value',X(0)+4,30);
    g.fillStyle='rgba(63,208,255,.25)';g.fillRect(X(m-2*se),160,X(m+2*se)-X(m-2*se),18);g.strokeStyle='#3fd0ff';g.beginPath();g.moveTo(X(m),156);g.lineTo(X(m),182);g.stroke();
    g.fillStyle='#3fd0ff';g.fillText('mean ± 2·SEM',Math.min(X(m)+4,w-90),194);g.lineWidth=1;
    const hit=Math.abs(m)<=2*se;
    out.innerHTML=`Mean ${m.toFixed(3)} ± ${(2*se).toFixed(3)} (2·SEM). The interval ${hit?'<b style="color:#36d399">covers</b>':'<b style="color:#ff5c7a">misses</b>'} the true value. More readings shrink the interval as 1/√N, but the hidden bias (${B.toFixed(1)}) never shrinks: with enough data every interval misses unless the bias is found and corrected (or included as a Type B term).`}
  draw();},
 allan(el){
  el.innerHTML='<div class="wt">Allan deviation: which noise dominates when</div>';const {g,w,h}=mkCanvas(el,230);
  const a=slider(el,'White PM (τ⁻¹)',-3,0,0.1,-1.5,v=>'10^'+(+v).toFixed(1),draw),b=slider(el,'White FM (τ^−½)',-3,0,0.1,-1,v=>'10^'+(+v).toFixed(1),draw),
        c=slider(el,'Flicker floor (τ⁰)',-4,-1,0.1,-2.7,v=>'10^'+(+v).toFixed(1),draw),d=slider(el,'Random walk (τ^+½)',-6,-2,0.1,-4,v=>'10^'+(+v).toFixed(1),draw),
        e=slider(el,'Linear drift (τ^+1)',-7,-3,0.1,-5,v=>'10^'+(+v).toFixed(1),draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const A=10**a.v,B=10**b.v,C=10**c.v,D=10**d.v,E=10**e.v;const t0=-1,t1=4,yl=-6,yh=0;
    const f=t=>Math.sqrt((A/t)**2+B*B/t+C*C+D*D*t+(E*t)**2/2);
    g.clearRect(0,0,w,h);g.font='11px system-ui';const X=lt=>40+(w-50)*(lt-t0)/(t1-t0),Y=ly=>10+(h-40)*(yh-ly)/(yh-yl);
    g.strokeStyle='#22305a';for(let k=yl;k<=yh;k++){g.beginPath();g.moveTo(40,Y(k));g.lineTo(w-10,Y(k));g.stroke();g.fillStyle='#6f7bb0';g.fillText('1e'+k,4,Y(k)+4)}
    for(let k=t0;k<=t1;k++){g.beginPath();g.moveTo(X(k),10);g.lineTo(X(k),h-30);g.stroke();g.fillText(k<0?'0.1 s':k===0?'1 s':(10**k)+' s',Math.min(X(k)-12,w-48),h-16)}
    g.fillText('averaging time τ',w/2-40,h-3);
    const comps=[[t=>A/t,'#6f7bb0'],[t=>B/Math.sqrt(t),'#a07cff'],[t=>C,'#ffb547'],[t=>D*Math.sqrt(t),'#ff8a3d'],[t=>E*t/Math.SQRT2,'#ff5c7a']];
    const curve=(fn,col,lw,dash)=>{g.strokeStyle=col;g.lineWidth=lw;g.setLineDash(dash||[]);g.beginPath();for(let i=0;i<=200;i++){const lt=t0+(t1-t0)*i/200,v=Math.log10(Math.max(1e-9,fn(10**lt)));const y=Y(Math.max(yl,Math.min(yh,v)));i?g.lineTo(X(lt),y):g.moveTo(X(lt),y)}g.stroke();g.setLineDash([]);g.lineWidth=1};
    comps.forEach(([fn,col])=>curve(fn,col,1,[3,4]));curve(f,'#36d399',2.5);
    let best=0,bv=1e9;for(let i=0;i<=400;i++){const lt=t0+(t1-t0)*i/400,v=f(10**lt);if(v<bv){bv=v;best=lt}}
    g.fillStyle='#36d399';g.beginPath();g.arc(X(best),Y(Math.log10(bv)),5,0,7);g.fill();
    const tb=10**best;out.innerHTML=`Green: total Allan deviation; dashed: each noise type alone. Best averaging time ≈ <b>${tb<1?tb.toFixed(2):tb<100?tb.toFixed(1):tb.toFixed(0)} s</b>, where σ(τ) ≈ <b>${bv.toExponential(1)}</b>. Averaging past the minimum makes the result worse: drift and random walk grow with τ. Switch sample in/out faster than that time.`}
  draw();},
 lorentz(el){
  el.innerHTML='<div class="wt">Lorentz oscillator: n and κ vs frequency</div>';const {g,w,h}=mkCanvas(el,230);
  const wp=slider(el,'Strength ω_p/ω₀',0.2,2,0.05,1,v=>(+v).toFixed(2),draw),ga=slider(el,'Damping γ/ω₀',0.02,0.6,0.01,0.1,v=>(+v).toFixed(2),draw),
        ei=slider(el,'Background ε_∞',1,4,0.1,1,v=>(+v).toFixed(1),draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const P=wp.v*wp.v,G=ga.v,E=ei.v,N=400,x0=40,x1=w-10,lo=0,hi=3;const pts=[];
    for(let i=0;i<N;i++){const om=hi*i/(N-1)+1e-3;const dr=1-om*om,di=G*om,den=dr*dr+di*di;const e1=E+P*dr/den,e2=P*di/den;const m=Math.hypot(e1,e2);
      const n=Math.sqrt((m+e1)/2),k=Math.sqrt(Math.max(0,(m-e1)/2));const R=((n-1)**2+k*k)/((n+1)**2+k*k);pts.push([om,n,k,R,e1])}
    const ymax=Math.min(6,Math.max(2.2,1.05*Math.max(...pts.map(p=>Math.max(p[1],p[2])))));
    g.clearRect(0,0,w,h);g.font='11px system-ui';const X=o=>x0+(x1-x0)*o/hi,Y=v=>10+(h-40)*(1-v/ymax);
    // regions: eps1<0 shading
    g.fillStyle='rgba(255,181,71,.12)';let inn=false,xs=0;pts.forEach((p,i)=>{if(p[4]<0&&!inn){inn=true;xs=X(p[0])}if((p[4]>=0||i===N-1)&&inn){inn=false;g.fillRect(xs,10,X(p[0])-xs,h-40)}});
    g.strokeStyle='#22305a';for(let v=0;v<=ymax;v+=1){g.beginPath();g.moveTo(x0,Y(v));g.lineTo(x1,Y(v));g.stroke();g.fillStyle='#6f7bb0';g.fillText(v,24,Y(v)+4)}
    for(let o=0;o<=3;o++){g.fillText(o?o+'ω₀':'0',Math.min(X(o)-6,x1-22),h-16)}g.fillText('frequency',w/2-20,h-3);
    const line=(j,c,dash)=>{g.strokeStyle=c;g.lineWidth=2;g.setLineDash(dash||[]);g.beginPath();pts.forEach((p,i)=>{const y=Y(Math.min(ymax,p[j]));i?g.lineTo(X(p[0]),y):g.moveTo(X(p[0]),y)});g.stroke();g.setLineDash([]);g.lineWidth=1};
    line(1,'#3fd0ff');line(2,'#ff5c7a');line(3,'#ffb547',[4,4]);
    g.fillStyle='#3fd0ff';g.fillText('n',x1-60,22);g.fillStyle='#ff5c7a';g.fillText('κ',x1-45,22);g.fillStyle='#ffb547';g.fillText('R',x1-30,22);
    const n0=Math.sqrt(E+P),wl=Math.sqrt(1+P/E);
    out.innerHTML=`Below resonance n rises with frequency (normal dispersion); across the peak (width ≈ γ) it falls (anomalous). Shaded: ε₁ &lt; 0, the strongly reflecting band up to ω_L ≈ ${wl.toFixed(2)}ω₀. Static index √ε(0) = <b>${n0.toFixed(3)}</b>; far above resonance n → √ε_∞ = ${Math.sqrt(E).toFixed(2)}.`}
  draw();},
 nbudget(el){
  el.innerHTML='<div class="wt">Absolute index error budget: sample in/out, (n−1)L</div>';
  const L=slider(el,'Sample thickness L',1,30,0.5,10,v=>v+' mm',draw),nn=slider(el,'Index n',1.3,3.6,0.001,1.444,v=>(+v).toFixed(3),draw),
    dL=slider(el,'Length uncertainty δL',0,3.5,0.05,1,v=>{const x=Math.pow(10,v);return x<1000?x.toFixed(x<10?1:0)+' nm':(x/1000).toFixed(2)+' µm'},draw),
    dO=slider(el,'OPD uncertainty δOPD',-1,2,0.05,0.5,v=>Math.pow(10,v).toFixed(Math.pow(10,v)<1?2:1)+' nm',draw),
    dT=slider(el,'Temperature uncertainty δT',0,3,0.05,1,v=>Math.pow(10,v).toFixed(Math.pow(10,v)<10?1:0)+' mK',draw),
    dn=slider(el,'dn/dT at this temperature',0.5,200,0.5,9,v=>(+v).toFixed(1)+'×10⁻⁶ /K',draw),
    th=slider(el,'Sample tilt θ',0,10,0.1,0.5,v=>(+v).toFixed(1)+' mrad',draw),
    gh=slider(el,'Etalon ghost suppression',0,40,1,0,v=>v+' dB',draw),
    dnu=slider(el,'Laser frequency error',0,4,0.05,0,v=>{const x=Math.pow(10,v);return x<1000?x.toFixed(x<10?1:0)+' kHz':(x/1000).toFixed(1)+' MHz'},draw);
  const box=document.createElement('div');el.appendChild(box);
  function draw(){const Lm=L.v*1e-3,n=nn.v,R=((n-1)/(n+1))**2;
    const t=[['Length',(n-1)*Math.pow(10,dL.v)*1e-9/Lm],['OPD',Math.pow(10,dO.v)*1e-9/Lm],['Temperature',dn.v*1e-6*Math.pow(10,dT.v)*1e-3],
      ['Tilt',(n-1)*Math.pow(th.v*1e-3,2)/(2*n)],['Etalon ghost',R*Math.pow(10,-gh.v/20)*1550e-9/(2*Math.PI)/Lm/Math.SQRT2],['Frequency',(n-1)*Math.pow(10,dnu.v)*1e3/193.4e12]];
    const tot=Math.sqrt(t.reduce((a,x)=>a+x[1]*x[1],0));const lg=v=>Math.log10(Math.max(v,1e-12));const xmin=-10,xmax=-3;
    const fmt=v=>{if(v<=0)return '0';const e=Math.floor(Math.log10(v));return (v/Math.pow(10,e)).toFixed(1)+'×10<sup>'+e+'</sup>'};
    const bar=v=>Math.max(0,Math.min(100,100*(lg(v)-xmin)/(xmax-xmin)));const worst=t.reduce((a,b)=>b[1]>a[1]?b:a);
    box.innerHTML=`<div style="display:grid;grid-template-columns:7.5em 1fr 5.5em;gap:4px 8px;align-items:center;margin-top:8px">`+t.map(([k,v])=>`<span class="dim">${k}</span><div style="height:12px;background:#1a2346;border-radius:6px;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;width:${bar(v)}%;background:${v===worst[1]?'#ff5c7a':'#3fd0ff'};border-radius:6px"></div><div style="position:absolute;left:${bar(1e-7)}%;top:-3px;bottom:-3px;border-left:2px dashed #ffb547"></div><div style="position:absolute;left:${bar(1e-6)}%;top:-3px;bottom:-3px;border-left:1px dashed #6f7bb0"></div></div><span style="text-align:right">${fmt(v)}</span>`).join('')+
      `<b>Total (RSS)</b><div style="height:14px;background:#1a2346;border-radius:7px;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;width:${bar(tot)}%;background:${tot<=1e-7?'#36d399':tot<=1e-6?'#ffb547':'#ff5c7a'};border-radius:7px"></div><div style="position:absolute;left:${bar(1e-7)}%;top:-3px;bottom:-3px;border-left:2px dashed #ffb547"></div></div><b style="text-align:right">${fmt(tot)}</b></div>
      <div class="out">Bars on a log scale from 10⁻¹⁰ to 10⁻³; dashed lines mark 10⁻⁷ (gold) and 10⁻⁶. Largest term: <b>${worst[0]}</b>. Uncoated faces: R = ${(100*R).toFixed(1)}% each; the ghost term assumes residual cyclic error averaged as rms. Length uncertainty for 10⁻⁷ at this L: <b>${(1e-7*Lm/(n-1)*1e9).toFixed(1)} nm</b>.</div>`}
  draw();},
 poincare(el){
  el.innerHTML='<div class="wt">Paddles on the Poincaré sphere</div>';const {g,w,h}=mkCanvas(el,250);
  const a1=slider(el,'Paddle 1 (λ/4) angle',0,180,1,20,v=>v+'°',draw),a2=slider(el,'Paddle 2 (λ/2) angle',0,180,1,70,v=>v+'°',draw),a3=slider(el,'Paddle 3 (λ/4) angle',0,180,1,130,v=>v+'°',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  const norm=v=>{const n=Math.hypot(...v);return v.map(x=>x/n)};const S0=norm([0.25,-0.55,0.8]),T=[1,0,0];
  const rot=(v,ax,d)=>{const c=Math.cos(d),s=Math.sin(d),dot=v[0]*ax[0]+v[1]*ax[1]+v[2]*ax[2];const cr=[ax[1]*v[2]-ax[2]*v[1],ax[2]*v[0]-ax[0]*v[2],ax[0]*v[1]-ax[1]*v[0]];return v.map((x,i)=>x*c+cr[i]*s+ax[i]*dot*(1-c))};
  function draw(){const P=[[a1.v,Math.PI/2],[a2.v,Math.PI],[a3.v,Math.PI/2]];let v=S0;const pts=[v];const arcs=[];
    for(const [ang,del] of P){const ax=[Math.cos(2*ang*Math.PI/180),Math.sin(2*ang*Math.PI/180),0];const arc=[];for(let k=0;k<=24;k++)arc.push(rot(v,ax,del*k/24));arcs.push(arc);v=arc[24];pts.push(v)}
    g.clearRect(0,0,w,h);const R=95,cx=w/2-40>110?w/2-40:115,cy=125,el_=0.45,az=0.6;
    const pr=p=>{const x=p[0]*Math.cos(az)-p[1]*Math.sin(az),y=p[0]*Math.sin(az)+p[1]*Math.cos(az),z=p[2];const Y=y*Math.sin(el_)-z*Math.cos(el_);return [cx+R*x,cy+R*Y,y*Math.cos(el_)+z*Math.sin(el_)]};
    g.strokeStyle='#2a3a6a';g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();
    const ring=(f)=>{g.beginPath();for(let k=0;k<=72;k++){const q=pr(f(k/72*2*Math.PI));k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])}g.stroke()};
    g.strokeStyle='#33457a';ring(t=>[Math.cos(t),Math.sin(t),0]);g.strokeStyle='#26355f';ring(t=>[Math.cos(t),0,Math.sin(t)]);
    const cols=['#ff8a3d','#ffd23f','#36d399'];arcs.forEach((a,i)=>{g.strokeStyle=cols[i];g.lineWidth=2.5;g.beginPath();a.forEach((p,k)=>{const q=pr(p);k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1])});g.stroke();g.lineWidth=1});
    const dot=(p,c,r,t)=>{const q=pr(p);g.globalAlpha=q[2]<0?.45:1;g.fillStyle=c;g.beginPath();g.arc(q[0],q[1],r,0,7);g.fill();g.globalAlpha=1;if(t){g.fillStyle=c;g.font='11px system-ui';g.fillText(t,q[0]+7,q[1]-6)}};
    dot([1,0,0],'#6f7bb0',3,'H');dot([0,0,1],'#6f7bb0',3,'R');dot([0,0,-1],'#6f7bb0',3,'L');dot(T,'#3fd0ff',6,'comb');dot(S0,'#ff5c7a',5,'laser in');dot(v,'#36d399',6,'out');
    const ov=(1+v[0]*T[0]+v[1]*T[1]+v[2]*T[2])/2;const dB=10*Math.log10(Math.max(ov,1e-4));
    const bx=w-70;g.fillStyle='#1a2346';g.fillRect(bx,25,30,200);g.fillStyle=ov>.9?'#36d399':ov>.5?'#ffb547':'#ff5c7a';g.fillRect(bx,25+200*(1-ov),30,200*ov);g.fillStyle='#a8b3da';g.font='11px system-ui';g.fillText('beat',bx-1,18);g.fillText((ov*100).toFixed(0)+'%',bx-2,240);
    out.innerHTML=`Each paddle rotates the state around an axis on the equator set by its angle: orange (λ/4), yellow (λ/2), green (λ/4). Beat power ∝ overlap = (1 + ŝ·t̂)/2 = <b>${(ov*100).toFixed(0)}%</b> (${dB.toFixed(1)} dB). Move one paddle at a time to a maximum, then cycle again.`}
  draw();},
 servo(el){
  el.innerHTML='<div class="wt">Phase lock: gain, PI corner, delay → servo bumps</div>';const {g,w,h}=mkCanvas(el,230);
  const ug=slider(el,'Loop bandwidth (unity gain)',3,6.7,0.05,5.3,v=>{const f=Math.pow(10,v);return f>=1e6?(f/1e6).toFixed(2)+' MHz':(f/1e3).toFixed(0)+' kHz'},draw),
        pi=slider(el,'PI corner (0 = off)',0,6,0.05,4,v=>v<1?'off':(Math.pow(10,v)>=1e6?(Math.pow(10,v)/1e6).toFixed(1)+' MHz':(Math.pow(10,v)/1e3).toFixed(1)+' kHz'),draw),
        dl=slider(el,'Loop delay',10,600,5,100,v=>v+' ns',draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){const fu=Math.pow(10,ug.v),fpi=pi.v<1?0:Math.pow(10,pi.v),tau=dl.v*1e-9;
    const G=f=>{const jw=[0,2*Math.PI*f];// complex G = K/(j f) * (1+fpi/(j f)) * e^{-j2πfτ}
      let re=0,im=-1/f;if(fpi){const a=1,b=-fpi/f;const r2=re*a-im*b,i2=re*b+im*a;re=r2;im=i2}
      const ph=-2*Math.PI*f*tau,c=Math.cos(ph),s=Math.sin(ph);const r3=re*c-im*s,i3=re*s+im*c;return [r3,i3]};
    // normalize K so |G(fu)|=1
    const g0=G(fu),K=1/Math.hypot(g0[0],g0[1]);const GK=f=>{const z=G(f);return [K*z[0],K*z[1]]};
    const fmin=100,fmax=1e7,N=300;const fs=[...Array(N)].map((_,i)=>fmin*Math.pow(fmax/fmin,i/(N-1)));
    const free=f=>3e4/(f*f)+1e-12, // free-running laser, ~100 kHz linewidth: S_φ=Δν/(πf²)
      res=f=>{const z=GK(f);const d=Math.hypot(1+z[0],z[1]);return free(f)/(d*d)+1e-13};
    // phase margin
    const pm=180+Math.atan2(g0[1],g0[0])*180/Math.PI;const pmn=((pm%360)+360)%360;const pmd=pmn>180?pmn-360:pmn;
    let peak=0,integ=0;for(let i=1;i<N;i++){const f=fs[i];const z=GK(f);const sens=1/Math.hypot(1+z[0],z[1]);peak=Math.max(peak,20*Math.log10(sens));integ+=res(f)*(fs[i]-fs[i-1])}
    const unstable=pmd<=0;
    g.clearRect(0,0,w,h);g.font='11px system-ui';const X=f=>40+(w-50)*Math.log10(f/fmin)/Math.log10(fmax/fmin),lo=-140,hi=20,Y=d=>10+(h-40)*(hi-d)/(hi-lo);
    g.strokeStyle='#22305a';for(let d=hi;d>=lo;d-=20){g.beginPath();g.moveTo(40,Y(d));g.lineTo(w-10,Y(d));g.stroke();g.fillStyle='#6f7bb0';g.fillText(d,4,Y(d)+4)}
    for(let e=2;e<=7;e++){const x=X(Math.pow(10,e));g.beginPath();g.moveTo(x,10);g.lineTo(x,h-30);g.stroke();g.fillText(['100','1k','10k','100k','1M','10M'][e-2],x-10,h-16)}
    g.fillText('offset (Hz)',w/2-25,h-3);g.save();g.translate(10,h/2+30);g.restore();
    const curve=(fn,c,dash)=>{g.strokeStyle=c;g.lineWidth=2;g.setLineDash(dash||[]);g.beginPath();fs.forEach((f,i)=>{const y=Y(Math.max(lo,Math.min(hi,10*Math.log10(fn(f)/2))));i?g.lineTo(X(f),y):g.moveTo(X(f),y)});g.stroke();g.setLineDash([]);g.lineWidth=1};
    curve(free,'#6f7bb0',[5,4]);if(!unstable)curve(res,'#36d399');
    g.strokeStyle='#ffb547';g.beginPath();g.moveTo(X(fu),10);g.lineTo(X(fu),h-30);g.stroke();g.fillStyle='#ffb547';g.fillText('unity gain',Math.min(X(fu)+3,w-60),22);
    if(unstable){g.fillStyle='#ff5c7a';g.font='bold 16px system-ui';g.fillText('UNSTABLE: loop oscillates',w/2-100,h/2)}
    out.innerHTML=unstable?`<span style="color:#ff5c7a">Phase margin ${pmd.toFixed(0)}°: the delay plus integrators push the phase past −180° at unity gain, so the loop oscillates. Lower the bandwidth, move the PI corner down, or shorten the delay.</span>`
      :`Dashed: free-running laser 𝓛(f). Green: locked. Phase margin <b>${pmd.toFixed(0)}°</b>, noise peaking (servo bump) <b>+${peak.toFixed(1)} dB</b> near the unity-gain frequency. Residual rms phase ≈ <b>${Math.sqrt(integ).toFixed(3)} rad</b> (100 Hz–10 MHz). A PI corner well below unity gain suppresses low-frequency noise more; too close to it eats phase margin and grows the bump.`}
  draw();},
 iq(el){
  el.innerHTML='<div class="wt">IQ demodulation: imbalance → ellipse → phase error</div>';const {g,w,h}=mkCanvas(el,240);
  const ge=slider(el,'Gain imbalance Q/I',0.7,1.3,.01,1.1,v=>v.toFixed(2),draw),qe=slider(el,'Quadrature error',-20,20,.5,8,v=>v+'°',draw),
        oi=slider(el,'DC offset (I)',-0.3,0.3,.01,.1,v=>v.toFixed(2),draw);
  const out=document.createElement('div');out.className='out';el.appendChild(out);
  function draw(){g.clearRect(0,0,w,h);g.font='11px system-ui';const R=80,cx=110,cy=120,d=qe.v*Math.PI/180;
    g.strokeStyle='#2a3a6a';g.beginPath();g.moveTo(cx-100,cy);g.lineTo(cx+100,cy);g.moveTo(cx,cy-100);g.lineTo(cx,cy+100);g.stroke();
    g.strokeStyle='#6f7bb0';g.setLineDash([4,4]);g.beginPath();g.arc(cx,cy,R,0,7);g.stroke();g.setLineDash([]);
    g.strokeStyle='#ffd23f';g.lineWidth=2;g.beginPath();let maxe=0;const errs=[];
    for(let i=0;i<=360;i++){const p=i*Math.PI/180;const I=Math.cos(p)+oi.v,Q=ge.v*Math.sin(p+d);g.lineTo(cx+R*I,cy-R*Q);
      let e=Math.atan2(Q,I)-p;e=Math.atan2(Math.sin(e),Math.cos(e));errs.push(e);maxe=Math.max(maxe,Math.abs(e))}g.stroke();g.lineWidth=1;
    g.fillStyle='#a8b3da';g.fillText('I',cx+92,cy-4);g.fillText('Q',cx+4,cy-92);
    const x0=225,W=w-x0-10,y0=cy;if(W>60){axis(g,x0,x0+W,y0);g.fillText('phase error vs φ',x0,20);g.strokeStyle='#ff5c7a';g.beginPath();
      errs.forEach((e,i)=>g.lineTo(x0+W*i/360,y0-e/(Math.max(maxe,.05))*80));g.stroke()}
    out.innerHTML=`An ideal I/Q pair traces the dashed circle. Imbalance makes it an ellipse, so φ = atan2(Q, I) carries a periodic error of up to <b>${(maxe*1e3).toFixed(1)} mrad</b>. That is ${(maxe/(2*Math.PI)*1550).toFixed(2)} nm of optical path at 1550 nm. A DC offset gives an error once per fringe; gain and quadrature errors give it twice per fringe. A Heydemann ellipse fit removes both.`}
  draw();}
};
/*@SIMS@*/
function widgetOpts(el){const o={};(el.dataset.opts||'').split(/\s+/).filter(Boolean).forEach(kv=>{const [k,v]=kv.split('=');o[k]=isNaN(+v)?v:+v});return o}
function mountWidget(el){if(el.dataset.mounted)return;el.dataset.mounted='1';if(el.dataset.w==='__sim'){try{mountSim(el,simOf(el.dataset.sim),widgetOpts(el))}catch(e){el.textContent='Sim error: '+e.message}return}const f=WIDGETS[el.dataset.w];if(f){try{f(el)}catch(e){el.textContent='Widget error: '+e.message}}else el.innerHTML='<div class="card dim">🧩 This lesson uses the "'+esc(el.dataset.w)+'" simulator, which needs a newer version of Fringe.</div>'}

/* ---------------- boot ---------------- */
window.addEventListener('popstate',()=>{});
window.__fringe={md,parseNum};applyReading();render();
if(S.settings.autoUpd&&appBuild()>0&&Date.now()-(S.settings.updLast||0)>864e5)setTimeout(()=>checkUpdates(true),4000);
if(location.hash==='#demo'&&window.DEMO_MODULE)importText(JSON.stringify(window.DEMO_MODULE));
})();
