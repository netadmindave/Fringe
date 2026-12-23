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
  settings:{goal:150,sound:true,haptic:true},stats:{answered:0,correct:0,bestCombo:0,committee:0,bosses:0,perfect:0}}}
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
function imgSrc(id){for(const k in S.modules){const im=S.modules[k].images;if(im&&im[id])return im[id]}return null}
function md(src,opts){
  opts=opts||{};const M=[];const W=[];
  src=String(src||'').replace(/\$\$([\s\S]+?)\$\$/g,(_,m)=>{M.push(tex(m.trim(),true));return '\u0001'+(M.length-1)+'\u0001'})
    .replace(/\$([^\$\n]+?)\$/g,(_,m)=>{M.push(tex(m,false));return '\u0001'+(M.length-1)+'\u0001'})
    .replace(/\[\[widget:([a-z0-9_-]+)\]\]/gi,(_,w)=>{W.push(w);return '\u0002'+(W.length-1)+'\u0002'})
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
  out=out.replace(/\u0001(\d+)\u0001/g,(_,k)=>M[+k]).replace(/\u0002(\d+)\u0002/g,(_,k)=>`<div class="widget" data-w="${esc(W[+k])}"></div>`);
  if(opts.inline)out=out.replace(/^<p>([\s\S]*)<\/p>$/,'$1');
  return out;
}
const mdi=s=>md(s,{inline:true});

/* ---------------- modules ---------------- */
function validate(m){
  if(!m||typeof m!=='object')throw Error('Not a JSON object');
  if(m.format!=='fringe-module')throw Error('Missing "format": "fringe-module"');
  if(!m.id||!m.title)throw Error('Module needs "id" and "title"');
  if(!Array.isArray(m.units)||!m.units.length)throw Error('Module needs a non-empty "units" array');
  const ids=new Set();
  m.units.forEach((u,ui)=>{
    if(!u.id||!u.title)throw Error(`Unit #${ui+1} needs id and title`);
    u.lessons=u.lessons||[];u.questions=u.questions||[];
    u.questions.forEach((q,qi)=>{
      if(!q.id)q.id=u.id+'-q'+qi;
      if(ids.has(q.id))throw Error('Duplicate question id '+q.id);ids.add(q.id);
      if(!['mcq','tf','numeric','oral','card'].includes(q.type))throw Error(`Question ${q.id}: unknown type "${q.type}"`);
      if(q.type==='mcq'&&(!Array.isArray(q.choices)||typeof q.answer!=='number'))throw Error(`Question ${q.id}: mcq needs choices[] and answer index`);
      if(q.type==='numeric'&&typeof q.answer!=='number')throw Error(`Question ${q.id}: numeric needs numeric answer`);
      if(q.type==='card'&&typeof q.answer!=='string')throw Error(`Question ${q.id}: card needs answer text`);
      if(q.type==='tf'&&typeof q.answer!=='boolean')throw Error(`Question ${q.id}: tf needs boolean answer`);
    });
  });
  return m;
}
function importText(text){
  let m;try{m=validate(JSON.parse(text))}catch(e){toast('Import failed: '+e.message);return false}
  const existed=!!S.modules[m.id];S.modules[m.id]=m;if(!S.order.includes(m.id))S.order.push(m.id);
  award('import');save();toast((existed?'Updated ':'Imported ')+m.title+' ('+m.units.length+' units)');
  go('home',{},true);return true;
}
window.fringeImportText=importText;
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
// Mastery: first correct answer = 70%, each later spaced-review success adds 10% (100% at box 4). Wrong last time = 20%. Unseen = 0. Oral questions are excluded.
function qScore(st){if(!st||!st.n)return 0;if(st.k)return 1;const last=st.l!=null?st.l:(st.c>0?2:0);if(last===0)return .2;return Math.min(1,.6+.1*st.b)}
function unitMastery(mid,u,kind){const qs=autoQs(u,kind);if(!qs.length)return kind?null:0;let s=0;for(const q of qs)s+=isKnown(mid,q)?1:qScore(P(mid,q.id));return s/qs.length}
function moduleMastery(m){if(!m.units.length)return 0;return m.units.reduce((a,u)=>a+unitMastery(m.id,u),0)/m.units.length}
function stars(p){return p>=.9?3:p>=.7?2:p>=.4?1:0}
function lessonDone(mid,uid,lid){return !!S.lessons[mid+'/'+uid+'/'+lid]}
function dueItems(filter){const d=today(),out=[];
  for(const mid of S.order){const m=S.modules[mid];if(!m)continue;for(const u of m.units)for(const q of u.questions){
    const st=P(mid,q.id);if(st&&st.n>0&&st.d<=d&&!isKnown(mid,q)&&(!filter||filter(q)))out.push({mid,u,q,st})}}
  return out}

/* ---------------- router ---------------- */
let route={name:'home',p:{}};const hist=[];
function go(name,p,replace){arranging=false;if(!replace&&route.name!=='quiz')hist.push(route);route={name,p:p||{}};stopTimers();render();scrollTo(0,0)}
let quitOK=false;
function back(){if(route.name==='quiz'&&sess&&!sess.done&&!quitOK){ask('Quit this session? Answers so far are kept.',()=>{quitOK=true;back();quitOK=false},'Quit');return true}
  if(!hist.length){if(route.name!=='home'){route={name:'home',p:{}};render();return true}return false}
  route=hist.pop();stopTimers();render();return true}
window.fringeBack=()=>back();
let timers=[];function stopTimers(){timers.forEach(clearInterval);timers=[]}

function topbar(title,right){return `<div class="top"><button class="back" data-a="back">←</button><div class="title">${title}</div>${right||''}</div>`}
function nav(on){return `<div class="nav"><button data-go="home" class="${on==='home'?'on':''}"><b>🏠</b>Home</button><button data-go="review" class="${on==='review'?'on':''}"><b>🔁</b>Review</button><button data-go="badges" class="${on==='badges'?'on':''}"><b>🏅</b>Badges</button><button data-go="settings" class="${on==='settings'?'on':''}"><b>⚙️</b>Settings</button></div>`}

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
  const due=dueItems(q=>q.type!=='oral').length;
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
  <div style="margin-top:12px"><button class="btn pri" data-go="review">🔁 Review${due?` (${due} due)`:''}</button></div>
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

SCREENS.lesson=({mid,ui,li})=>{
  const m=S.modules[mid],u=m.units[ui],l=u.lessons[li];const done=lessonDone(mid,u.id,l.id);
  const next=li+1<u.lessons.length;
  return `${topbar(esc(l.title))}<div class="lesson">${md(l.body)}</div>
  <div style="height:14px"></div><button class="btn pri" id="done">${done?'✅ Completed':'✔ Complete lesson  +25 XP'}</button><div style="height:8px"></div>
  <div class="grid2"><button class="btn" id="prac">🎯 Practice unit</button><button class="btn" id="next" ${next?'':'disabled'}>Next lesson →</button></div>`;
};
BIND.lesson=({mid,ui,li})=>{
  const m=S.modules[mid],u=m.units[ui],l=u.lessons[li];const k=mid+'/'+u.id+'/'+l.id;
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
function startReview(){const it=shuffle(dueItems(q=>q.type!=='oral')).slice(0,20);
  if(!it.length){go('reviewEmpty',{},route.name==='reviewEmpty');return}newSess('review','Review',it)}
SCREENS.reviewEmpty=()=>`${topbar('Review')}<div class="card empty"><div class="big">🧘</div>Nothing is due right now.<br>Questions return here on a spaced schedule (1, 2, 4, 8, 16, 32 days) as you answer them correctly.</div>${nav('review')}`;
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

function schedule(mid,q,quality){ // quality: 0 wrong,1 partial/hinted,2 right
  const k=mid+'/'+q.id;const st=S.prog[k]||{b:0,d:0,n:0,c:0,s:0};streakOf(st);st.n++;st.l=quality;
  if(quality===2)st.s++;else if(quality===0)st.s=0;
  const newly=!st.k&&st.s>=KNOWN_AT;if(newly)st.k=1;
  if(quality===2){st.b=Math.min(MAXBOX,st.b+1);st.c++}else if(quality===1){st.b=Math.max(1,st.b)}else st.b=1;
  st.d=today()+BOX_DAYS[st.b];S.prog[k]=st;return newly;
}
function gradeXP(q,quality){const d=q.difficulty||1;const base=q.type==='numeric'?15:q.type==='oral'?20:q.type==='card'?8:10;
  return quality===2?base*d:quality===1?Math.round(base*d*.4):0}

SCREENS.quiz=()=>{
  if(!sess)return SCREENS.home();
  if(sess.done)return summaryHTML();
  const it=sess.items[sess.i],q=it.q;const pct=Math.round(100*sess.i/sess.items.length);
  const head=`<div class="qhead"><button class="qx" data-a="back">✕</button><div class="bar"><i style="width:${pct}%"></i></div>
    ${sess.kind==='boss'?`<span class="hearts">${'❤'.repeat(sess.hearts)}${'♡'.repeat(3-sess.hearts)}</span>`:''}<span class="combo">${sess.combo>=2?'🔥'+sess.combo:''}</span></div>`;
  const meta=`<div class="qmeta"><span class="pill">${esc(it.u.icon||'')} ${esc(it.u.title)}</span><span class="pill">${'◆'.repeat(q.difficulty||1)}</span>${q.tags?q.tags.map(t=>`<span class="pill">${esc(t)}</span>`).join(''):''}</div>`;
  let body='';
  if(q.type==='mcq'){if(!it.order)it.order=q.noShuffle?q.choices.map((_,i)=>i):shuffle(q.choices.map((_,i)=>i));
    body=it.order.map(ci=>`<button class="choice" data-c="${ci}">${mdi(q.choices[ci])}</button>`).join('')}
  else if(q.type==='tf')body=`<div class="grid2"><button class="choice" data-c="1" style="text-align:center">True</button><button class="choice" data-c="0" style="text-align:center">False</button></div>`;
  else if(q.type==='numeric')body=`<div class="row"><input class="num" id="ans" inputmode="decimal" autocomplete="off" placeholder="Your answer">${q.unit?`<div style="flex:0 0 auto;font-weight:700" class="muted">${mdi(q.unit)}</div>`:''}</div>
    <div class="keys"><button class="btn sm" data-ins="e">×10ⁿ (e)</button><button class="btn sm" data-ins="-">−</button><button class="btn sm" id="abc">ABC</button><button class="btn sm" id="calc">🧮 Calc</button></div>
    <div class="dim" style="margin:6px 2px">Type 1.94e6 for 1.94×10⁶ · tolerance ±${fmtTol(q)}</div><button class="btn pri" id="sub">Check</button>`;
  else if(q.type==='card')body=`<div class="dim center">Think of your answer, then flip the card.</div><div style="height:10px"></div><button class="btn pri" id="flip">🔄 Show answer</button>`;
  else if(q.type==='oral')body=`<div class="timer" id="clk">0:00</div><div class="dim center">${q.problem?'Work it on paper, then reveal the full solution.':'Answer out loud, then reveal.'}</div><div style="height:10px"></div><button class="btn pri" id="rev">${q.problem?'Reveal worked solution':'Reveal model answer'}</button>`;
  const hint=q.hint?`<div id="hintArea">${it.hinted?`<div class="hint">${md('💡 '+q.hint)}</div>`:`<button class="btn sm ghost" id="hintBtn" style="margin-top:4px">💡 Show hint <span class="dim">(half XP, no box advance)</span></button>`}</div>`:'';
  return `${head}<div class="qcard" id="qc">${meta}<div class="prompt">${md(q.prompt)}</div>${hint}</div><div id="ansArea">${body}</div><div id="fbArea"></div>`;
};
function fmtTol(q){const t=q.tol!=null?q.tol:0.02;return q.atol!=null?q.atol+' abs':(t*100).toFixed(t<.01?1:0)+'%'}
function parseNum(s){s=String(s).trim().replace(/\s/g,'').replace(/,/g,'').replace(/[−–]/g,'-').replace(/[×x\*]10\^?\(?(-?\d+)\)?/i,'e$1').replace(/\^/,'');
  if(!/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(s))return NaN;return parseFloat(s)}
function fmtNum(x){if(x===0)return '0';const a=Math.abs(x);if(a>=1e5||a<1e-3){const e=Math.floor(Math.log10(a));const m=x/Math.pow(10,e);return `${+m.toFixed(3)}\\times10^{${e}}`}return String(+x.toPrecision(4))}

BIND.quiz=()=>{
  if(!sess)return;
  if(sess.done){bindSummary();return}
  const it=sess.items[sess.i],q=it.q;
  const hb=$('#hintBtn');if(hb)hb.onclick=()=>{if(sess.answered)return;it.hinted=true;sess.hints=(sess.hints||0)+1;$('#hintArea').innerHTML=`<div class="hint">${md('💡 '+q.hint)}</div>`;sfx('tick')};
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
  const newlyKnown=schedule(it.mid,q,it.hinted&&quality===2?1:quality);S.stats.answered++;if(newlyKnown)setTimeout(()=>toast('✓ Known — '+KNOWN_AT+' right in a row, it won\'t be asked again'),400);const hb=$('#hintBtn');if(hb)hb.remove();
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
  $('#fbArea').innerHTML=fb+`<button class="btn pri" id="cont">${last?'Finish':'Continue'}</button>`;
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
  o.innerHTML=`<div class="calc"><div class="cdisp"><div class="ctop"><button class="cmode" id="cdeg"></button><span class="ctabs"><button class="ctab on" data-t="fn">f(x)</button><button class="ctab" data-t="cst">Const</button></span></div><div class="cexpr" id="cx"></div><div class="cres" id="cr"></div></div>
    <div class="cgrid cpanel" data-p="fn">${FN.flat().map(key).join('')}</div>
    <div class="cgrid cpanel" data-p="cst" hidden>${CONSTS.map(ckey).join('')}</div>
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
  o.addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(e.target===o){o.remove();return}if(!b)return;const k=b.dataset.k;
    if(done&&isVal(k)){calcExpr='';}done=false;
    if(k==='close'){o.remove();return}
    if(k==='C')calcExpr='';
    else if(k==='⌫'){const t=CTOK.find(t=>calcExpr.endsWith(t))||(calcExpr.endsWith('10^(')?'10^(':null);calcExpr=t?calcExpr.slice(0,-t.length):calcExpr.slice(0,-1)}
    else if(k==='±')toggleSign();
    else if(k==='EE'){if(!/\d$/.test(calcExpr))calcExpr+='1';if(!/E[−-]?\d*$/.test(calcExpr))calcExpr+='E'}
    else if(k==='='){try{const v=calcEval(calcExpr);calcAns=v;calcExpr=calcFmt(v);done=true}catch(err){cr.textContent='Syntax error';return}}
    else{if(k==='10^('&&/[0-9.]$/.test(calcExpr))calcExpr+='×';calcExpr+=k}
    show();sfx('tick')});
  o.querySelector('#cuse').onclick=()=>{try{const v=calcEval(calcExpr);calcAns=v;use(calcFmt(v).replace('E','e'));o.remove()}catch(e){cr.textContent='Syntax error'}};
  show();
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
SCREENS.settings=()=>{
  const mods=S.order.filter(i=>S.modules[i]).map(id=>{const m=S.modules[id];return `<div class="sw"><div><b>${esc(m.icon||'')} ${esc(m.title)}</b><div class="dim">${esc(m.id)} · v${esc(m.moduleVersion||'1')}</div></div><button class="btn sm" data-del="${esc(id)}">Remove</button></div>`}).join('');
  return `${topbar('Settings')}<div class="card">
  <div class="sw"><span>Daily XP goal</span><select id="goal" style="width:120px">${[50,100,150,250,400].map(v=>`<option ${v===S.settings.goal?'selected':''}>${v}</option>`).join('')}</select></div>
  <div class="sw"><span>Sound effects</span><input type="checkbox" id="snd" ${S.settings.sound?'checked':''}></div>
  <div class="sw" style="border:0"><span>Haptics</span><input type="checkbox" id="hap" ${S.settings.haptic?'checked':''}></div></div>
  <h2>Modules</h2><div class="card">${mods||'<div class="dim">None imported.</div>'}</div>
  <h2>Backup</h2><div class="grid2"><button class="btn" id="exp">💾 Export progress</button><button class="btn" id="imp">📂 Restore progress</button></div>
  <h2>Authoring</h2><button class="btn" id="spec">📐 Module format</button>
  <h2>Known questions</h2><div class="card"><div class="dim">A question is marked known after ${KNOWN_AT} correct answers in a row (without a hint) and is left out of practice, review and boss battles.</div><button class="btn" id="unknownAll" style="margin-top:8px">Reset all known (${S.order.filter(i=>S.modules[i]).reduce((a,id)=>a+knownCount(id,S.modules[id].units),0)})</button></div>
  <h2>Danger</h2><button class="btn" id="reset" style="color:var(--bad)">Reset all progress</button>
  <p class="dim center" style="margin-top:18px">Fringe · learning modules are plain JSON files</p>${nav('settings')}`;
};
BIND.settings=()=>{
  $('#goal').onchange=e=>{S.settings.goal=+e.target.value;save()};
  $('#snd').onchange=e=>{S.settings.sound=e.target.checked;save()};
  $('#hap').onchange=e=>{S.settings.haptic=e.target.checked;save()};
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

**Lessons** have \`id\`, \`title\`, \`minutes\` and \`body\`. The body is Markdown (headings, lists, tables, \`>\` callouts) with LaTeX: \`$...$\` inline and \`$$...$$\` display. Embed a built-in simulator with \`[[widget:comb]]\`, \`[[widget:aom]]\`, \`[[widget:mzi]]\`, \`[[widget:iq]]\`, \`[[widget:db]]\`, \`[[widget:alias]]\` or \`[[widget:rbw]]\`.

**Questions** all have \`id\`, \`type\`, \`prompt\`, and optional \`difficulty\` (1–3), \`explain\`, \`hint\`, \`tags\` and \`kind\` (\`"concept"\` or \`"math"\`; if left out, numeric questions count as math and the rest as concepts):
- \`mcq\`: \`choices[]\` plus \`answer\` (0-based index)
- \`tf\`: \`answer\` true or false
- \`numeric\`: \`answer\` number, \`unit\`, plus \`tol\` (relative, default 0.02) or \`atol\` (absolute)
- Optional \`solution\`: a detailed worked solution (Markdown + LaTeX), shown after the answer in place of \`explain\`.
- Figures: put data-URI images in the module's top-level \`images\` object and reference them in Markdown as \`![caption](img:ID)\`.
- \`card\`: flashcard with \`answer\` (Markdown + LaTeX) and optional \`fix\` note; self-graded Didn't know / Shaky / Knew it, counts as a concept question.
- \`oral\`: \`model\` answer, \`keypoints[]\`, \`followups[]\`. These are self-graded in each unit's Oral drill and don't count toward mastery.

Correct answers move a question up a spaced-repetition box (it comes back after 1, 2, 4, 8, 16, then 32 days). A wrong answer drops it back to box 1. A correct answer after a hint keeps its box. Mastery counts a question at 70% after the first correct answer, plus 10% for each later correct review, reaching 100% after three. After ${KNOWN_AT} correct answers in a row (no hint), a question is marked known: it counts as 100% and is skipped by practice, review, oral drills and boss battles. You can reset known questions per unit or in Settings.`;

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
function mountWidget(el){const f=WIDGETS[el.dataset.w];if(f){try{f(el)}catch(e){el.textContent='Widget error: '+e.message}}else el.innerHTML='<div class="dim">Unknown widget "'+esc(el.dataset.w)+'" (update Fringe?)</div>'}

/* ---------------- boot ---------------- */
window.addEventListener('popstate',()=>{});
window.__fringe={md,parseNum};render();
if(location.hash==='#demo'&&window.DEMO_MODULE)importText(JSON.stringify(window.DEMO_MODULE));
})();
