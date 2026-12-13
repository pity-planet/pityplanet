(function(){
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
/* concept index: text filter and type chips */
var q=$('#sxq');
if(q){var secs=$$('.sx-g'),chips=$$('.sx-chip'),none=$('#sxn');
 function run(){var t=q.value.trim().toLowerCase(),on={};chips.forEach(function(c){if(c.classList.contains('on'))on[c.dataset.t]=1});var any=0;
  secs.forEach(function(s){var show=!!on[s.dataset.t],n=0;$$('li',s).forEach(function(li){var ok=!t||li.dataset.q.indexOf(t)>=0;li.hidden=!ok;if(ok)n++});s.hidden=!show||!n;if(!s.hidden)any++});none.hidden=any>0}
 q.addEventListener('input',run);chips.forEach(function(c){c.addEventListener('click',function(){c.classList.toggle('on');run()})});
 if(location.hash.length>1){q.value=decodeURIComponent(location.hash.slice(1));run()}}
/* link graph */
var svg=$('#gsvg'),gd=$('#gdata');
if(svg&&gd){var D=JSON.parse(gd.textContent),N=D.nodes,E=D.edges,W=D.w,H=D.h,nodes=$$('.n',svg),lines=$$('.l',svg),adj=N.map(function(){return[]});
 E.forEach(function(e,i){adj[e[0]].push([e[1],i]);adj[e[1]].push([e[0],i])});
 var info=$('#ginfo'),lang=function(){return document.documentElement.lang==='ko'?'ko':'en'};
 var base=$('link[rel=canonical]');var root=location.href.replace(/concepts\/graph\/.*$/,'');
 function clear(){svg.classList.remove('dim');nodes.forEach(function(n){n.classList.remove('on','nb')});lines.forEach(function(l){l.classList.remove('on')})}
 function name(i){var n=N[i];return lang()==='ko'?n.l:n.le}
 function show(i,pin){clear();svg.classList.add('dim');nodes[i].classList.add('on');
  adj[i].forEach(function(p){nodes[p[0]].classList.add('nb');lines[p[1]].classList.add('on')});
  if(pin||!info.dataset.pin){var n=N[i],h='<div class="kick">'+(n.t==='a'?(lang()==='ko'?n.n+'호 글':'Issue '+n.n+' article'):(lang()==='ko'?'항목':'Entry'))+'</div><h3 class="hdf">'+esc(name(i))+'</h3><a class="go" href="'+root+n.u+'">'+(lang()==='ko'?'페이지 열기 →':'Open page →')+'</a><ul>';
   adj[i].slice().sort(function(a,b){return N[a[0]].t<N[b[0]].t?-1:N[a[0]].t>N[b[0]].t?1:(N[b[0]].n-N[a[0]].n)}).forEach(function(p){var m=N[p[0]];h+='<li><a href="'+root+m.u+'">'+esc(name(p[0]))+'</a></li>'});
   info.innerHTML=h+'</ul>'}}
 function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 nodes.forEach(function(n){var i=+n.dataset.i;
  n.addEventListener('mouseenter',function(){if(!info.dataset.pin)show(i)});n.addEventListener('focus',function(){show(i)});
  n.addEventListener('mouseleave',function(){if(!info.dataset.pin)clear()});
  n.addEventListener('click',function(ev){if(moved)return ev.preventDefault();if(info.dataset.pin==String(i))return;ev.preventDefault();info.dataset.pin=i;show(i,true)})});
 svg.addEventListener('click',function(ev){if(ev.target===svg||ev.target.tagName==='g'){delete info.dataset.pin;clear();info.innerHTML='<p class="sx-hint">'+(lang()==='ko'?'표시를 눌러 보라.':'Select a mark.')+'</p>'}});
 $('#g1').addEventListener('change',function(){svg.classList.toggle('hide1',!this.checked)});
 var gq=$('#gq');gq.addEventListener('input',function(){var t=gq.value.trim().toLowerCase(),f=null;nodes.forEach(function(n,i){var m=t&&(N[i].l.toLowerCase().indexOf(t)>=0||N[i].le.toLowerCase().indexOf(t)>=0);n.classList.toggle('hit',!!m);if(m&&!f)f=i});if(f!=null&&N[f].t==='e'&&N[f].n===1)$('#g1').checked||($('#g1').checked=true,svg.classList.remove('hide1'))});
 /* zoom and pan by viewBox */
 var vb={x:0,y:0,w:W,h:H},moved=false;function setvb(){svg.setAttribute('viewBox',vb.x+' '+vb.y+' '+vb.w+' '+vb.h)}
 function zoom(f,cx,cy){var nw=Math.max(W/8,Math.min(W,vb.w*f)),nh=nw*H/W;cx=cx==null?vb.x+vb.w/2:cx;cy=cy==null?vb.y+vb.h/2:cy;vb.x+=(cx-vb.x)*(1-nw/vb.w);vb.y+=(cy-vb.y)*(1-nh/vb.h);vb.w=nw;vb.h=nh;clamp();setvb()}
 function clamp(){vb.x=Math.max(-W*.2,Math.min(W*1.2-vb.w,vb.x));vb.y=Math.max(-H*.2,Math.min(H*1.2-vb.h,vb.y))}
 $('#gzi').onclick=function(){zoom(.7)};$('#gzo').onclick=function(){zoom(1/.7)};$('#gz0').onclick=function(){vb={x:0,y:0,w:W,h:H};setvb()};
 svg.addEventListener('wheel',function(ev){if(!ev.ctrlKey&&!ev.metaKey)return;ev.preventDefault();var r=svg.getBoundingClientRect();zoom(ev.deltaY>0?1.15:.87,vb.x+(ev.clientX-r.left)/r.width*vb.w,vb.y+(ev.clientY-r.top)/r.height*vb.h)},{passive:false});
 var drag=null;svg.addEventListener('pointerdown',function(ev){drag={x:ev.clientX,y:ev.clientY,vx:vb.x,vy:vb.y};moved=false});
 window.addEventListener('pointermove',function(ev){if(!drag)return;var r=svg.getBoundingClientRect(),dx=ev.clientX-drag.x,dy=ev.clientY-drag.y;if(Math.abs(dx)+Math.abs(dy)>4){moved=true;svg.classList.add('drag')}if(moved){vb.x=drag.vx-dx/r.width*vb.w;vb.y=drag.vy-dy/r.height*vb.h;clamp();setvb()}});
 window.addEventListener('pointerup',function(){drag=null;svg.classList.remove('drag');setTimeout(function(){moved=false},0)});
 if(svg.getBoundingClientRect().width<700)zoom(.5);
 var h=decodeURIComponent(location.hash.slice(1));if(h){var k=N.findIndex(function(n){return n.id===h});if(k>=0){var nn=N[k];if(nn.n===1){$('#g1').checked=true;svg.classList.remove('hide1')}info.dataset.pin=k;show(k,true);nodes[k].classList.add('hit')}}
}
})();
