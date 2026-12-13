(function(){
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
var gd=$('#gdata'),svg=$('#gsvg');if(!gd||!svg)return;
var D=JSON.parse(gd.textContent),N=D.nodes,E=D.edges,W=D.w,H=D.h,NS='http://www.w3.org/2000/svg';
var root=location.href.replace(/concepts\/graph\/.*$/,''),RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var L=function(){return document.documentElement.lang==='ko'?'ko':'en'},T=function(en,ko){return L()==='ko'?ko:en};
var ISS={};D.issues.forEach(function(s){ISS[('0'+s.n).slice(-2)]=s});
function nm(i){var n=N[i];return L()==='ko'?n.l:n.le}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function el(t,a,p){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e}
/* adjacency */
var adj=N.map(function(){return[]});E.forEach(function(e,i){adj[e[0]].push([e[1],i]);adj[e[1]].push([e[0],i])});
N.forEach(function(n,i){if(n.t==='e'){var s={};adj[i].forEach(function(p){s[N[p[0]].is]=1});n.iss=Object.keys(s)}});
/* draw */
var gi=$('#gi'),ge=$('#ge'),gn=$('#gn'),gt=$('#gt'),gwk=$('#gwk'),lines=[],marks=[],labels=[];
D.issues.forEach(function(s){var k=('0'+s.n).slice(-2),g=el('a',{href:root+s.u},gi);el('text',{x:s.x,y:s.y,'text-anchor':'middle',class:'big',fill:s.c},g).textContent=k;var t=el('text',{x:s.x,y:s.y+18,'text-anchor':'middle',class:'nm',fill:s.c},g);t.dataset.ko=s.ko;t.dataset.en=s.en});
E.forEach(function(e){var a=N[e[0]],b=N[e[1]];lines.push(el('line',{x1:a.x,y1:a.y,x2:b.x,y2:b.y,class:e[2]?'':'m'},ge))});
var shape={Concept:'c h',Person:'c',Band:'c b',Work:'tri h',Organization:'sq h',Law:'sq',Place:'dia h',Event:'dia'};
N.forEach(function(n,i){var g=el('g',{class:'gnd '+(n.t==='a'?'a':'e t-'+n.k),transform:'translate('+n.x+' '+n.y+')',tabindex:'0',role:'button'},gn);g.dataset.i=i;
 if(n.t==='a'){var c=(ISS[n.is]||{}).c||'#FF3D00';el('rect',{x:-7,y:-7,width:14,height:14,class:'s',fill:c,style:'fill:'+c},g)}
 else{var r=n.r,s=shape[n.k]||'c h',cl='s'+(s.indexOf(' h')>0?' h':'');
  if(s[0]==='c'){el('circle',{r:r,class:cl},g);if(n.k==='Band')el('circle',{r:Math.max(1.5,r*.38),class:'k'},g)}
  else if(s.indexOf('sq')===0)el('rect',{x:-r*.9,y:-r*.9,width:r*1.8,height:r*1.8,class:cl},g);
  else if(s.indexOf('tri')===0)el('path',{d:'M0 '+(-r*1.15)+' L'+(r*1.1)+' '+(r*.8)+' L'+(-r*1.1)+' '+(r*.8)+'Z',class:cl},g);
  else el('path',{d:'M0 '+(-r*1.25)+' L'+(r*1.25)+' 0 L0 '+(r*1.25)+' L'+(-r*1.25)+' 0Z',class:cl},g)}
 marks.push(g);
 var t=el('text',{x:n.x,y:n.t==='a'?n.y-11:n.y-(n.r||6)-5,'text-anchor':'middle',class:n.t==='a'?'a':''},gt);labels.push(t)});
function setText(){N.forEach(function(n,i){labels[i].textContent=n.t==='a'?(n.is+'·'+(n.o||'')+' '+trim(nm(i),14)):nm(i)});$$('#gi .nm',svg).forEach(function(t){t.textContent=t.dataset[L()]});placeLabels()}
function trim(s,k){return s.length>k?s.slice(0,k-1)+'…':s}
/* filters */
var F={is:{},ty:{a:1},one:false};D.issues.forEach(function(s){F.is[('0'+s.n).slice(-2)]=1});D.types.forEach(function(t){F.ty[t.k]=1});
var vis=N.map(function(){return true});
function applyF(){N.forEach(function(n,i){if(n.t==='a')vis[i]=!!F.is[n.is]&&!!F.ty.a;else vis[i]=!!F.ty[n.k]&&(F.one||n.n>1)&&n.iss.some(function(k){return F.is[k]})});
 // an entry stays only if a visible article links it (or articles are hidden by kind but its issue is on)
 N.forEach(function(n,i){if(n.t==='e'&&vis[i]&&F.ty.a)vis[i]=adj[i].some(function(p){return vis[p[0]]})});
 marks.forEach(function(m,i){m.style.display=vis[i]?'':'none'});E.forEach(function(e,j){lines[j].style.display=vis[e[0]]&&vis[e[1]]?'':'none'});
 $('#hn').textContent=('00'+vis.filter(Boolean).length).slice(-3)+'/'+('00'+N.length).slice(-3);placeLabels();if(cur!=null&&!vis[cur])clearSel()}
$$('.gf').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.is,on=!F.is[k];if(!on&&Object.keys(F.is).filter(function(x){return F.is[x]}).length===1){D.issues.forEach(function(s){F.is[('0'+s.n).slice(-2)]=1})}else F.is[k]=on?1:0;
 $$('.gf').forEach(function(x){var o=!!F.is[x.dataset.is];x.classList.toggle('on',o);x.setAttribute('aria-pressed',o)});applyF()})});
$$('.gt,.ga').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.k;F.ty[k]=F.ty[k]?0:1;b.classList.toggle('on',!!F.ty[k]);b.setAttribute('aria-pressed',!!F.ty[k]);applyF()})});
$('#g1').addEventListener('change',function(){F.one=this.checked;applyF()});
/* camera */
var cv=$('#gcv'),vb={x:0,y:0,w:W,h:H},home={x:0,y:0,w:W,h:H};
function aspect(){var r=svg.getBoundingClientRect();return r.height/r.width||H/W}
function fit(){var a=aspect();if(a>H/W){var w=Math.max(W*.42,H/a);home={w:w,h:w*a,x:(W-w)/2,y:(H-w*a)/2}}else home={x:0,y:0,w:W,h:W*a};vb=Object.assign({},home);setvb()}
function setvb(){svg.setAttribute('viewBox',vb.x.toFixed(1)+' '+vb.y.toFixed(1)+' '+vb.w.toFixed(1)+' '+vb.h.toFixed(1));var r=svg.getBoundingClientRect(),u=vb.w/(r.width||W);svg.style.setProperty('--fs',(11*u).toFixed(2)+'px');$('#hz').textContent='×'+(W/vb.w).toFixed(1);sched()}
var pt=null;function sched(){if(pt)return;pt=setTimeout(function(){pt=null;placeLabels()},90)}
function clamp(){var a=aspect();vb.h=vb.w*a;vb.x=Math.max(-W*.25,Math.min(W*1.25-vb.w,vb.x));vb.y=Math.max(-H*.3,Math.min(H*1.3-vb.h,vb.y))}
function zoom(f,cx,cy){var nw=Math.max(W/10,Math.min(W*1.1,vb.w*f));cx=cx==null?vb.x+vb.w/2:cx;cy=cy==null?vb.y+vb.h/2:cy;var k=nw/vb.w;vb.x=cx-(cx-vb.x)*k;vb.y=cy-(cy-vb.y)*k;vb.w=nw;clamp();setvb()}
var anim=null;function fly(x,y,w){if(anim)cancelAnimationFrame(anim);var a=aspect(),s=Object.assign({},vb),t={w:w||Math.min(vb.w,W*.55)};t.h=t.w*a;t.x=x-t.w/2;t.y=y-t.h/2;
 if(RM){vb=t;clamp();setvb();return}var t0=performance.now(),d=900;(function step(now){var p=Math.min(1,(now-t0)/d),e=p<.5?2*p*p:1-Math.pow(-2*p+2,2)/2;vb={x:s.x+(t.x-s.x)*e,y:s.y+(t.y-s.y)*e,w:s.w+(t.w-s.w)*e,h:s.h+(t.h-s.h)*e};setvb();if(p<1)anim=requestAnimationFrame(step);else{anim=null;clamp();setvb()}})(t0)}
$('#gzi').onclick=function(){zoom(.7)};$('#gzo').onclick=function(){zoom(1/.7)};$('#gz0').onclick=function(){vb=Object.assign({},home);setvb()};
svg.addEventListener('wheel',function(ev){ev.preventDefault();var r=svg.getBoundingClientRect();zoom(ev.deltaY>0?1.12:.89,vb.x+(ev.clientX-r.left)/r.width*vb.w,vb.y+(ev.clientY-r.top)/r.height*vb.h)},{passive:false});
var ptrs={},drag=null,moved=false,pinch=null;
svg.addEventListener('pointerdown',function(ev){ptrs[ev.pointerId]={x:ev.clientX,y:ev.clientY};var ks=Object.keys(ptrs);
 if(ks.length===1){drag={x:ev.clientX,y:ev.clientY,vx:vb.x,vy:vb.y};moved=false}
 else if(ks.length===2){var a=ptrs[ks[0]],b=ptrs[ks[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y),w:vb.w};drag=null}});
window.addEventListener('pointermove',function(ev){if(!ptrs[ev.pointerId])return;ptrs[ev.pointerId]={x:ev.clientX,y:ev.clientY};var r=svg.getBoundingClientRect(),ks=Object.keys(ptrs);
 if(pinch&&ks.length===2){var a=ptrs[ks[0]],b=ptrs[ks[1]],d=Math.hypot(a.x-b.x,a.y-b.y);var cx=vb.x+((a.x+b.x)/2-r.left)/r.width*vb.w,cy=vb.y+((a.y+b.y)/2-r.top)/r.height*vb.h;zoom(pinch.w*pinch.d/d/vb.w,cx,cy);moved=true;return}
 if(drag){var dx=ev.clientX-drag.x,dy=ev.clientY-drag.y;if(Math.abs(dx)+Math.abs(dy)>5){moved=true;svg.classList.add('drag')}if(moved){vb.x=drag.vx-dx/r.width*vb.w;vb.y=drag.vy-dy/r.height*vb.h;clamp();setvb()}}});
function up(ev){delete ptrs[ev.pointerId];if(Object.keys(ptrs).length<2)pinch=null;if(!Object.keys(ptrs).length){drag=null;svg.classList.remove('drag');setTimeout(function(){moved=false},0)}}
window.addEventListener('pointerup',up);window.addEventListener('pointercancel',up);
svg.addEventListener('pointermove',function(ev){var r=svg.getBoundingClientRect(),x=vb.x+(ev.clientX-r.left)/r.width*vb.w,y=vb.y+(ev.clientY-r.top)/r.height*vb.h;$('#hc').textContent='x '+('000'+Math.max(0,Math.round(x))).slice(-4)+' y '+('000'+Math.max(0,Math.round(y))).slice(-4)+(hov!=null?'  '+nm(hov):'')});
/* labels: greedy, most-used first, at the current zoom */
var prio=N.map(function(n,i){return i}).sort(function(a,b){var A=N[a],B=N[b];return (B.t==='a'?0:B.n)-(A.t==='a'?0:A.n)||(A.t==='a')-(B.t==='a')});
function placeLabels(){var r=svg.getBoundingClientRect(),u=vb.w/(r.width||W),fs=11*u,boxes=[],z=W/vb.w;
 prio.forEach(function(i){var t=labels[i],n=N[i];if(!vis[i]||n.x<vb.x-40||n.x>vb.x+vb.w+40||n.y<vb.y-20||n.y>vb.y+vb.h+20){t.classList.add('off');return}
  var need=n.t==='a'?(z>=1.7):(n.n>=3||z>=1.9&&n.n>=2||z>=3.2);if(!need){t.classList.add('off');return}
  var s=t.textContent,w=0;for(var k=0;k<s.length;k++)w+=s.charCodeAt(k)>0x2e80?fs*1.0:fs*.6;var y=+t.getAttribute('y'),b=[n.x-w/2-2*u,y-fs,n.x+w/2+2*u,y+2*u];
  for(var j=0;j<boxes.length;j++){var o=boxes[j];if(b[0]<o[2]&&b[2]>o[0]&&b[1]<o[3]&&b[3]>o[1]){t.classList.add('off');return}}boxes.push(b);t.classList.remove('off')})}
/* selection and panel */
var cur=null,hov=null,pn=$('#gin'),gq=$('#gq');
function clearSel(){cur=null;svg.classList.remove('sel');marks.forEach(function(m){m.classList.remove('on','nb')});labels.forEach(function(t){t.classList.remove('on','nb')});lines.forEach(function(l){l.classList.remove('on')})}
function mark(i){clearSel();svg.classList.add('sel');marks[i].classList.add('on');labels[i].classList.add('on');var n=N[i];svg.style.setProperty('--hl',n.t==='a'?((ISS[n.is]||{}).c||'#FF3D00'):'#f7f6f3');
 adj[i].forEach(function(p){if(!vis[p[0]])return;marks[p[0]].classList.add('nb');labels[p[0]].classList.add('nb');lines[p[1]].classList.add('on')})}
function kindOf(i,j){var e=E.filter(function(e){return(e[0]===i&&e[1]===j)||(e[0]===j&&e[1]===i)})[0];return e&&e[2]?T('subject','주제'):T('mentioned','언급')}
function co(i){var c={};adj[i].forEach(function(p){adj[p[0]].forEach(function(q){if(q[0]!==i&&N[q[0]].t==='e')c[q[0]]=(c[q[0]]||0)+1})});return Object.keys(c).map(Number).sort(function(a,b){return c[b]-c[a]||N[b].n-N[a].n}).slice(0,10)}
function panel(i){var n=N[i],h='';
 if(n.t==='a'){var s=ISS[n.is]||{};h+='<div class="gp-k"><span class="ib" style="--c:'+s.c+'">'+T('No.'+(+n.is),(+n.is)+'호')+'</span>'+(n.cat?'<span class="cl"><i>.</i>'+esc(n.cat)+'</span><span>'+esc(T(n.cate,n.catk))+'</span>':'')+'</div>';
  h+='<h3 class="gp-h hdf">'+esc(nm(i))+'</h3><div class="gp-go"><a href="'+root+n.u+'">'+T('Read the article →','글 읽기 →')+'</a><button type="button" data-walk="'+i+'">'+T('Walk from here','여기서 걷기')+'</button></div>';
  var es=adj[i].filter(function(p){return vis[p[0]]}).sort(function(a,b){return E[b[1]][2]-E[a[1]][2]||N[b[0]].n-N[a[0]].n});
  h+='<div><p class="gp-s"><span>'+T('Entries in this article','이 글의 항목')+'</span><span>'+es.length+'</span></p><div class="gp-c">'+es.map(function(p){return '<button type="button" data-go="'+p[0]+'"'+(E[p[1]][2]?' style="border-color:var(--k)"':'')+'>'+esc(nm(p[0]))+'</button>'}).join('')+'</div></div>'}
 else{h+='<div class="gp-k"><span>'+esc(T((D.types.filter(function(t){return t.k===n.k})[0]||{}).en,(D.types.filter(function(t){return t.k===n.k})[0]||{}).ko))+'</span><span>'+T(n.n+(n.n>1?' articles':' article'),'글 '+n.n+'편')+'</span></div>';
  h+='<h3 class="gp-h hdf">'+esc(nm(i))+'</h3>'+(n.nm.length>1?'<p class="gp-nm" lang="und">'+n.nm.map(esc).join('<i>/</i>')+'</p>':'');
  h+='<div class="gp-go"><a href="'+root+n.u+'">'+T('Entry page →','항목 페이지 →')+'</a><button type="button" data-walk="'+i+'">'+T('Walk from here','여기서 걷기')+'</button></div>';
  var as=adj[i].slice().sort(function(a,b){return N[a[0]].is<N[b[0]].is?-1:N[a[0]].is>N[b[0]].is?1:E[b[1]][2]-E[a[1]][2]});
  h+='<div><p class="gp-s"><span>'+T('Articles','나오는 글')+'</span><span>'+as.length+'</span></p><ul class="gp-l">'+as.map(function(p){var m=N[p[0]],s=ISS[m.is]||{};return '<li><span class="n" style="--c:'+s.c+'">'+m.is+'</span><button type="button" data-go="'+p[0]+'">'+esc(nm(p[0]))+'</button><span class="kd">'+(E[p[1]][2]?T('subject','주제'):T('mention','언급'))+'</span></li>'}).join('')+'</ul></div>';
  var cs=co(i);if(cs.length)h+='<div><p class="gp-s"><span>'+T('Appears with','함께 나오는 항목')+'</span></p><div class="gp-c">'+cs.map(function(j){return '<button type="button" data-go="'+j+'">'+esc(nm(j))+'</button>'}).join('')+'</div></div>'}
 pn.innerHTML=h}
function select(i,opt){opt=opt||{};if(!vis[i]){forceVis(i)}cur=i;mark(i);panel(i);if(opt.fly)fly(N[i].x,N[i].y,opt.w);if(!opt.keepHash)try{history.replaceState(null,'','#'+(N[i].id||('a='+N[i].u.replace(/\/$/,'').split('/').slice(-1)[0])))}catch(e){}}
function forceVis(i){var n=N[i];if(n.t==='a'){F.is[n.is]=1;F.ty.a=1}else{F.ty[n.k]=1;if(n.n===1){F.one=true;$('#g1').checked=true}n.iss.forEach(function(k){F.is[k]=1})}
 $$('.gf').forEach(function(x){x.classList.toggle('on',!!F.is[x.dataset.is])});$$('.gt,.ga').forEach(function(x){x.classList.toggle('on',!!F.ty[x.dataset.k])});applyF()}
marks.forEach(function(m,i){m.addEventListener('click',function(){if(moved)return;if(walk.on&&walk.path.indexOf(i)<0)stopWalk();select(i)});
 m.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();select(i)}});
 m.addEventListener('mouseenter',function(){hov=i;if(cur==null)mark(i)});m.addEventListener('mouseleave',function(){hov=null;if(cur==null)clearSel();else mark(cur)})});
svg.addEventListener('click',function(ev){if(moved)return;if(ev.target===svg||ev.target.classList.contains('gbg')){clearSel();try{history.replaceState(null,'',location.pathname)}catch(e){}}});
$('#gpn').addEventListener('click',function(ev){var b=ev.target.closest('[data-go]');if(b){select(+b.dataset.go,{fly:true});return}var w=ev.target.closest('[data-walk]');if(w){startWalk(+w.dataset.walk)}});
/* find */
var dl=$('#gql');N.forEach(function(n){var o=document.createElement('option');o.value=n.l;dl.appendChild(o);if(n.le!==n.l){o=document.createElement('option');o.value=n.le;dl.appendChild(o)}});
gq.addEventListener('input',function(){var t=gq.value.trim().toLowerCase(),f=null,ex=null;marks.forEach(function(m,i){var n=N[i],ok=t&&(n.l.toLowerCase().indexOf(t)>=0||n.le.toLowerCase().indexOf(t)>=0||(n.nm||[]).some(function(x){return x.toLowerCase().indexOf(t)>=0}));m.classList.toggle('hit',!!ok);if(ok&&f==null)f=i;if(t&&(n.l.toLowerCase()===t||n.le.toLowerCase()===t))ex=i});if(ex!=null)select(ex,{fly:true})});
gq.addEventListener('keydown',function(ev){if(ev.key==='Enter'){var h=marks.findIndex(function(m){return m.classList.contains('hit')});if(h>=0)select(h,{fly:true})}});
/* random walk: entry -> article -> entry ..., never the same mark twice if it can be helped */
var walk={on:false,path:[],auto:null},wl=$('#gwl'),wb=$('#gwalk'),gnx=$('#gnx');gnx.addEventListener('click',function(){stopAuto();next();walkPanel()});
function pick(a){return a[Math.floor(Math.random()*a.length)]}
function startWalk(i){stopAuto();walk.on=true;walk.path=[];wb.classList.add('on');if(i==null){var c=N.map(function(n,k){return k}).filter(function(k){return vis[k]&&N[k].t==='e'&&N[k].n>=2});i=pick(c.length?c:N.map(function(n,k){return k}))}stepTo(i)}
function next(){var c=walk.path[walk.path.length-1],nb=adj[c].map(function(p){return p[0]}).filter(function(k){return vis[k]&&walk.path.indexOf(k)<0});
 if(N[c].t==='a'){var rich=nb.filter(function(k){return N[k].n>=2});if(rich.length)nb=rich}
 if(!nb.length)nb=adj[c].map(function(p){return p[0]}).filter(function(k){return vis[k]&&k!==walk.path[walk.path.length-2]});if(!nb.length)return startWalk();stepTo(pick(nb))}
function stepTo(i){walk.path.push(i);gnx.hidden=false;select(i,{fly:true,w:Math.min(W*.5,Math.max(W*.28,vb.w))});drawWalk();walkPanel()}
function drawWalk(){gwk.innerHTML='';if(!walk.on)return;var p=walk.path,d='';p.forEach(function(i,k){d+=(k?'L':'M')+N[i].x+' '+N[i].y});el('path',{d:d},gwk);var r=svg.getBoundingClientRect(),u=vb.w/(r.width||W);
 p.forEach(function(i,k){var n=N[i],s=8*u;el('rect',{x:n.x+9*u,y:n.y+5*u,width:s*1.6,height:s*1.5},gwk);el('text',{x:n.x+9*u+s*.8,y:n.y+5*u+s*.75},gwk).textContent=k+1});
 var l=N[p[p.length-1]];el('circle',{cx:l.x,cy:l.y,r:(l.r||8)+7*u,class:'now'},gwk)}
function walkPanel(){wl.hidden=false;var p=walk.path;wl.innerHTML='<p class="gw-h"><span>'+T('Random walk','무작위 걷기')+'</span><b>'+T(p.length+(p.length>1?' steps':' step'),p.length+'걸음')+'</b></p><div class="gw-c"><button type="button" class="p" id="gwn">'+T('Next link →','다음 연결 →')+'</button><button type="button" id="gwa">'+(walk.auto?T('Pause','멈춤'):T('Walk on its own','저절로 걷기'))+'</button><button type="button" id="gwr">'+T('New start','새로 시작')+'</button><button type="button" id="gwx">'+T('End','끝내기')+'</button></div><ol class="gw-o">'+p.map(function(i,k){return '<li class="'+N[i].t+'"><b>'+(k+1)+'</b><button type="button" data-go="'+i+'"><span>'+esc(nm(i))+'</span></button></li>'}).join('')+'</ol>';
 $('#gwn').onclick=function(){stopAuto();next()};$('#gwr').onclick=function(){startWalk()};$('#gwx').onclick=stopWalk;$('#gwa').onclick=function(){if(walk.auto)stopAuto();else{walk.auto=setInterval(next,4200);}walkPanel()}}
function stopAuto(){if(walk.auto){clearInterval(walk.auto);walk.auto=null}}
function stopWalk(){stopAuto();walk.on=false;walk.path=[];wb.classList.remove('on');gwk.innerHTML='';wl.hidden=true;gnx.hidden=true}
wb.addEventListener('click',function(){startWalk()});
var _sv=setvb;setvb=function(){_sv();if(walk.on&&!anim)drawWalk()};
/* language switch redraws text */
new MutationObserver(function(){setText();if(cur!=null)panel(cur);if(walk.on)walkPanel()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
window.addEventListener('resize',function(){var c={x:vb.x+vb.w/2,y:vb.y+vb.h/2};vb.h=vb.w*aspect();vb.x=c.x-vb.w/2;vb.y=c.y-vb.h/2;fit.home=1;var a=aspect();home=a>H/W?{w:Math.max(W*.42,H/a),h:Math.max(W*.42,H/a)*a,x:(W-Math.max(W*.42,H/a))/2,y:(H-Math.max(W*.42,H/a)*a)/2}:{x:0,y:0,w:W,h:W*a};clamp();setvb()});
/* start */
setText();applyF();fit();
var hs=decodeURIComponent(location.hash.slice(1));
if(hs==='walk'||hs==='random')setTimeout(function(){startWalk()},350);
else if(hs){var k=-1;if(hs.indexOf('a=')===0){k=N.findIndex(function(n){return n.t==='a'&&n.u.replace(/\/$/,'').split('/').slice(-1)[0]===hs.slice(2)})}else k=N.findIndex(function(n){return n.id===hs});if(k>=0)select(k,{fly:true,keepHash:true})}
})();
