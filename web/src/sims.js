/* ================= Declarative sims (module-defined simulations) =================
   Modules define  "sims": { id: spec }  and embed with  [[sim:id]]  in any Markdown.
   Expressions are parsed by a small safe compiler (no eval). See docs/MODULE_FORMAT.md. */
const SIM_PALETTE=['#3fd0ff','#ff5c7a','#36d399','#ffb547','#a07cff','#ff8a3d','#e8ecff','#6f7bb0'];
let _seed=0x9e3779b9;
function rnd01(){_seed^=_seed<<13;_seed>>>=0;_seed^=_seed>>>17;_seed^=_seed<<5;_seed>>>=0;return (_seed>>>0)/4294967296}
function randn(){let u=0;while(!u)u=rnd01();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*rnd01())}
function erf(x){const s=Math.sign(x);x=Math.abs(x);const t=1/(1+0.3275911*x);const y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);return s*y}
function besselj(n,x){n=Math.round(Math.abs(n));let s=0,term=Math.pow(x/2,n);let f=1;for(let k=1;k<=n;k++)f*=k;term/=f;for(let k=0;k<60;k++){s+=term;term*=-(x*x/4)/((k+1)*(k+1+n));if(Math.abs(term)<1e-16*Math.abs(s))break}return s}
function fact(n){n=Math.round(n);let f=1;for(let k=2;k<=n;k++)f*=k;return f}
const EXPR_CONST={pi:Math.PI,'π':Math.PI,e:Math.E,c:299792458,h:6.62607015e-34,hbar:1.054571817e-34,'ħ':1.054571817e-34,kB:1.380649e-23,qe:1.602176634e-19,
  eps0:8.8541878128e-12,mu0:1.25663706212e-6,NA:6.02214076e23,me:9.1093837015e-31,mp:1.67262192369e-27,Rgas:8.314462618,sigmaSB:5.670374419e-8,g0:9.80665,
  inf:Infinity,true:1,false:0};
const EXPR_FN={sin:Math.sin,cos:Math.cos,tan:Math.tan,asin:Math.asin,acos:Math.acos,atan:Math.atan,atan2:Math.atan2,sinh:Math.sinh,cosh:Math.cosh,tanh:Math.tanh,
  asinh:Math.asinh,acosh:Math.acosh,atanh:Math.atanh,exp:Math.exp,ln:Math.log,log:Math.log10,log10:Math.log10,log2:Math.log2,sqrt:Math.sqrt,cbrt:Math.cbrt,
  abs:Math.abs,sign:Math.sign,floor:Math.floor,ceil:Math.ceil,round:(x,d)=>d?Math.round(x*10**d)/10**d:Math.round(x),trunc:Math.trunc,min:Math.min,max:Math.max,pow:Math.pow,
  hypot:Math.hypot,mod:(a,b)=>((a%b)+b)%b,clamp:(x,a,b)=>Math.min(b,Math.max(a,x)),lerp:(a,b,t)=>a+(b-a)*t,
  rad:x=>x*Math.PI/180,deg:x=>x*180/Math.PI,wrap:p=>{p=((p+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI;return p},
  sinc:x=>x===0?1:Math.sin(Math.PI*x)/(Math.PI*x),step:x=>x>=0?1:0,rect:x=>Math.abs(x)<=.5?1:0,tri:x=>Math.max(0,1-Math.abs(x)),
  sq:x=>Math.sin(x)>=0?1:-1,saw:x=>2*(x/(2*Math.PI)-Math.floor(x/(2*Math.PI)+.5)),
  gauss:(x,mu,s)=>Math.exp(-((x-(mu||0))**2)/(2*(s||1)**2))/((s||1)*Math.sqrt(2*Math.PI)),
  gpk:(x,x0,fwhm)=>Math.exp(-4*Math.LN2*((x-x0)/fwhm)**2),lpk:(x,x0,fwhm)=>1/(1+((x-x0)/(fwhm/2))**2),
  erf,erfc:x=>1-erf(x),besselj,fact,choose:(n,k)=>fact(n)/(fact(k)*fact(n-k)),
  db:x=>10*Math.log10(x),dbv:x=>20*Math.log10(x),undb:x=>10**(x/10),dbm2w:x=>1e-3*10**(x/10),w2dbm:x=>10*Math.log10(x/1e-3),
  rand:()=>rnd01(),randu:(a,b)=>a+(b-a)*rnd01(),randn:(m,s)=>(m||0)+(s==null?1:s)*randn(),
  randarc:a=>a*Math.sin(2*Math.PI*rnd01()),randtri:a=>a*(rnd01()-rnd01()),
  etalonT:(R,phi)=>(1-R)**2/((1-R)**2+4*R*Math.sin(phi/2)**2),
  fresnelRs:(n1,n2,thDeg)=>{const ti=thDeg*Math.PI/180,s=n1*Math.sin(ti)/n2;if(Math.abs(s)>=1)return 1;const tt=Math.asin(s),ci=Math.cos(ti),ct=Math.cos(tt);return ((n1*ci-n2*ct)/(n1*ci+n2*ct))**2},
  fresnelRp:(n1,n2,thDeg)=>{const ti=thDeg*Math.PI/180,s=n1*Math.sin(ti)/n2;if(Math.abs(s)>=1)return 1;const tt=Math.asin(s),ci=Math.cos(ti),ct=Math.cos(tt);return ((n2*ci-n1*ct)/(n2*ci+n1*ct))**2},
  sellmeier:(l,B1,C1,B2,C2,B3,C3)=>{const l2=l*l;let s=1+B1*l2/(l2-C1*C1);if(B2!=null)s+=B2*l2/(l2-C2*C2);if(B3!=null)s+=B3*l2/(l2-C3*C3);return Math.sqrt(s)},
  planck:(l,T)=>2*6.62607015e-34*299792458**2/l**5/(Math.exp(6.62607015e-34*299792458/(l*1.380649e-23*T))-1),
  gbw:(z,w0,lam,n)=>{const zr=Math.PI*w0*w0*(n||1)/lam;return w0*Math.sqrt(1+(z/zr)**2)},gbR:(z,w0,lam,n)=>{const zr=Math.PI*w0*w0*(n||1)/lam;return z===0?Infinity:z*(1+(zr/z)**2)},
  gouy:(z,w0,lam,n)=>Math.atan(z/(Math.PI*w0*w0*(n||1)/lam)),zr:(w0,lam,n)=>Math.PI*w0*w0*(n||1)/lam,
  rss:(...a)=>Math.sqrt(a.reduce((s,x)=>s+x*x,0)),sum2:(...a)=>a.reduce((s,x)=>s+x,0),mean:(...a)=>a.reduce((s,x)=>s+x,0)/a.length};
const SPECIAL_FORMS={sum:1,prod:1,if:1};

function compileExpr(src){
  src=String(src);let i=0;const toks=[];
  const re=/\s*(?:(\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?)|([\p{L}_][\p{L}\p{N}_]*)|(\*\*|<=|>=|==|!=|&&|\|\||[-+*/^(),<>!?:%]))/uy;
  while(i<src.length){re.lastIndex=i;const m=re.exec(src);if(!m){if(/^\s*$/.test(src.slice(i)))break;throw Error('Bad character near "'+src.slice(i,i+8)+'"')}
    i=re.lastIndex;if(m[1]!=null)toks.push({t:'n',v:parseFloat(m[1])});else if(m[2]!=null)toks.push({t:'id',v:m[2]});else toks.push({t:'op',v:m[3]==='**'?'^':m[3]})}
  let p=0;const peek=()=>toks[p],eat=v=>{const t=toks[p];if(!t||t.v!==v)throw Error('Expected "'+v+'" in '+src);p++};
  function expr(){return ternary()}
  function ternary(){const c=or();if(peek()&&peek().v==='?'){p++;const a=ternary();eat(':');const b=ternary();return e=>c(e)?a(e):b(e)}return c}
  function or(){let a=and();while(peek()&&peek().v==='||'){p++;const l=a,r=and();a=e=>(l(e)||r(e))?1:0}return a}
  function and(){let a=cmp();while(peek()&&peek().v==='&&'){p++;const l=a,r=cmp();a=e=>(l(e)&&r(e))?1:0}return a}
  function cmp(){let a=add();while(peek()&&['<','>','<=','>=','==','!='].includes(peek().v)){const o=toks[p++].v,l=a,r=add();
    a={'<':e=>+(l(e)<r(e)),'>':e=>+(l(e)>r(e)),'<=':e=>+(l(e)<=r(e)),'>=':e=>+(l(e)>=r(e)),'==':e=>+(l(e)===r(e)),'!=':e=>+(l(e)!==r(e))}[o]}return a}
  function add(){let a=mul();while(peek()&&(peek().v==='+'||peek().v==='-')){const o=toks[p++].v,l=a,r=mul();a=o==='+'?e=>l(e)+r(e):e=>l(e)-r(e)}return a}
  function mul(){let a=unary();while(peek()&&(peek().v==='*'||peek().v==='/'||peek().v==='%')){const o=toks[p++].v,l=a,r=unary();a=o==='*'?e=>l(e)*r(e):o==='/'?e=>l(e)/r(e):e=>l(e)%r(e)}return a}
  function unary(){const t=peek();if(t&&t.v==='-'){p++;const a=unary();return e=>-a(e)}if(t&&t.v==='+'){p++;return unary()}if(t&&t.v==='!'){p++;const a=unary();return e=>a(e)?0:1}return power()}
  function power(){const b=atom();if(peek()&&peek().v==='^'){p++;const x=unary();return e=>Math.pow(b(e),x(e))}return b}
  function atom(){const t=toks[p++];if(!t)throw Error('Unexpected end of '+src);
    if(t.t==='n'){const v=t.v;return ()=>v}
    if(t.v==='('){const a=expr();eat(')');return a}
    if(t.t==='id'){
      if((t.v==='sum'||t.v==='prod')&&peek()&&peek().v==='('){p++;const vt=toks[p++];if(!vt||vt.t!=='id')throw Error(t.v+'(var, from, to, expr): first argument must be a name');eat(',');
        const lo=expr();eat(',');const hi=expr();eat(',');const body=expr();eat(')');const varName=vt.v,isSum=t.v==='sum';
        return e=>{const a=Math.round(lo(e)),b=Math.round(hi(e));let s=isSum?0:1;const sv=e[varName];for(let k=a;k<=b&&k-a<100000;k++){e[varName]=k;const v=body(e);s=isSum?s+v:s*v}e[varName]=sv;return s}}
      if(peek()&&peek().v==='('){p++;const args=[];if(peek()&&peek().v!==')'){args.push(expr());while(peek()&&peek().v===','){p++;args.push(expr())}}eat(')');
        const name=t.v;
        if(name==='if'){if(args.length!==3)throw Error('if(cond, a, b)');const[c,a,b]=args;return e=>c(e)?a(e):b(e)}
        const f=EXPR_FN[name];if(!f)throw Error('Unknown function '+name+'()');
        if(args.length===0)return ()=>f();if(args.length===1){const a0=args[0];return e=>f(a0(e))}if(args.length===2){const a0=args[0],a1=args[1];return e=>f(a0(e),a1(e))}
        return e=>f(...args.map(a=>a(e)))}
      const name=t.v;
      return e=>{const v=e[name];if(v!==undefined)return v;const k=EXPR_CONST[name];if(k!==undefined)return k;throw Error('Unknown name "'+name+'"')}}
    throw Error('Unexpected "'+t.v+'" in '+src)}
  const f=expr();if(p<toks.length)throw Error('Unexpected "'+toks[p].v+'" in '+src);return f;
}
const _exprCache=new Map();
function cx(src){if(typeof src==='number')return ()=>src;src=String(src);let f=_exprCache.get(src);if(!f){f=compileExpr(src);_exprCache.set(src,f)}return f}
function evalExpr(src,env){return cx(src)(env||{})}
function fmtSig(v,sig){if(v==null||isNaN(v))return '—';if(!isFinite(v))return v>0?'∞':'−∞';sig=sig||4;const a=Math.abs(v);
  if(a!==0&&(a>=1e5||a<1e-3)){const e=Math.floor(Math.log10(a));const m=v/10**e;return (+m.toPrecision(sig))+'×10<sup>'+e+'</sup>'}return String(+v.toPrecision(sig))}
function interp(text,env){return String(text||'').replace(/\{\{([^}|]+)(?:\|(\d+))?\}\}/g,(_,ex,sig)=>{try{return fmtSig(evalExpr(ex,env),+sig||4)}catch(e){return '⚠'+esc(e.message)}})}
function simOf(id){for(const k in S.modules){const d=S.modules[k].sims;if(d&&d[id])return d[id]}return null}

/* ----- tiny plotting kit ----- */
function niceTicks(lo,hi,n){const span=hi-lo;if(!(span>0))return [lo];const raw=span/(n||5),mag=10**Math.floor(Math.log10(raw)),r=raw/mag,st=(r<1.5?1:r<3?2:r<7?5:10)*mag;
  const out=[];for(let v=Math.ceil(lo/st)*st;v<=hi+st*1e-9;v+=st)out.push(Math.abs(v)<st*1e-9?0:v);return out}
function tickLbl(v){const a=Math.abs(v);if(a!==0&&(a>=1e4||a<1e-2)){const e=Math.floor(Math.log10(a)),m=v/10**e;return (Math.abs(m-1)<1e-9?'':(+m.toPrecision(2))+'×')+'10'+String(e).replace(/-/,'⁻').replace(/\d/g,d=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[d])}return String(+v.toPrecision(3))}
function makeAxes(g,w,h,ax){ // ax: {xlo,xhi,ylo,yhi,xlog,ylog,xlabel,ylabel}
  const L=46,R=10,T=10,B=30;const tx=v=>ax.xlog?Math.log10(v):v,ty=v=>ax.ylog?Math.log10(v):v;
  const X=v=>L+(w-L-R)*(tx(v)-tx(ax.xlo))/(tx(ax.xhi)-tx(ax.xlo)),Y=v=>T+(h-T-B)*(1-(ty(v)-ty(ax.ylo))/(ty(ax.yhi)-ty(ax.ylo)));
  g.clearRect(0,0,w,h);g.font='11px system-ui';g.lineWidth=1;
  const ticks=(lo,hi,log)=>log?(()=>{const o=[];for(let k=Math.ceil(Math.log10(lo));k<=Math.floor(Math.log10(hi));k++)o.push(10**k);return o})():niceTicks(lo,hi,5);
  g.strokeStyle='#22305a';g.fillStyle='#6f7bb0';
  ticks(ax.ylo,ax.yhi,ax.ylog).forEach(v=>{const y=Y(v);g.beginPath();g.moveTo(L,y);g.lineTo(w-R,y);g.stroke();g.fillText(tickLbl(v),2,y+4)});
  ticks(ax.xlo,ax.xhi,ax.xlog).forEach(v=>{const x=X(v);g.beginPath();g.moveTo(x,T);g.lineTo(x,h-B);g.stroke();const s=tickLbl(v);g.fillText(s,Math.min(Math.max(x-s.length*3,L-10),w-R-s.length*6),h-B+13)});
  if(ax.xlabel){g.fillStyle='#a8b3da';g.fillText(ax.xlabel,L+(w-L-R)/2-ax.xlabel.length*2.8,h-3)}
  if(ax.ylabel){g.save();g.fillStyle='#a8b3da';g.translate(10,T+(h-T-B)/2+ax.ylabel.length*2.8);g.rotate(-Math.PI/2);g.fillText(ax.ylabel,0,0);g.restore()}
  return {X,Y,L,R,T,B,inside:(x,y)=>x>=L-1&&x<=w-R+1&&y>=T-1&&y<=h-B+1}}
function drawLegend(g,w,items){let x=56,y=20;g.font='11px system-ui';items.forEach(([lab,col])=>{if(!lab)return;const tw=g.measureText(lab).width;if(x+tw+24>w){x=56;y+=14}
  g.fillStyle=col;g.fillRect(x,y-7,10,3);g.fillStyle='#e8ecff';g.fillText(lab,x+14,y-2);x+=tw+28})}
function autoRange(vals,log){const v=vals.filter(x=>isFinite(x)&&(!log||x>0));if(!v.length)return log?[1e-3,1]:[0,1];let lo=Math.min(...v),hi=Math.max(...v);
  if(log){return [10**Math.floor(Math.log10(lo)),10**Math.ceil(Math.log10(hi))]}if(lo===hi){lo-=1;hi+=1}const pad=(hi-lo)*.06;return [lo-pad,hi+pad]}
function polyline(g,pts,col,width,dash,box){g.strokeStyle=col;g.lineWidth=width||2;g.setLineDash(dash||[]);g.beginPath();let pen=false;
  for(const [x,y] of pts){if(!isFinite(x)||!isFinite(y)){pen=false;continue}const cy=Math.max(box.T-2,Math.min(box.hB+2,y));if(!pen){g.moveTo(x,cy);pen=true}else g.lineTo(x,cy)}g.stroke();g.setLineDash([]);g.lineWidth=1}

/* ----- complex helpers for the thin-film stack ----- */
const C=(re,im)=>({re,im:im||0}),cadd=(a,b)=>C(a.re+b.re,a.im+b.im),csub=(a,b)=>C(a.re-b.re,a.im-b.im),cmul=(a,b)=>C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re),
  cdiv=(a,b)=>{const d=b.re*b.re+b.im*b.im;return C((a.re*b.re+a.im*b.im)/d,(a.im*b.re-a.re*b.im)/d)},cabs2=a=>a.re*a.re+a.im*a.im,
  cexp=a=>{const m=Math.exp(a.re);return C(m*Math.cos(a.im),m*Math.sin(a.im))},csqrt=a=>{const r=Math.hypot(a.re,a.im),re=Math.sqrt((r+a.re)/2),im=Math.sign(a.im||1)*Math.sqrt(Math.max(0,(r-a.re)/2));return C(re,im)};
function tmm(ns,ds,lam,thDeg,pol){ // ns: complex indices [n0, layers..., nsub], ds: layer thicknesses (same unit as lam)
  const s0=C(ns[0].re*Math.sin(thDeg*Math.PI/180),0);const cosT=ns.map(n=>csqrt(csub(C(1),cmul(cdiv(s0,n),cdiv(s0,n)))));
  const eta=ns.map((n,i)=>pol==='p'?cdiv(n,cosT[i]):cmul(n,cosT[i]));
  let M=[[C(1),C(0)],[C(0),C(1)]];
  for(let j=1;j<ns.length-1;j++){const d=cmul(C(2*Math.PI*ds[j-1]/lam),cmul(ns[j],cosT[j]));const cs=C(Math.cos(d.re)*Math.cosh(d.im),-Math.sin(d.re)*Math.sinh(d.im)),sn=C(Math.sin(d.re)*Math.cosh(d.im),Math.cos(d.re)*Math.sinh(d.im));
    const iS=C(-sn.im,sn.re);const A=[[cs,cdiv(iS,eta[j])],[cmul(iS,eta[j]),cs]];
    M=[[cadd(cmul(M[0][0],A[0][0]),cmul(M[0][1],A[1][0])),cadd(cmul(M[0][0],A[0][1]),cmul(M[0][1],A[1][1]))],[cadd(cmul(M[1][0],A[0][0]),cmul(M[1][1],A[1][0])),cadd(cmul(M[1][0],A[0][1]),cmul(M[1][1],A[1][1]))]]}
  const e0=eta[0],es=eta[ns.length-1];const B=cadd(M[0][0],cmul(M[0][1],es)),Cc=cadd(M[1][0],cmul(M[1][1],es));
  const r=cdiv(csub(cmul(e0,B),Cc),cadd(cmul(e0,B),Cc));const den=cadd(cmul(e0,B),Cc);const R=cabs2(r);const T=4*e0.re*es.re/cabs2(den);return {R,T,A:Math.max(0,1-R-T),phase:Math.atan2(r.im,r.re)}}

function fftMag(re){const N=re.length;const im=new Float64Array(N);const x=Float64Array.from(re);
  for(let i=1,j=0;i<N;i++){let b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[x[i],x[j]]=[x[j],x[i]]}}
  for(let len=2;len<=N;len<<=1){const a=-2*Math.PI/len;for(let i=0;i<N;i+=len)for(let k=0;k<len/2;k++){const c=Math.cos(a*k),s=Math.sin(a*k);const ur=x[i+k],ui=im[i+k];const vr=x[i+k+len/2]*c-im[i+k+len/2]*s,vi=x[i+k+len/2]*s+im[i+k+len/2]*c;x[i+k]=ur+vr;im[i+k]=ui+vi;x[i+k+len/2]=ur-vr;im[i+k+len/2]=ui-vi}}
  const out=[];for(let k=0;k<=N/2;k++)out.push(Math.hypot(x[k],im[k])*(k===0||k===N/2?1:2)/N);return out}
function cmap(t,name){t=Math.max(0,Math.min(1,t));if(name==='gray'){const v=Math.round(255*t);return [v,v,v]}
  if(name==='phase'){const a=2*Math.PI*t;return [128+127*Math.cos(a),128+127*Math.cos(a-2.094),128+127*Math.cos(a+2.094)].map(Math.round)}
  const st=[[13,8,135],[84,2,163],[139,10,165],[185,50,137],[219,92,104],[244,136,73],[254,188,43],[240,249,33]];const f=t*(st.length-1),k=Math.min(st.length-2,Math.floor(f)),u=f-k;
  return st[k].map((v,i)=>Math.round(v+(st[k+1][i]-v)*u))}

/* ----- the sim widget ----- */
function mountSim(el,spec,over){over=over||{};
  if(!spec){el.innerHTML='<div class="dim">Missing sim "'+esc(el.dataset.sim)+'"</div>';return}
  el.innerHTML=spec.title?`<div class="wt">${mdi(spec.title)}</div>`:'';
  const P={};const ctr=[];let tVal=spec.animate?evalExpr(spec.animate.min||0,{}):0,playing=false,raf=0;
  const plots=(spec.plots||[]).map(pl=>{const box=document.createElement('div');el.appendChild(box);if(pl.title){const t=document.createElement('div');t.className='dim';t.style.margin='6px 0 2px';t.innerHTML=mdi(pl.title);box.appendChild(t)}
    return {pl,box,cv:pl.type==='bars'?null:mkCanvas(box,pl.height||(pl.type==='map'?240:220))}});
  if(spec.animate){const row=document.createElement('div');row.className='row';row.style.gap='8px';row.style.margin='6px 0';
    const b=document.createElement('button');b.className='btn sm';b.textContent='▶ Play';const r=document.createElement('button');r.className='btn sm';r.textContent='⟲ Reset';row.append(b,r);el.appendChild(row);
    const A=spec.animate;let last=0;const loop=ts=>{if(!playing)return;if(!document.body.contains(el)){playing=false;return}const dt=last?(ts-last)/1000:0;last=ts;
      tVal+=dt*(A.speed||1);const mx=evalExpr(A.max==null?10:A.max,P);if(tVal>mx){if(A.loop===false){tVal=mx;playing=false;b.textContent='▶ Play'}else tVal=evalExpr(A.min||0,P)}draw();raf=requestAnimationFrame(loop)};
    b.onclick=()=>{playing=!playing;b.textContent=playing?'⏸ Pause':'▶ Play';last=0;if(playing)raf=requestAnimationFrame(loop)};r.onclick=()=>{tVal=evalExpr(A.min||0,P);draw()}}
  (spec.params||[]).forEach(pa=>{
    if(pa.type==='select'){const l=document.createElement('label');l.textContent=(pa.label||pa.id)+': ';const s=document.createElement('select');s.className='inp';
      (pa.options||[]).forEach((o,i)=>{const op=document.createElement('option');op.value=i;op.textContent=Array.isArray(o)?o[0]:o.label;s.appendChild(op)});
      const val=i=>{const o=pa.options[i];return +(Array.isArray(o)?o[1]:o.value)};const want=over[pa.id]!=null?over[pa.id]:pa.value;let idx=Math.max(0,(pa.options||[]).findIndex(o=>(Array.isArray(o)?o[1]:o.value)==want));s.value=idx;P[pa.id]=val(idx);
      s.onchange=()=>{P[pa.id]=val(+s.value);draw()};l.appendChild(s);el.appendChild(l);return}
    if(pa.type==='toggle'){const l=document.createElement('label');l.className='row';l.style.gap='8px';const c=document.createElement('input');c.type='checkbox';c.checked=over[pa.id]!=null?!!+over[pa.id]:!!pa.value;P[pa.id]=c.checked?1:0;
      c.onchange=()=>{P[pa.id]=c.checked?1:0;draw()};l.append(c,document.createTextNode(pa.label||pa.id));el.appendChild(l);return}
    const lg=!!pa.log,mn=+pa.min,mx=+pa.max,v0=over[pa.id]!=null?Math.min(mx,Math.max(mn,+over[pa.id])):pa.value!=null?+pa.value:(lg?Math.sqrt(mn*mx):(mn+mx)/2);
    const toS=v=>lg?Math.log10(v):v,fromS=s=>lg?10**s:s;P[pa.id]=v0;
    const fmt=v=>fmtSig(v,pa.sig||3).replace(/<sup>/,'^').replace(/<\/sup>/,'')+(pa.unit?' '+pa.unit:'');
    const sl=slider(el,pa.label||pa.id,toS(mn),toS(mx),pa.step&&!lg?pa.step:(toS(mx)-toS(mn))/400,toS(v0),s=>fmt(fromS(s)),()=>{P[pa.id]=fromS(sl.v);draw()});ctr.push(sl)});
  const ro=document.createElement('div');ro.className='simro';el.appendChild(ro);const note=document.createElement('div');note.className='out';el.appendChild(note);
  const varsList=Object.entries(spec.vars||{});
  const envWith=extra=>{const e=Object.assign({},P,{t:tVal},extra);if(spec.animate&&spec.animate.id)e[spec.animate.id]=tVal;for(const [k,ex] of varsList){e[k]=cx(ex)(e)}return e};
  function drawPlot(o){const {pl,box,cv}=o;const base=envWith({});
    if(pl.type==='bars'){const items=(pl.items||[]).map((it,i)=>({lab:it.label,v:Math.abs(cx(it.value)(base)),col:it.color||'#3fd0ff'}));
      let tot=null;if(pl.total==='rss')tot=Math.sqrt(items.reduce((a,b)=>a+b.v*b.v,0));else if(pl.total==='sum')tot=items.reduce((a,b)=>a+b.v,0);
      const lg=pl.log!==false;const all=items.map(x=>x.v).concat(tot!=null?[tot]:[],(pl.refs||[]).map(r=>cx(r.value)(base)));const mxv=Math.max(...all.filter(isFinite),1e-30);
      const lo=pl.min!=null?cx(pl.min)(base):(lg?10**Math.floor(Math.log10(Math.min(...all.filter(x=>x>0))||1e-12)):0),hi=pl.max!=null?cx(pl.max)(base):(lg?10**Math.ceil(Math.log10(mxv)):mxv*1.1);
      const pos=v=>lg?Math.max(0,Math.min(100,100*(Math.log10(Math.max(v,1e-300))-Math.log10(lo))/(Math.log10(hi)-Math.log10(lo)))):Math.max(0,Math.min(100,100*(v-lo)/(hi-lo)));
      const worst=items.reduce((a,b)=>b.v>a.v?b:a,{v:-1});const refl=(pl.refs||[]).map(r=>`<div style="position:absolute;left:${pos(cx(r.value)(base))}%;top:-3px;bottom:-3px;border-left:2px dashed #ffb547" title="${esc(r.label||'')}"></div>`).join('');
      const row=(lab,v,col,bold)=>`<span class="${bold?'':'dim'}">${bold?'<b>'+mdi(lab)+'</b>':mdi(lab)}</span><div style="height:12px;background:#1a2346;border-radius:6px;position:relative"><div style="position:absolute;left:0;top:0;bottom:0;width:${pos(v)}%;background:${col};border-radius:6px"></div>${refl}</div><span style="text-align:right">${fmtSig(v,2)}</span>`;
      box.querySelector('.bars')?.remove();const d=document.createElement('div');d.className='bars';d.style.cssText='display:grid;grid-template-columns:minmax(6em,auto) 1fr 5em;gap:4px 8px;align-items:center;margin-top:6px';
      d.innerHTML=items.map(x=>row(x.lab,x.v,x===worst&&pl.highlight!==false?'#ff5c7a':x.col)).join('')+(tot!=null?row(pl.total==='rss'?'Total (RSS)':'Total',tot,'#36d399',true):'')+
        ((pl.refs||[]).length?`<span></span><span class="dim" style="font-size:.8rem">dashed: ${(pl.refs||[]).map(r=>esc(r.label||fmtSig(cx(r.value)(base),2))).join(', ')}</span><span></span>`:'');box.appendChild(d);return}
    const {g,w,h}=cv;const series=[];let xlo,xhi,ylo,yhi;const xs=pl.x||{},ys=pl.y||{};
    if(pl.type==='line'||!pl.type){const xv=xs.var||'x',n=Math.min(2000,xs.n||300);xlo=cx(xs.min==null?0:xs.min)(base);xhi=cx(xs.max==null?1:xs.max)(base);
      const grid=[];for(let i=0;i<n;i++){const u=i/(n-1);grid.push(xs.log?xlo*(xhi/xlo)**u:xlo+(xhi-xlo)*u)}
      (pl.series||[]).forEach((s,k)=>{const f=cx(s.y);const pts=grid.map(x=>{const e=envWith({[xv]:x});let y;try{y=f(e)}catch(err){y=NaN}return [x,y]});series.push({pts,s,col:s.color||SIM_PALETTE[k%8]})});
      (pl.data||[]).forEach((d,k)=>series.push({pts:d.x.map((x,i)=>[x,d.y[i]]),s:Object.assign({points:true},d),col:d.color||SIM_PALETTE[(k+3)%8]}))}
    else if(pl.type==='param'){const sv=(pl.s&&pl.s.var)||'s',n=Math.min(4000,(pl.s&&pl.s.n)||400);const a=cx(pl.s&&pl.s.min!=null?pl.s.min:0)(base),b=cx(pl.s&&pl.s.max!=null?pl.s.max:2*Math.PI)(base);
      (pl.series||[]).forEach((s,k)=>{const fx=cx(s.x),fy=cx(s.y);const pts=[];for(let i=0;i<n;i++){const e=envWith({[sv]:a+(b-a)*i/(n-1)});pts.push([fx(e),fy(e)])}series.push({pts,s,col:s.color||SIM_PALETTE[k%8]})})}
    else if(pl.type==='ode'){const T=pl.t||{};const tv=T.var||'t',n=Math.min(4000,T.n||400);xlo=cx(T.min==null?0:T.min)(base);xhi=cx(T.max==null?10:T.max)(base);
      const st=Object.keys(pl.state||{});const der=st.map(k=>cx(pl.deriv[k]));let y=st.map(k=>cx(pl.state[k])(base));const sub=pl.substeps||8;const dt=(xhi-xlo)/(n-1)/sub;
      const F=(t,yv)=>{const e=envWith({[tv]:t});st.forEach((k,i)=>e[k]=yv[i]);for(const [k,ex] of varsList)e[k]=cx(ex)(e);return der.map(d=>d(e))};
      const rows=[];let t=xlo;for(let i=0;i<n;i++){rows.push([t,y.slice()]);for(let s=0;s<sub;s++){const k1=F(t,y),k2=F(t+dt/2,y.map((v,j)=>v+dt/2*k1[j])),k3=F(t+dt/2,y.map((v,j)=>v+dt/2*k2[j])),k4=F(t+dt,y.map((v,j)=>v+dt*k3[j]));y=y.map((v,j)=>v+dt/6*(k1[j]+2*k2[j]+2*k3[j]+k4[j]));t+=dt}}
      (pl.series||st.map(k=>({y:k,label:k}))).forEach((s,k)=>{const f=cx(s.y);series.push({pts:rows.map(([t,yv])=>{const e=envWith({[tv]:t});st.forEach((kk,i)=>e[kk]=yv[i]);return [t,f(e)]}),s,col:s.color||SIM_PALETTE[k%8]})});
      o.last=rows.length?Object.fromEntries(st.map((k,i)=>[k,rows[rows.length-1][1][i]])):{}}
    else if(pl.type==='fft'){const N=Math.min(8192,2**Math.round(Math.log2(cx(pl.N||1024)(base))));const fs=cx(pl.fs)(base);const f=cx(pl.signal);const tv=pl.tvar||'t';
      const sig=[];for(let i=0;i<N;i++)sig.push(f(envWith({[tv]:i/fs})));let win=pl.window||'hann';if(!['hann','rect','flattop'].includes(win))win=['hann','rect','flattop'][Math.round(cx(win)(base))]||'hann';const wv=i=>win==='rect'?1:win==='flattop'?(1-1.93*Math.cos(2*Math.PI*i/(N-1))+1.29*Math.cos(4*Math.PI*i/(N-1))-.388*Math.cos(6*Math.PI*i/(N-1))+.028*Math.cos(8*Math.PI*i/(N-1)))/4.636*1.0:0.5-0.5*Math.cos(2*Math.PI*i/(N-1));
      const cg=sig.reduce((a,_,i)=>a+wv(i),0)/N;const mag=fftMag(sig.map((v,i)=>v*wv(i)/cg));const df=fs/N;
      if(pl.show==='time'){xlo=0;xhi=(pl.tmax!=null?cx(pl.tmax)(base):N/fs);series.push({pts:sig.map((v,i)=>[i/fs,v]).filter(p=>p[0]<=xhi),s:{label:'signal'},col:SIM_PALETTE[0]})}
      else{xlo=0;xhi=pl.fmax!=null?cx(pl.fmax)(base):fs/2;const db=pl.db!==false;series.push({pts:mag.map((m,k)=>[k*df,db?20*Math.log10(Math.max(m,1e-12)):m]).filter(p=>p[0]<=xhi),s:{label:pl.label||'spectrum'},col:SIM_PALETTE[0]});
        if(db&&ys.min==null){ylo=-120;yhi=10}}}
    else if(pl.type==='hist'){const N=Math.min(50000,cx(pl.N||5000)(base));const f=cx(pl.expr);const v=[];for(let i=0;i<N;i++)v.push(f(envWith({})));v.sort((a,b)=>a-b);
      const mean=v.reduce((a,b)=>a+b,0)/N,sd=Math.sqrt(v.reduce((a,b)=>a+(b-mean)**2,0)/(N-1)),q=p=>v[Math.min(N-1,Math.max(0,Math.round(p*(N-1))))];
      xlo=xs.min!=null?cx(xs.min)(base):q(.001);xhi=xs.max!=null?cx(xs.max)(base):q(.999);if(xlo===xhi){xlo-=1;xhi+=1}const nb=pl.bins||50;const bins=new Array(nb).fill(0);v.forEach(x=>{const k=Math.floor((x-xlo)/(xhi-xlo)*nb);if(k>=0&&k<nb)bins[k]++});
      o.stats={mean,sd,lo:q(.025),hi:q(.975),median:q(.5)};ylo=0;yhi=Math.max(...bins)*1.1;const bw=(xhi-xlo)/nb;series.push({bars:bins.map((c,k)=>[xlo+k*bw,c,bw]),s:{label:pl.label||'samples'},col:SIM_PALETTE[0]})}
    else if(pl.type==='stack'){const lv=xs.var||'lambda',n=Math.min(1500,xs.n||400);xlo=cx(xs.min==null?400:xs.min)(base);xhi=cx(xs.max==null?1600:xs.max)(base);
      const comp=(spec,e)=>C(cx(spec.n)(e),spec.k!=null?cx(spec.k)(e):0);const pts={R:[],T:[]};
      for(let i=0;i<n;i++){const lam=xlo+(xhi-xlo)*i/(n-1);const e=envWith({[lv]:lam});const layers=[];(pl.layers||[]).forEach(L=>{const rep=L.repeat?Math.round(cx(L.repeat)(e)):1;for(let r=0;r<rep;r++)(L.group||[L]).forEach(Ly=>layers.push(Ly))});
        const ns=[comp(pl.incident||{n:1},e),...layers.map(L=>comp(L,e)),comp(pl.substrate||{n:1.5},e)],ds=layers.map(L=>cx(L.d)(e));const th=pl.angle!=null?cx(pl.angle)(e):0;
        const pol=pl.pol!=null?(cx(pl.pol)(e)?'p':'s'):'s';let r=tmm(ns,ds,lam,th,pol);if(pl.pol==='avg'){const r2=tmm(ns,ds,lam,th,'p'),r1=tmm(ns,ds,lam,th,'s');r={R:(r1.R+r2.R)/2,T:(r1.T+r2.T)/2}}
        pts.R.push([lam,r.R]);pts.T.push([lam,r.T])}
      const show=pl.show||['R'];if(show.includes('R'))series.push({pts:pts.R,s:{label:'R'},col:SIM_PALETTE[0]});if(show.includes('T'))series.push({pts:pts.T,s:{label:'T'},col:SIM_PALETTE[2]});
      if(ys.min==null&&!ys.log){ylo=0;yhi=pl.ymax!=null?cx(pl.ymax)(base):1}}
    else if(pl.type==='rays'){const els=(pl.elements||[]).map(E=>({type:E.type||'lens',z:cx(E.z)(base),f:E.f!=null?cx(E.f)(base):Infinity,h:E.h!=null?cx(E.h)(base):null,label:E.label}));
      const obj=pl.object||{};const z0=cx(obj.z||0)(base),h0=cx(obj.h==null?1:obj.h)(base);const zend=cx(pl.zmax!=null?pl.zmax:(els.length?Math.max(...els.map(e=>e.z))*1.6+1:10))(base);
      const nr=pl.rays||7;const ang=cx(pl.spread!=null?pl.spread:0.1)(base);const rays=[];
      for(const y0 of [0,h0]){for(let k=0;k<nr;k++){let y=y0,u=ang*(2*k/(nr-1)-1),z=z0;const pts=[[z,y]];let blocked=false;
        for(const E of els){y+=u*(E.z-z);z=E.z;pts.push([z,y]);if(E.h!=null&&Math.abs(y)>E.h){blocked=true;break}if(E.type==='lens'||E.type==='mirror')u-=y/E.f}
        if(!blocked){y+=u*(zend-z);pts.push([zend,y])}rays.push({pts,col:y0===0?SIM_PALETTE[0]:SIM_PALETTE[3]})}}
      // paraxial image of the top point via ABCD
      let A=1,B=0,Cm=0,D=1;let zp=z0;for(const E of els){const d=E.z-zp;[A,B,Cm,D]=[A+d*Cm,B+d*D,Cm,D];if(E.type==='lens'){[A,B,Cm,D]=[A,B,Cm-A/E.f,D-B/E.f]}zp=E.z}
      const zi=zp+(-B/D);o.optics={A,B,C:Cm,D,zImage:zi,mag:1/D,efl:Cm?-1/Cm:Infinity};
      xlo=Math.min(z0,...els.map(e=>e.z))-0.05*(zend-z0);xhi=zend;const ymax=Math.max(Math.abs(h0)*1.6,...rays.flatMap(r=>r.pts.map(p=>Math.abs(p[1]))).filter(isFinite).map(v=>Math.min(v,Math.abs(h0)*4+1)));
      ylo=-ymax;yhi=ymax;rays.forEach(r=>series.push({pts:r.pts,s:{width:1.2},col:r.col}));o.els=els;o.obj={z0,h0}}
    else if(pl.type==='map'){const xv=xs.var||'x',yv=ys.var||'y',n=Math.min(200,pl.n||80);const x0=cx(xs.min==null?-1:xs.min)(base),x1=cx(xs.max==null?1:xs.max)(base),y0=cx(ys.min==null?-1:ys.min)(base),y1=cx(ys.max==null?1:ys.max)(base);
      const f=cx(pl.z);const Z=[];let zlo=Infinity,zhi=-Infinity;for(let j=0;j<n;j++){const row=[];for(let i=0;i<n;i++){const z=f(envWith({[xv]:x0+(x1-x0)*(i+.5)/n,[yv]:y1-(y1-y0)*(j+.5)/n}));row.push(z);if(isFinite(z)){zlo=Math.min(zlo,z);zhi=Math.max(zhi,z)}}Z.push(row)}
      if(pl.zmin!=null)zlo=cx(pl.zmin)(base);if(pl.zmax!=null)zhi=cx(pl.zmax)(base);const box2=makeAxes(g,w,h,{xlo:x0,xhi:x1,ylo:y0,yhi:y1,xlabel:xs.label,ylabel:ys.label});
      const pw=w-box2.L-box2.R,ph=h-box2.T-box2.B;const img=g.createImageData(n,n);Z.forEach((row,j)=>row.forEach((z,i)=>{const c=cmap((z-zlo)/(zhi-zlo||1),pl.cmap);const k=4*(j*n+i);img.data[k]=c[0];img.data[k+1]=c[1];img.data[k+2]=c[2];img.data[k+3]=255}));
      const tmp=document.createElement('canvas');tmp.width=n;tmp.height=n;tmp.getContext('2d').putImageData(img,0,0);g.imageSmoothingEnabled=true;g.drawImage(tmp,box2.L,box2.T,pw,ph);
      g.fillStyle='#a8b3da';g.font='11px system-ui';g.fillText(`${fmtSig(zlo,3).replace(/<\/?sup>/g,'')} … ${fmtSig(zhi,3).replace(/<\/?sup>/g,'')}`,box2.L+4,box2.T+12);return}
    // generic axes + series drawing
    const allX=series.flatMap(s=>s.bars?s.bars.map(b=>b[0]):s.pts.map(p=>p[0])),allY=series.flatMap(s=>s.bars?s.bars.map(b=>b[1]):s.pts.map(p=>p[1]));
    if(xlo==null){[xlo,xhi]=autoRange(allX,xs.log)}if(xs.min!=null&&pl.type!=='line'&&pl.type!=='ode'&&pl.type!=='hist'&&pl.type!=='stack')xlo=cx(xs.min)(base);if(xs.max!=null&&pl.type!=='line'&&pl.type!=='ode'&&pl.type!=='hist'&&pl.type!=='stack')xhi=cx(xs.max)(base);
    if(ys.min!=null)ylo=cx(ys.min)(base);if(ys.max!=null)yhi=cx(ys.max)(base);if(ylo==null||yhi==null){const [a,b]=autoRange(allY,ys.log);if(ylo==null)ylo=a;if(yhi==null)yhi=b}
    if(pl.equal){const cxm=(xlo+xhi)/2,cym=(ylo+yhi)/2,sx=(xhi-xlo),sy=(yhi-ylo),r=(w-56)/(h-40);if(sx/sy<r){const nx=sy*r;xlo=cxm-nx/2;xhi=cxm+nx/2}else{const ny=sx/r;ylo=cym-ny/2;yhi=cym+ny/2}}
    const box2=makeAxes(g,w,h,{xlo,xhi,ylo,yhi,xlog:xs.log,ylog:ys.log,xlabel:xs.label||(pl.type==='fft'?(pl.show==='time'?'time':'frequency'):pl.type==='stack'?'wavelength':pl.type==='rays'?'z':''),ylabel:ys.label||(pl.type==='fft'&&pl.show!=='time'&&pl.db!==false?'dB':'')});
    const B2={T:box2.T,hB:h-box2.B};
    if(pl.type==='rays'){g.strokeStyle='#33457a';g.beginPath();g.moveTo(box2.X(xlo),box2.Y(0));g.lineTo(box2.X(xhi),box2.Y(0));g.stroke();
      o.els.forEach(E=>{const x=box2.X(E.z);g.strokeStyle=E.type==='aperture'?'#ff5c7a':E.type==='screen'?'#36d399':'#a07cff';g.lineWidth=E.type==='lens'?3:2;g.beginPath();
        const hh=E.h!=null?E.h:(yhi*0.85);g.moveTo(x,box2.Y(hh));g.lineTo(x,box2.Y(-hh));g.stroke();g.lineWidth=1;if(E.label){g.fillStyle='#a8b3da';g.fillText(E.label,x+3,box2.Y(yhi)+12)}});
      g.strokeStyle='#ffb547';g.lineWidth=2;g.beginPath();g.moveTo(box2.X(o.obj.z0),box2.Y(0));g.lineTo(box2.X(o.obj.z0),box2.Y(o.obj.h0));g.stroke();g.lineWidth=1}
    series.forEach(sr=>{if(sr.bars){g.fillStyle=sr.col+'aa';sr.bars.forEach(([x,c,bw])=>{const X0=box2.X(x),X1=box2.X(x+bw);g.fillRect(X0,box2.Y(c),Math.max(1,X1-X0-1),box2.Y(0)-box2.Y(c))});return}
      const P2=sr.pts.map(([x,y])=>[box2.X(x),ys.log&&y<=0?NaN:box2.Y(y)]);
      if(sr.s.points){g.fillStyle=sr.col;P2.forEach(([x,y])=>{if(isFinite(x)&&isFinite(y)){g.beginPath();g.arc(x,y,3,0,7);g.fill()}})}else polyline(g,P2,sr.col,sr.s.width,sr.s.dash,B2)});
    (pl.markers||[]).forEach((m,k)=>{const mv=cx(m.x)(base);if(!isFinite(mv)||mv<Math.min(xlo,xhi)||mv>Math.max(xlo,xhi))return;const x=box2.X(mv);g.strokeStyle=m.color||'#ffb547';g.setLineDash([4,4]);g.beginPath();g.moveTo(x,box2.T);g.lineTo(x,h-box2.B);g.stroke();g.setLineDash([]);if(m.label){g.fillStyle=m.color||'#ffb547';g.fillText(m.label,Math.min(x+3,w-60),box2.T+12+12*k)}});
    (pl.hlines||[]).forEach(m=>{const y=box2.Y(cx(m.y)(base));if(!isFinite(y))return;g.strokeStyle=m.color||'#6f7bb0';g.setLineDash([4,4]);g.beginPath();g.moveTo(box2.L,y);g.lineTo(w-box2.R,y);g.stroke();g.setLineDash([]);if(m.label){g.fillStyle=m.color||'#a8b3da';g.fillText(m.label,box2.L+4,y-3)}});
    (pl.points||[]).forEach(m=>{const x=box2.X(cx(m.x)(base)),y=box2.Y(cx(m.y)(base));if(!isFinite(x)||!isFinite(y))return;g.fillStyle=m.color||'#36d399';g.beginPath();g.arc(x,y,m.r||5,0,7);g.fill();if(m.label){g.fillText(m.label,x+7,y-6)}});
    if(pl.legend!==false){const items=series.filter(s=>s.s.label).map(s=>[s.s.label,s.col]);if(items.length>1||pl.legend)drawLegend(g,w,items)}
    if(pl.type==='hist'&&o.stats){g.fillStyle='#e8ecff';g.font='11px system-ui';const s=o.stats;g.fillText(`mean ${fmtSig(s.mean,4).replace(/<\/?sup>/g,'')}  sd ${fmtSig(s.sd,3).replace(/<\/?sup>/g,'')}  95%: [${fmtSig(s.lo,3).replace(/<\/?sup>/g,'')}, ${fmtSig(s.hi,3).replace(/<\/?sup>/g,'')}]`,box2.L+4,box2.T+12)}
  }
  function draw(){try{
      plots.forEach(drawPlot);const e=envWith({});plots.forEach((o,i)=>{if(o.stats){e['mc'+i+'_mean']=o.stats.mean;e['mc'+i+'_sd']=o.stats.sd;e.mc_mean=e.mc_mean??o.stats.mean;e.mc_sd=e.mc_sd??o.stats.sd}if(o.optics){Object.entries(o.optics).forEach(([k,v])=>e[k]=v)}if(o.last){Object.assign(e,o.last)}});
      ro.innerHTML=(spec.readouts||[]).map(r=>{let v;try{v=cx(r.expr)(e)}catch(err){return `<span class="pill">⚠ ${esc(err.message)}</span>`}return `<span class="pill">${mdi(r.label||r.expr)}: <b>${fmtSig(v,r.sig||4)}</b>${r.unit?' '+esc(r.unit):''}</span>`}).join(' ');
      note.innerHTML=spec.note?md(interp(spec.note,e)):'';note.style.display=spec.note?'':'none'}
    catch(err){note.style.display='';note.innerHTML='<span style="color:var(--bad)">Sim error: '+esc(err.message)+'</span>'}}
  if(spec.seed!=null)_seed=(+spec.seed>>>0)||1;draw();
  if(spec.resample){const b=document.createElement('button');b.className='btn sm';b.textContent='🎲 Resample';b.style.marginTop='6px';b.onclick=()=>draw();el.insertBefore(b,ro)}
}
