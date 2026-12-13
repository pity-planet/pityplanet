(function(){
var tr=document.querySelector('.bn-track');if(tr){var sl=tr.children,n=sl.length,dots=document.querySelectorAll('.bn-dot'),cur=0,timer=null,paused=false;
var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(i,smooth){cur=(i+n)%n;tr.scrollTo({left:sl[cur].offsetLeft-tr.offsetLeft,behavior:(smooth&&!rm)?'smooth':'auto'});mark()}
function mark(){dots.forEach(function(d,k){d.setAttribute('aria-current',k===cur?'true':'false')})}
function idx(){var w=tr.clientWidth||1;return Math.round(tr.scrollLeft/w)}
tr.addEventListener('scroll',function(){var k=idx();if(k!==cur&&k>=0&&k<n){cur=k;mark()}},{passive:true});
document.querySelector('.bn-prev').addEventListener('click',function(){go(cur-1,true)});
document.querySelector('.bn-next').addEventListener('click',function(){go(cur+1,true)});
dots.forEach(function(d,k){d.addEventListener('click',function(){go(k,true)})});
function play(){if(rm||timer)return;timer=setInterval(function(){if(!paused&&!document.hidden)go(cur+1,true)},6000)}
function hold(){paused=true}function rel(){paused=false}
var bn=document.querySelector('.banner');['mouseenter','focusin','touchstart','pointerdown'].forEach(function(e){bn.addEventListener(e,hold,{passive:true})});
['mouseleave','focusout'].forEach(function(e){bn.addEventListener(e,rel)});
tr.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){go(cur+1,true)}if(e.key==='ArrowLeft'){go(cur-1,true)}});
mark();play()}
var st={i:'',c:''},cards=[].slice.call(document.querySelectorAll('.fc,.fr')),note=document.querySelector('.fd-n');
function prune(){document.querySelectorAll('.fb[data-k="c"][data-v]').forEach(function(b){var v2=b.dataset.v;if(!v2)return;var has=cards.some(function(c){return c.classList.contains('fr')&&c.dataset.c===v2&&(!st.i||c.dataset.i===st.i)});b.hidden=!has;if(!has&&st.c===v2){st.c='';document.querySelectorAll('.fb[data-k="c"]').forEach(function(x){var on=x.dataset.v==='';x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')})}})}
function apply(){prune();var v=0;cards.forEach(function(c){var ok=(!st.i||c.dataset.i===st.i)&&(!st.c||c.dataset.c===st.c);c.hidden=!ok;if(ok&&c.classList.contains('fr'))v++});
if(note)note.textContent=v+' / '+(cards.length/2)}
document.querySelectorAll('.fb[data-k]').forEach(function(b){b.addEventListener('click',function(){var k=b.dataset.k;st[k]=b.dataset.v;document.querySelectorAll('.fb[data-k="'+k+'"]').forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});apply()})});
function view(v){var fl=document.querySelector('.fl'),fc=document.querySelector('.fcs');if(!fl||!fc)return;fl.hidden=v==='cards';fc.hidden=v!=='cards';document.querySelectorAll('.vb').forEach(function(x){var on=x.dataset.view===v;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});try{localStorage.setItem('ww_view2',v)}catch(e){}}
document.querySelectorAll('.vb').forEach(function(b){b.addEventListener('click',function(){view(b.dataset.view)})});
var hm=location.hash.match(/^#([ic])=([\w-]+)/);if(hm){var hb=document.querySelector('.fb[data-k="'+hm[1]+'"][data-v="'+hm[2]+'"]');if(hb){hb.click();var fd=document.getElementById('finder')||hb.closest('section');if(fd)fd.scrollIntoView()}}
var sv='cards';try{sv=localStorage.getItem('ww_view2')||'cards'}catch(e){}view(sv);
apply()})();