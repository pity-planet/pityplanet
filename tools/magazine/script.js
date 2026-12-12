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

(function(){var g=document.querySelector('.fsz');if(!g)return;var r=document.documentElement;function cur(){return r.getAttribute('data-fs')||'m'}function mark(){var c=cur();g.querySelectorAll('button').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-fs')===c?'true':'false')})}g.addEventListener('click',function(e){var b=e.target.closest('button[data-fs]');if(!b)return;var v=b.getAttribute('data-fs');if(v==='m')r.removeAttribute('data-fs');else r.setAttribute('data-fs',v);try{if(v==='m')localStorage.removeItem('ww_fs');else localStorage.setItem('ww_fs',v)}catch(x){}mark()});mark()})();
