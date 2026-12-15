(function(){
var d=document,h=d.documentElement;
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});
d.querySelectorAll('.card,.row,.thing,.scene,.sec .prose,.proj .in>*,.chipl,.iss').forEach(function(el){el.classList.add('rv');io.observe(el)})}
function lang(){return h.lang==='ko'?'ko':'en'}
var b=d.getElementById('lg');
function paint(){if(b)b.textContent=lang()==='ko'?'EN':'한국어';if(window.__T)d.title=__T[lang()==='ko'?1:0]}
if(b){b.onclick=function(){var n=lang()==='ko'?'en':'ko';try{localStorage.setItem('pp_lang',n);localStorage.setItem('pl',n)}catch(e){}h.lang=n;paint()};paint();}
var lb=d.getElementById('lb'),li=lb&&lb.querySelector('img');
d.addEventListener('click',function(e){var t=e.target.closest('[data-big]');if(!t||!lb)return;var s=(lang()==='ko'&&t.getAttribute('data-big-ko'))||t.getAttribute('data-big');if(!s)return;e.preventDefault();li.src=s;lb.hidden=false});
if(lb){lb.addEventListener('click',function(){lb.hidden=true;li.src=''});d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden){lb.hidden=true}})}
if(matchMedia('(hover:hover)').matches){
var rows=d.querySelectorAll('.row[data-pv]');
if(rows.length){var pv=d.createElement('div');pv.className='pv';pv.innerHTML='<img alt="">';d.body.appendChild(pv);var im=pv.firstChild;
rows.forEach(function(r){r.addEventListener('mouseenter',function(){im.src=(lang()==='ko'&&r.getAttribute('data-pv-ko'))||r.getAttribute('data-pv');pv.classList.add('on')});
r.addEventListener('mouseleave',function(){pv.classList.remove('on')});
r.addEventListener('mousemove',function(e){var x=Math.min(e.clientX+28,innerWidth-290),y=Math.max(10,Math.min(e.clientY-120,innerHeight-360));pv.style.transform='translate('+x+'px,'+y+'px)'})})}
}
})();
(function(){var t=document.querySelector('.art-text');if(!t)return;var b=document.createElement('div');b.className='prog';document.body.appendChild(b);function u(){var r=t.getBoundingClientRect(),h=r.height-innerHeight*.6,p=Math.min(1,Math.max(0,-r.top/Math.max(h,1)));b.style.transform='scaleX('+p+')'}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u()})();

(function(){try{if(!localStorage.getItem('ww_admin_token'))return}catch(e){return}var a=document.querySelector('article[data-edit]'),b=document.querySelector('.byline');if(!a||!b)return;var l=document.createElement('a');l.className='editlink';l.href=a.getAttribute('data-admin')+'#edit='+a.getAttribute('data-edit');l.textContent=document.documentElement.lang==='en'?'Edit':'수정';b.appendChild(document.createTextNode(' '));var i=document.createElement('i');i.textContent='\u00b7';b.appendChild(i);b.appendChild(l)})();

(function(){var g=document.querySelector('.fsz');if(!g)return;var r=document.documentElement;function cur(){return r.getAttribute('data-fs')||'2'}function mark(){var c=cur();g.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-fs')===c?'true':'false')})}g.addEventListener('click',function(e){var b=e.target.closest('button[data-fs]');if(!b)return;var v=b.getAttribute('data-fs');if(v==='2')r.removeAttribute('data-fs');else r.setAttribute('data-fs',v);try{if(v==='2')localStorage.removeItem('ww_fs');else localStorage.setItem('ww_fs',v)}catch(x){}mark()});mark()})();

/* footnote popup: first press shows the entry in place, second press (or the link inside) goes to the reference list */
(function(){
  var pop=null,cur=null,pinned=false,hideT=null;
  function entry(a){var id=a.getAttribute('href').slice(1);var li=document.getElementById(id);return li}
  function close(){if(pop){pop.remove();pop=null}if(cur){cur.removeAttribute('aria-describedby');cur.setAttribute('aria-expanded','false')}cur=null;pinned=false}
  function place(){if(!pop||!cur)return;var r=cur.getBoundingClientRect(),w=pop.offsetWidth,h=pop.offsetHeight,vw=document.documentElement.clientWidth,vh=window.innerHeight;
    var x=Math.min(Math.max(8,r.left+r.width/2-w/2),vw-w-8);var y=r.bottom+8;if(y+h>vh-8&&r.top-h-8>8)y=r.top-h-8;
    pop.style.left=x+'px';pop.style.top=Math.max(8,y)+'px'}
  function open(a,pin){var li=entry(a);if(!li)return false;if(cur===a&&pop){if(pin)pinned=true;return true}close();cur=a;pinned=!!pin;
    var c=li.cloneNode(true);c.querySelectorAll('.fnb').forEach(function(x){x.remove()});c.removeAttribute('id');
    pop=document.createElement('div');pop.className='fnpop';pop.id='fnpop';pop.setAttribute('role','tooltip');
    var n=a.textContent;pop.innerHTML='<span class="fnn">'+n+'</span><div class="fnt"></div><a class="fngo" href="#'+li.id+'">참고문헌으로 ↓</a>';
    pop.querySelector('.fnt').innerHTML=c.innerHTML;document.body.appendChild(pop);a.setAttribute('aria-describedby','fnpop');a.setAttribute('aria-expanded','true');place();
    pop.addEventListener('mouseenter',function(){clearTimeout(hideT)});pop.addEventListener('mouseleave',function(){if(!pinned)hideT=setTimeout(close,200)});return true}
  document.addEventListener('click',function(e){var a=e.target.closest('sup.fn a');
    if(a){if(cur===a&&pop&&pinned){close();return}e.preventDefault();open(a,true);return}
    if(e.target.closest('.fnpop .fngo')){setTimeout(close,0);return}
    if(pop&&!e.target.closest('.fnpop'))close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&pop){var a=cur;close();if(a)a.focus()}});
  var fine=window.matchMedia&&matchMedia('(hover:hover) and (pointer:fine)');
  document.addEventListener('mouseover',function(e){if(!fine||!fine.matches)return;var a=e.target.closest&&e.target.closest('sup.fn a');if(a&&!pinned){clearTimeout(hideT);open(a,false)}});
  document.addEventListener('mouseout',function(e){if(!fine||!fine.matches||pinned)return;var a=e.target.closest&&e.target.closest('sup.fn a');if(a)hideT=setTimeout(close,250)});
  window.addEventListener('scroll',function(){if(pop)place()},{passive:true});window.addEventListener('resize',function(){if(pop)place()});
  document.querySelectorAll('sup.fn a').forEach(function(a){a.setAttribute('aria-haspopup','true');a.setAttribute('aria-expanded','false')});
})();

/* comments (giscus), loaded only when the reader asks */
(function(){var c=document.querySelector('.comments');if(!c)return;var b=c.querySelector('.cmt-open');if(!b)return;
  b.addEventListener('click',function(){var d=c.dataset,s=document.createElement('script');s.src='https://giscus.app/client.js';s.async=true;s.crossOrigin='anonymous';
    var map={repo:'data-repo',repoId:'data-repo-id',category:'data-category',categoryId:'data-category-id',mapping:'data-mapping',strict:'data-strict',reactionsEnabled:'data-reactions-enabled',emitMetadata:'data-emit-metadata',inputPosition:'data-input-position',theme:'data-theme'};
    Object.keys(map).forEach(function(k){if(d[k]!==undefined)s.setAttribute(map[k],d[k])});
    s.setAttribute('data-lang',document.documentElement.lang==='ko'?'ko':'en');c.querySelector('.cmt-slot').appendChild(s);b.remove();c.querySelector('.cmt-note').remove()})})();

(function(){var t=document.querySelector('.trk[data-auto]');if(!t||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var hold=false,dir=1,acc=0;['mouseenter','touchstart','focusin','pointerdown'].forEach(function(e){t.addEventListener(e,function(){hold=true})});
['mouseleave','touchend','focusout','pointerup'].forEach(function(e){t.addEventListener(e,function(){setTimeout(function(){hold=false},2500)})});
setInterval(function(){if(hold||document.hidden)return;var m=t.scrollWidth-t.clientWidth;if(m<=0)return;acc+=dir*0.5;if(Math.abs(acc)>=1){t.scrollLeft+=Math.trunc(acc);acc-=Math.trunc(acc)}
if(t.scrollLeft>=m-1)dir=-1;else if(t.scrollLeft<=0)dir=1},30)})();
(function(){var b=document.createElement('button');b.type='button';b.className='totop';b.setAttribute('aria-label','맨 위로');b.title='맨 위로';b.textContent='↑';document.body.appendChild(b);
var f=function(){b.classList.toggle('on',window.scrollY>600)};window.addEventListener('scroll',f,{passive:true});f();
b.addEventListener('click',function(){var r=matchMedia('(prefers-reduced-motion:reduce)').matches;window.scrollTo({top:0,behavior:r?'auto':'smooth'});var t=document.getElementById('top');if(t){t.setAttribute('tabindex','-1');t.focus({preventScroll:true})}})})();
