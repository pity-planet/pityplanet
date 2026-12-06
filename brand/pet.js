/* pityplanet cat companion: walks along the bottom of the page, follows the cursor, reacts to clicks, sleeps when left alone.
   usage: <script src="../brand/pet.js" data-base="../"></script>  (off: ?pet=0 or the x on hover) */
(function(){
var sc=document.currentScript,B=sc.getAttribute('data-base')||'',X=B+'assets/character/expressions/';
try{if(/[?&]pet=0/.test(location.search))localStorage.setItem('pp_pet','off');if(/[?&]pet=1/.test(location.search))localStorage.removeItem('pp_pet');if(localStorage.getItem('pp_pet')==='off')return}catch(e){}
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
var F={idle:'e01_normal',sit2:'p10_tail_curl',wag:'p22_happy_wag',tail:'p14_tail_wave',up:'p08_tail_up',alert:'p06_ears_up_alert',L:'e11_look_left',R:'e12_look_right',U:'e13_look_up',D:'e14_look_down',happy:'e05_happy',heart:'x01_heart_eyes',spark:'e10_sparkle',sleep:'e17_sleep_dots',sleepy:'e04_sleepy',dizzy:'e07_dizzy',curious:'p18_curious',wink:'e06_wink',shy:'x13_shy',content:'x14_content',yawn:'x24_yawn',peek:'x22_peek'};
var S={en:['hi','hm','ok','almost','not yet','...'],ko:['안녕','음','응','거의','아직','...']};
function lang(){try{return localStorage.getItem('pp_lang')==='ko'?'ko':(localStorage.getItem('pp_lang')==='en'?'en':((navigator.language||'').slice(0,2)==='ko'?'ko':'en'))}catch(e){return 'en'}}
var css=document.createElement('style');
css.textContent='#ppcat{position:fixed;bottom:0;left:20px;z-index:2147482000;width:64px;height:76px;cursor:pointer;touch-action:manipulation;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent;transition:left 0s linear}#ppcat .b{position:absolute;inset:0;transform-origin:50% 100%}#ppcat img{display:block;width:100%;height:100%;object-fit:contain;pointer-events:none;-webkit-user-drag:none}#ppcat.f .b{transform:scaleX(-1)}#ppcat.w .i{animation:ppstep .32s steps(2,jump-none) infinite}#ppcat.j .i{animation:ppjump .5s ease-out}@keyframes ppstep{0%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-5px) rotate(3deg)}100%{transform:translateY(0) rotate(-3deg)}}@keyframes ppjump{40%{transform:translateY(-26px) rotate(-6deg)}100%{transform:none}}#ppcat .s{position:absolute;left:50%;bottom:84px;transform:translateX(-50%);white-space:nowrap;background:#F2EDE4;color:#0E0B14;border:2px solid #0E0B14;font:12px/1 Miraero,monospace;padding:4px 7px;box-shadow:2px 2px 0 #0E0B14;opacity:0;transition:opacity .2s;pointer-events:none}#ppcat .s.on{opacity:1}#ppcat .x{position:absolute;right:-6px;top:-4px;width:18px;height:18px;border-radius:50%;border:2px solid #0E0B14;background:#F2EDE4;color:#0E0B14;font:11px/13px monospace;text-align:center;padding:0;cursor:pointer;display:none}#ppcat:hover .x{display:block}.ppz{position:fixed;z-index:2147482000;font:700 16px Miraero,monospace;color:#B7AEE0;pointer-events:none;text-shadow:1px 1px 0 #0E0B14;animation:ppz 2.2s ease-out forwards}@keyframes ppz{to{transform:translate(18px,-46px);opacity:0}}@media(max-width:560px){#ppcat{width:52px;height:62px}#ppcat .s{bottom:68px}}@media(prefers-reduced-motion:reduce){#ppcat.w .i,#ppcat.j .i{animation:none}}';
document.head.appendChild(css);
var el=document.createElement('div');el.id='ppcat';el.setAttribute('role','img');el.setAttribute('aria-label','the pityplanet cat');
el.innerHTML='<div class="b"><div class="i" style="width:100%;height:100%"><img alt="" src="'+X+F.idle+'.png"></div></div><div class="s"></div><button class="x" type="button" aria-label="hide cat">×</button>';
document.body.appendChild(el);
var img=el.querySelector('img'),sp=el.querySelector('.s'),xb=el.querySelector('.x');
var W=function(){return el.offsetWidth||64},x=Math.max(20,Math.random()*(innerWidth-120)),state='sit',idleSince=Date.now(),mx=null,my=null,mt=0,walkT=null,tick=0,frameT=null,clicks=[],busy=0;
el.style.left=x+'px';
var pre={};function load(n){if(!pre[n]){pre[n]=new Image();pre[n].src=X+F[n]+'.png'}}['idle','sit2','wag','L','R','happy','heart','sleep','alert','dizzy','tail'].forEach(load);
function show(n){load(n);img.src=X+F[n]+'.png'}
function say(t,ms){sp.textContent=t;sp.classList.add('on');setTimeout(function(){sp.classList.remove('on')},ms||1600)}
function setState(s){state=s;el.classList.toggle('w',s==='walk')}
function face(dx){el.classList.toggle('f',dx<0)}
function walkTo(tx,then){if(RM){return then&&then()}clearTimeout(walkT);tx=Math.max(8,Math.min(innerWidth-W()-8,tx));var d=tx-x;if(Math.abs(d)<12)return then&&then();setState('walk');face(d);var sec=Math.abs(d)/70;el.style.transition='left '+sec+'s linear';el.style.left=tx+'px';x=tx;walkT=setTimeout(function(){el.style.transition='left 0s';setState('sit');then&&then()},sec*1000)}
function stop(){if(state==='walk'){var cur=el.getBoundingClientRect().left;clearTimeout(walkT);el.style.transition='left 0s';el.style.left=cur+'px';x=cur;setState('sit')}}
function wake(){idleSince=Date.now();if(state==='sleep'){setState('sit');show('alert');busy=1;setTimeout(function(){busy=0;show('idle')},900)}}
var zt=null;function zloop(){clearInterval(zt);zt=setInterval(function(){if(state!=='sleep')return clearInterval(zt);var r=el.getBoundingClientRect(),z=document.createElement('div');z.className='ppz';z.textContent=Math.random()<.5?'z':'Z';z.style.left=(r.left+W()*.6)+'px';z.style.top=(r.top+6)+'px';document.body.appendChild(z);setTimeout(function(){z.remove()},2300)},1300)}
function sleep(){stop();setState('sleep');show('sleep');zloop()}
// frame animation (hand-drawn boil): tail sways while sitting, steps while walking
frameT=setInterval(function(){if(busy||RM)return;tick++;if(state==='walk')show(tick%2?'wag':'idle');else if(state==='sit'){if(mx!==null&&Date.now()-mt<2500){var cx=x+W()/2,cy=innerHeight-40;show(my<cy-260?'U':(mx<cx-90?'L':(mx>cx+90?'R':'idle')))}else show(tick%4<2?'idle':(tick%8<4?'sit2':'tail'))}},420);
// life
function think(){var idle=Date.now()-idleSince;if(busy||document.hidden){return}
 if(state==='sleep')return;
 if(idle>26000){return sleep()}
 var r=Math.random();
 if(state==='sit'){
  if(mx!==null&&Date.now()-mt<9000&&r<.5){walkTo(mx+(mx>x?-W()*.9:W()*.1),function(){show('curious');busy=1;setTimeout(function(){busy=0},900)});return}
  if(r<.45){walkTo(30+Math.random()*(innerWidth-120));return}
  if(r<.6){show('alert');busy=1;setTimeout(function(){busy=0},1100);return}
  if(r<.72){say(S[lang()][Math.random()*S[lang()].length|0],1500);return}
  if(r<.8){show('yawn');busy=1;setTimeout(function(){busy=0},1400);return}
 }}
setInterval(think,3200);
// input
addEventListener('mousemove',function(e){mx=e.clientX;my=e.clientY;mt=Date.now();if(state==='sleep')wake();idleSince=Date.now()},{passive:true});
addEventListener('scroll',function(){idleSince=Date.now();if(state==='sleep')wake()},{passive:true});
addEventListener('keydown',function(){idleSince=Date.now();if(state==='sleep')wake()});
addEventListener('touchstart',function(e){idleSince=Date.now();if(state==='sleep')wake()},{passive:true});
document.addEventListener('click',function(e){if(el.contains(e.target))return;if(e.target.closest&&e.target.closest('a,button,input,textarea,select,label,summary,[role=button]'))return;if(window.getSelection&&String(getSelection()))return;if(state==='sleep')wake();idleSince=Date.now();if(busy)return;walkTo(e.clientX-W()/2)});
el.addEventListener('click',function(e){e.stopPropagation();if(e.target===xb)return;idleSince=Date.now();if(state==='sleep'){wake();return}
 stop();var now=Date.now();clicks=clicks.filter(function(t){return now-t<3000});clicks.push(now);busy=1;el.classList.remove('j');void el.offsetWidth;el.classList.add('j');
 if(clicks.length>=5){show('dizzy');say('@_@',1800);clicks=[];setTimeout(function(){busy=0;show('idle')},2000);return}
 var pick=[['heart',''],['happy',''],['spark',''],['wink',''],['content','']][Math.random()*5|0];show(pick[0]);if(Math.random()<.4)say(S[lang()][Math.random()*S[lang()].length|0],1200);
 setTimeout(function(){busy=0;el.classList.remove('j');show('idle')},1300)});
xb.addEventListener('click',function(e){e.stopPropagation();try{localStorage.setItem('pp_pet','off')}catch(_){}clearInterval(frameT);clearInterval(zt);el.remove()});
addEventListener('resize',function(){var m=innerWidth-W()-8;if(x>m){x=m;el.style.left=x+'px'}});
// arrive: peek in once
setTimeout(function(){if(!RM){show('peek');busy=1;setTimeout(function(){busy=0;show('idle')},1200)}},400);
})();
