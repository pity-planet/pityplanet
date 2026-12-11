(function(){
var d=document,h=d.documentElement;
function lang(){return h.lang==='ko'?'ko':'en'}
var b=d.getElementById('lg');
function paint(){if(b)b.textContent=lang()==='ko'?'EN':'한국어';var l=lang();d.title=(d.title||'');}
if(b){b.onclick=function(){var n=lang()==='ko'?'en':'ko';try{localStorage.setItem('pp_lang',n);localStorage.setItem('pl',n)}catch(e){}h.lang=n;paint();retitle()};paint();}
function retitle(){}
/* lightbox */
var lb=d.getElementById('lb'),li=lb&&lb.querySelector('img');
function openBig(e){var t=e.target.closest('[data-big]');if(!t||!lb)return;var s=(lang()==='ko'&&t.getAttribute('data-big-ko'))||t.getAttribute('data-big');if(!s)return;e.preventDefault();li.src=s;lb.hidden=false}
d.addEventListener('click',openBig);
if(lb){lb.addEventListener('click',function(){lb.hidden=true;li.src=''});d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!lb.hidden){lb.hidden=true}})}
/* hover preview on contents rows */
if(matchMedia('(hover:hover)').matches){
var rows=d.querySelectorAll('.row[data-pv]');
if(rows.length){var pv=d.createElement('div');pv.className='pv';pv.innerHTML='<img alt="">';d.body.appendChild(pv);var im=pv.firstChild;
rows.forEach(function(r){r.addEventListener('mouseenter',function(){im.src=(lang()==='ko'&&r.getAttribute('data-pv-ko'))||r.getAttribute('data-pv');pv.classList.add('on')});
r.addEventListener('mouseleave',function(){pv.classList.remove('on')});
r.addEventListener('mousemove',function(e){var x=Math.min(e.clientX+28,innerWidth-290),y=Math.max(10,Math.min(e.clientY-120,innerHeight-360));pv.style.transform='translate('+x+'px,'+y+'px) rotate(-4deg)'})})}
}
})();
