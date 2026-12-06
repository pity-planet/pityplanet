/* pityplanet cat companion v2.
   Lives at the bottom of the page. You can pick it up and drop it, pet it, throw it a reel or a fish,
   and it climbs onto things, naps, pokes buttons and follows your cursor.
   usage: <script src="../brand/pet.js" data-base="../"></script>   off: x on hover, or ?pet=0   on: ?pet=1 */
(function(){
var sc=document.currentScript,B=sc.getAttribute('data-base')||'',X=B+'assets/character/expressions/',O=B+'art/objects/';
try{if(/[?&]pet=0/.test(location.search))localStorage.setItem('pp_pet','off');if(/[?&]pet=1/.test(location.search))localStorage.removeItem('pp_pet');if(localStorage.getItem('pp_pet')==='off')return}catch(e){}
var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
var F={idle:'e01_normal',sit2:'p10_tail_curl',wag:'p22_happy_wag',tail:'p14_tail_wave',alert:'p06_ears_up_alert',L:'e11_look_left',R:'e12_look_right',U:'e13_look_up',happy:'e05_happy',heart:'x01_heart_eyes',spark:'e10_sparkle',sleep:'e17_sleep_dots',dizzy:'e07_dizzy',curious:'p18_curious',wink:'e06_wink',content:'x14_content',yawn:'x24_yawn',peek:'x22_peek',scared:'p19_scared',nerv:'p23_nervous',blush:'x07_blush',shy:'x13_shy',proud:'p20_proud'};
var S={en:['hi','hm','ok','almost','not yet','...'],ko:['안녕','음','응','거의','아직','...']};
var T={en:{reel:'throw the cat a reel',fish:'give the cat a fish',yum:'yum',oof:'oof',purr:'///',hm:'hm?'},ko:{reel:'고양이한테 릴 던져 주기',fish:'고양이한테 생선 주기',yum:'냠냠',oof:'아야',purr:'골골',hm:'음?'}};
function lang(){try{var l=localStorage.getItem('pp_lang');if(l==='ko'||l==='en')return l}catch(e){}return (navigator.language||'').slice(0,2)==='ko'?'ko':'en'}
function tx(k){return T[lang()][k]}

var css=document.createElement('style');
css.textContent='#ppcat{position:fixed;left:0;bottom:0;z-index:2147482000;width:64px;height:76px;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent;will-change:transform}#ppcat.g{cursor:grabbing}#ppcat .b{position:absolute;inset:0;transform-origin:50% 100%}#ppcat.g .b{transform-origin:50% 8%}#ppcat img{display:block;width:100%;height:100%;object-fit:contain;pointer-events:none;-webkit-user-drag:none}#ppcat .i{width:100%;height:100%;transform-origin:50% 100%}#ppcat.w .i{animation:ppstep .32s steps(2,jump-none) infinite}#ppcat.j .i{animation:ppjump .5s ease-out}#ppcat.q .i{animation:ppsq .28s ease-out}#ppcat.d .i{animation:ppdang .36s ease-in-out infinite;transform-origin:50% 8%}#ppcat.p .i{animation:ppwig .22s ease-in-out infinite}#ppcat.e .i{animation:ppnom .3s ease-in-out infinite}@keyframes ppstep{0%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-5px) rotate(3deg)}100%{transform:translateY(0) rotate(-3deg)}}@keyframes ppjump{40%{transform:translateY(-26px) rotate(-6deg)}100%{transform:none}}@keyframes ppsq{0%{transform:scale(1.15,.72)}60%{transform:scale(.94,1.08)}100%{transform:none}}@keyframes ppdang{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg) scaleY(1.04)}}@keyframes ppwig{0%,100%{transform:rotate(-3deg) scaleY(.98)}50%{transform:rotate(3deg) scaleY(1.02)}}@keyframes ppnom{0%,100%{transform:translateY(0)}50%{transform:translateY(3px) scaleY(.96)}}#ppcat .s{position:absolute;left:50%;bottom:84px;transform:translateX(-50%);white-space:nowrap;background:#F2EDE4;color:#0E0B14;border:2px solid #0E0B14;font:12px/1 Miraero,monospace;padding:4px 7px;box-shadow:2px 2px 0 #0E0B14;opacity:0;transition:opacity .2s;pointer-events:none}#ppcat .s.on{opacity:1}#ppcat .x{position:absolute;right:-6px;top:-4px;width:18px;height:18px;border-radius:50%;border:2px solid #0E0B14;background:#F2EDE4;color:#0E0B14;font:11px/13px monospace;text-align:center;padding:0;cursor:pointer;display:none}#ppcat:hover .x{display:block}.ppf{position:fixed;z-index:2147482000;font:700 16px Miraero,monospace;color:#B7AEE0;pointer-events:none;text-shadow:1px 1px 0 #0E0B14;animation:ppz 2.2s ease-out forwards}.ppf.r{color:#FF3B4E;font-size:18px;animation-duration:1.4s}@keyframes ppz{to{transform:translate(18px,-46px);opacity:0}}#ppdock{position:fixed;right:10px;bottom:10px;z-index:2147481000;display:flex;gap:8px}#ppdock button{width:38px;height:38px;border-radius:50%;border:3px solid #0E0B14;background:#F2EDE4;color:#0E0B14;padding:6px;cursor:pointer;box-shadow:2px 2px 0 #0E0B14;touch-action:manipulation}#ppdock button i{display:block;width:100%;height:100%;background:currentColor;-webkit-mask-position:center;mask-position:center;-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}#ppdock button.on{background:#FF3B4E;transform:translateY(-3px)}body.ppar,body.ppar *{cursor:crosshair!important}.ppitem{position:fixed;left:0;top:0;z-index:2147481500;pointer-events:none;will-change:transform}.ppitem.reel{width:26px;height:26px;border-radius:50%;background:radial-gradient(#0E0B14 0 16%,#F2EDE4 18% 30%,#FF3B4E 32% 62%,#0E0B14 64% 100%)}.ppitem.fish{width:34px;height:34px;border-radius:50%;background:#F2EDE4;border:3px solid #0E0B14;box-sizing:border-box;padding:3px}.ppitem.fish i{display:block;width:100%;height:100%;background:#0E0B14;-webkit-mask-position:center;mask-position:center;-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}.pp-poke{animation:ppwob .7s ease-in-out!important}@keyframes ppwob{0%,100%{transform:none}20%{transform:translateX(-5px) rotate(-3deg)}40%{transform:translateX(5px) rotate(3deg)}60%{transform:translateX(-3px) rotate(-1.5deg)}80%{transform:translateX(3px) rotate(1deg)}}@media(max-width:560px){#ppcat{width:52px;height:62px}#ppcat .s{bottom:68px}}@media(prefers-reduced-motion:reduce){#ppcat.w .i,#ppcat.j .i,#ppcat.d .i,#ppcat.p .i,#ppcat.e .i,#ppcat.q .i{animation:none}}';
document.head.appendChild(css);

var el=document.createElement('div');el.id='ppcat';el.setAttribute('role','img');el.setAttribute('aria-label','the pityplanet cat');
el.innerHTML='<div class="b"><div class="i"><img alt="" src="'+X+F.idle+'.png"></div></div><div class="s"></div><button class="x" type="button" aria-label="hide cat">×</button>';
document.body.appendChild(el);
var b=el.querySelector('.b'),ii=el.querySelector('.i'),img=el.querySelector('img'),sp=el.querySelector('.s'),xb=el.querySelector('.x');

// dock
var dock=document.createElement('div');dock.id='ppdock';
function dbtn(k,m){var d=document.createElement('button');d.type='button';d.dataset.k=k;d.setAttribute('aria-label',tx(k));d.title=tx(k);d.innerHTML='<i style="-webkit-mask-image:url('+O+m+');mask-image:url('+O+m+')"></i>';dock.appendChild(d);return d}
var bReel=dbtn('reel','tape_reel_11.svg'),bFish=dbtn('fish','fish_7.svg');
document.body.appendChild(dock);

// state
var W=function(){return el.offsetWidth||64},H=function(){return el.offsetHeight||76};
var x=Math.max(20,Math.random()*(innerWidth-120)),by=0,vx=0,vy=0,dir=1,tilt=0;
var mode='sit',target=0,perch=null,cands=[],idleSince=Date.now(),mx=null,my=null,mt=0,busy=0,tick=0,armed=null,item=null,toyHits=0,toyT=0,jump=null,dragging=null,suppress=0,purrUntil=0,zt=null,running=false,last=0;
var pre={};function load(n){if(!pre[n]){pre[n]=new Image();pre[n].src=X+F[n]+'.png'}}
['idle','sit2','wag','L','R','happy','heart','sleep','alert','dizzy','tail','scared','nerv','blush','content'].forEach(load);
function show(n){load(n);img.src=X+F[n]+'.png'}
function say(t,ms){sp.textContent=t;sp.classList.add('on');clearTimeout(say.t);say.t=setTimeout(function(){sp.classList.remove('on')},ms||1600)}
function flag(c,on){el.classList.toggle(c,!!on)}
function paint(){el.style.transform='translate3d('+x.toFixed(1)+'px,'+(-by).toFixed(1)+'px,0)';b.style.transform='rotate('+tilt.toFixed(1)+'deg) scaleX('+dir+')'}
function clampX(){x=Math.max(4,Math.min(innerWidth-W()-4,x))}
function float(t,cls,dx){var r=el.getBoundingClientRect(),z=document.createElement('div');z.className='ppf'+(cls?' '+cls:'');z.textContent=t;z.style.left=(r.left+W()*(.3+Math.random()*.4)+(dx||0))+'px';z.style.top=(r.top+4)+'px';document.body.appendChild(z);setTimeout(function(){z.remove()},2300)}
function kick(){if(!running){running=true;last=performance.now();requestAnimationFrame(loop)}}

// ---- perches
var SEL='h1,h2,h3,img:not(#ppcat img),button:not(#ppdock button):not(.x),.btn,a.tile,.tile,.card,.fig,.shot,figure,article,.pr,.st,.pl,.band,.day li,.facts,nav a';
function visibleEl(e){if(el.contains(e)||dock.contains(e)||(document.getElementById('ppm')||{contains:function(){return false}}).contains(e))return false;var r=e.getBoundingClientRect();if(r.width<70||r.height<16||r.top<70||r.top>innerHeight-70||r.left>innerWidth-30||r.right<30)return false;var s=getComputedStyle(e);if(s.visibility==='hidden'||s.display==='none'||s.position==='fixed'||s.opacity==='0')return false;return true}
function perches(){var out=[],all=document.querySelectorAll(SEL);for(var i=0;i<all.length&&out.length<70;i++){if(visibleEl(all[i]))out.push(all[i])}return out}
function perchRect(e){return e.getBoundingClientRect()}
function syncPerch(){if(!perch)return;if(!perch.isConnected){perch=null;return fall()}var r=perch.getBoundingClientRect();if(r.bottom<50||r.top>innerHeight-30||r.top<20){perch=null;return fall()}by=innerHeight-r.top;x=Math.max(r.left-W()*.3,Math.min(r.right-W()*.7,x));clampX();paint()}
addEventListener('scroll',function(){idleSince=Date.now();if(mode==='sleep')wake();if(perch&&mode!=='drag'&&mode!=='fall'&&mode!=='jump')syncPerch()},{passive:true});
addEventListener('resize',function(){clampX();if(perch)syncPerch();else{by=0;paint()}});

// ---- motion
function setMode(m){mode=m;flag('w',m==='walk'||m==='chase')}
function walkTo(tx_,then){if(RM){x=Math.max(4,Math.min(innerWidth-W()-4,tx_));paint();return then&&then()}var lo=4,hi=innerWidth-W()-4;if(perch){var r=perch.getBoundingClientRect();lo=Math.max(lo,r.left-W()*.3);hi=Math.min(hi,r.right-W()*.7)}target=Math.max(lo,Math.min(hi,tx_));if(Math.abs(target-x)<10){return then&&then()}walkTo.then=then;dir=target<x?-1:1;setMode('walk');kick()}
function stopWalk(){if(mode==='walk'||mode==='chase'){setMode('sit')}}
function land(speed){by=perch?by:0;vy=0;setMode('sit');flag('g',false);flag('d',false);tilt=0;flag('q',true);setTimeout(function(){flag('q',false)},300);paint();idleSince=Date.now();
 if(speed>1000){busy=1;show('dizzy');say(tx('oof'),1300);float('✦','r');setTimeout(function(){busy=0;show('idle')},1500)}
 else if(speed>420){busy=1;show(Math.random()<.5?'shy':'happy');setTimeout(function(){busy=0;show('idle')},900)}
 syncPerchMaybe()}
function syncPerchMaybe(){if(perch)syncPerch()}
function fall(){setMode('fall');flag('w',false);cands=perches();kick()}
function startJump(toEl,ex){var r=toEl?toEl.getBoundingClientRect():null;var tx_,tb;if(toEl){tx_=r.left+Math.random()*Math.max(1,r.width-W());tb=innerHeight-r.top}else{tx_=ex;tb=0}
 jump={t:0,dur:.5+Math.abs(tx_-x)/1400,x0:x,b0:by,x1:Math.max(4,Math.min(innerWidth-W()-4,tx_)),b1:tb,h:50+Math.max(0,(tb-by))*.4,el:toEl};dir=jump.x1<x?-1:1;setMode('jump');show('alert');perch=null;kick()}

function loop(now){var dt=Math.min(.05,(now-last)/1000);last=now;var again=false;
 if(mode==='drag'){again=true}
 else if(mode==='jump'&&jump){jump.t+=dt;var k=Math.min(1,jump.t/jump.dur);x=jump.x0+(jump.x1-jump.x0)*k;by=jump.b0+(jump.b1-jump.b0)*k+Math.sin(Math.PI*k)*jump.h;paint();if(k>=1){perch=jump.el;jump=null;land(0)}else again=true}
 else if(mode==='fall'){var pf=innerHeight-by;vy+=2200*dt;by-=vy*dt;x+=vx*dt;vx*=Math.pow(.2,dt);if(x<4){x=4;vx=Math.abs(vx)*.5}if(x>innerWidth-W()-4){x=innerWidth-W()-4;vx=-Math.abs(vx)*.5}var nf=innerHeight-by,cx=x+W()/2,hit=null;
  for(var i=0;i<cands.length;i++){var r=cands[i].getBoundingClientRect();if(r.top>=pf-2&&r.top<=nf+2&&cx>r.left-6&&cx<r.right+6){if(!hit||r.top<hit.top)hit={e:cands[i],top:r.top}}}
  if(hit){perch=hit.e;by=innerHeight-hit.top;var sp_=vy;vy=0;land(sp_)}else if(by<=0){by=0;var sp2=vy;perch=null;vy=0;land(sp2)}else{paint();again=true}}
 else if(mode==='walk'||mode==='chase'){var d=target-x,sp3=(mode==='chase'?190:70)*dt;if(Math.abs(d)<=sp3+.5){x=target;paint();var th=walkTo.then;walkTo.then=null;setMode('sit');if(th)th()}else{x+=Math.sign(d)*sp3;dir=d<0?-1:1;paint();again=true}if(perch)syncPerch()}
 // item physics
 if(item){stepItem(dt);again=true}
 if(mode==='fall'||mode==='jump'||mode==='walk'||mode==='chase'||mode==='drag')again=true;
 if(again)requestAnimationFrame(loop);else running=false}

// ---- items (toy reel / fish)
function throwItem(kind,px,py){if(item){item.el.remove();item=null}var e=document.createElement('div');e.className='ppitem '+kind;if(kind==='fish')e.innerHTML='<i style="-webkit-mask-image:url('+O+'fish_7.svg);mask-image:url('+O+'fish_7.svg)"></i>';document.body.appendChild(e);
 item={kind:kind,el:e,x:px,y:py,vx:(Math.random()-.5)*260,vy:-260,rot:0,rest:false,born:Date.now(),eating:false};toyHits=0;toyT=Date.now();stepItem(0);wake();idleSince=Date.now();setArmed(null);
 if(perch){perch=null;fall()}if(mode==='walk')setMode('sit');kick()}
function stepItem(dt){var it=item,s=it.kind==='reel'?26:34,floor=innerHeight-s-2;
 if(dt>0){it.vy+=1800*dt;it.y+=it.vy*dt;it.x+=it.vx*dt;if(it.x<2){it.x=2;it.vx=Math.abs(it.vx)*.6}if(it.x>innerWidth-s-2){it.x=innerWidth-s-2;it.vx=-Math.abs(it.vx)*.6}
  if(it.y>=floor){it.y=floor;if(Math.abs(it.vy)>140){it.vy=-it.vy*(it.kind==='reel'?.5:.25)}else it.vy=0;it.vx*=Math.pow(.25,dt)*(it.kind==='reel'?1.12:.9)}
  it.rot+=it.vx*dt*(it.kind==='reel'?1.1:.1)}
 it.el.style.transform='translate3d('+it.x.toFixed(1)+'px,'+it.y.toFixed(1)+'px,0) rotate('+it.rot.toFixed(0)+'deg)';
 // cat reaction
 if(mode==='drag'||mode==='fall'||mode==='jump'||it.eating)return;
 var cx=x+W()/2,ix=it.x+s/2,onGround=it.y>=floor-4;
 if(perch&&onGround){perch=null;startJump(null,ix-W()/2);return}
 if(by>0&&!perch)return;
 if(Date.now()-it.born>40000){it.el.remove();item=null;return}
 var near=Math.abs(cx-ix)<26&&onGround;
 if(it.kind==='reel'){if(it.done)return;
  if(near&&(!it.lastHit||Date.now()-it.lastHit>350)){it.lastHit=Date.now();toyHits++;var dr=ix<cx?-1:1;it.vx=dr*(280+Math.random()*120);it.vy=-460;dir=dr;flag('j',false);void el.offsetWidth;flag('j',true);setTimeout(function(){flag('j',false)},500);show(['happy','spark','wag'][toyHits%3]);if(toyHits===1)say('!',900);
   if(toyHits>=7||Date.now()-toyT>14000){it.done=true;setMode('sit');busy=1;show('content');setTimeout(function(){busy=0;show('idle')},1400);var old=it;setTimeout(function(){if(item===old){old.el.remove();item=null}},6000)}}
  else if(!near){setMode('chase');target=Math.max(4,Math.min(innerWidth-W()-4,ix-W()/2));dir=target<x?-1:1;walkTo.then=null}}
 else if(it.kind==='fish'){if(near){it.eating=true;setMode('sit');flag('e',true);busy=1;show('content');say(tx('yum'),1600);float('♥','r');setTimeout(function(){show('happy')},900);setTimeout(function(){flag('e',false);if(item===it){it.el.remove();item=null}busy=0;show('idle');idleSince=Date.now()-17000},2200)}
  else{setMode('chase');target=Math.max(4,Math.min(innerWidth-W()-4,ix-W()/2));dir=target<x?-1:1;walkTo.then=null}}}

function setArmed(k){armed=k;bReel.classList.toggle('on',k==='reel');bFish.classList.toggle('on',k==='fish');document.body.classList.toggle('ppar',!!k)}
dock.addEventListener('click',function(e){var bt=e.target.closest('button');if(!bt)return;e.stopPropagation();var k=bt.dataset.k;setArmed(armed===k?null:k);idleSince=Date.now()});
addEventListener('keydown',function(e){if(e.key==='Escape')setArmed(null);idleSince=Date.now();if(mode==='sleep')wake()});

// ---- sleeping / waking
function zloop(){clearInterval(zt);zt=setInterval(function(){if(mode!=='sleep')return clearInterval(zt);float(Math.random()<.5?'z':'Z')},1300)}
function sleep(){setMode('sit');mode='sleep';flag('w',false);show('sleep');zloop()}
function wake(){idleSince=Date.now();if(mode==='sleep'){setMode('sit');show('alert');busy=1;setTimeout(function(){busy=0;show('idle')},900)}}

// ---- frame boil
setInterval(function(){if(busy||RM||mode==='drag'||mode==='sleep'||mode==='fall'||mode==='jump')return;tick++;
 if(mode==='walk'||mode==='chase')show(tick%2?'wag':'idle');
 else if(mode==='sit'){if(Date.now()<purrUntil)show(tick%2?'blush':'content');else if(mx!==null&&Date.now()-mt<2500&&!perch){var cx=x+W()/2,cy=innerHeight-by-40;show(my<cy-260?'U':(mx<cx-90?'L':(mx>cx+90?'R':'idle')))}else show(tick%4<2?'idle':(tick%8<4?'sit2':'tail'))}},420);

// ---- autonomy
function think(){if(busy||document.hidden||mode==='drag'||mode==='fall'||mode==='jump'||item||RM&&false)return;var idle=Date.now()-idleSince;if(mode==='sleep')return;if(idle>26000)return sleep();if(mode!=='sit')return;if(RM)return;var r=Math.random(),n=perches();
 if(perch&&perch.isConnected){var t=perch.tagName;if((t==='A'||t==='BUTTON'||/\bbtn\b|\btile\b/.test(perch.className))&&r<.3){var pe=perch;show('wink');busy=1;pe.classList.add('pp-poke');setTimeout(function(){pe.classList.remove('pp-poke');busy=0;show('idle')},800);return}}
 if(mx!==null&&Date.now()-mt<9000&&r<.35&&!perch){walkTo(mx+(mx>x?-W()*.9:W()*.1),function(){show('curious');busy=1;setTimeout(function(){busy=0},900)});return}
 if(r<.3&&n.length){var pick=n[Math.random()*n.length|0];if(pick!==perch){startJump(pick);return}}
 if(r<.45&&perch&&Math.random()<.5){perch=null;startJump(null,x+(Math.random()-.5)*160);return}
 if(r<.6){walkTo(perch?x+(Math.random()-.5)*300:30+Math.random()*(innerWidth-120));return}
 if(r<.7){show('alert');busy=1;setTimeout(function(){busy=0},1100);return}
 if(r<.82){say(S[lang()][Math.random()*S[lang()].length|0],1500);return}
 if(r<.9){show('yawn');busy=1;setTimeout(function(){busy=0},1400)}}
setInterval(think,3200);

// ---- pointer: pet / pick up / click
var rub={lastX:null,dir:0,rev:0,t:0},hold=null,pstart=null,pv=[];
function rubMove(px){var now=Date.now();if(now-rub.t>1400){rub.rev=0;rub.dir=0}rub.t=now;if(rub.lastX!==null&&Math.abs(px-rub.lastX)>3){var d=px>rub.lastX?1:-1;if(rub.dir&&d!==rub.dir)rub.rev++;rub.dir=d}rub.lastX=px;
 if(rub.rev>=4&&mode!=='fall'&&mode!=='jump'&&!dragging){purrUntil=Date.now()+2600;if(mode!=='sleep'){setMode('sit')}else wake();busy=0;flag('p',true);show('blush');say(tx('purr'),1200);if(Math.random()<.5)float('♥','r');clearTimeout(rubMove.t);rubMove.t=setTimeout(function(){flag('p',false)},2700);rub.rev=2}}
function beginDrag(e){dragging={id:e.pointerId};mode='drag';flag('w',false);flag('g',true);flag('d',true);flag('q',false);perch=null;jump=null;busy=0;clearTimeout(hold);pv=[];show('scared');if(dragging.fl)clearInterval(dragging.fl);dragging.fl=setInterval(function(){if(mode==='drag')show(Math.random()<.5?'scared':'nerv')},180);say(tx('hm'),900);kick();moveDrag(e)}
function moveDrag(e){var now=performance.now();pv.push([now,e.clientX,e.clientY]);if(pv.length>6)pv.shift();var tx_=e.clientX-W()/2;var ty=e.clientY+H()*.82;var ox=x;x=Math.max(0,Math.min(innerWidth-W(),tx_));by=Math.max(0,Math.min(innerHeight-20,innerHeight-ty));var vxp=(x-ox);tilt+=((Math.max(-28,Math.min(28,vxp*1.6)))-tilt)*.35;paint()}
function endDrag(e){clearInterval(dragging.fl);var v=pv.length>1?pv[pv.length-1]:null,f=pv[0];var vxp=0,vyp=0;if(v&&f&&v[0]-f[0]>10){vxp=(v[1]-f[1])/(v[0]-f[0])*1000;vyp=(v[2]-f[2])/(v[0]-f[0])*1000}dragging=null;flag('g',false);flag('d',false);suppress=Date.now();idleSince=Date.now();
 vx=Math.max(-700,Math.min(700,vxp*.5));vy=Math.max(-900,Math.min(600,vyp*.5));tilt=0;paint();show('scared');fall()}
el.addEventListener('pointerdown',function(e){if(e.target===xb)return;if(e.button!==undefined&&e.button>0)return;e.preventDefault();try{el.setPointerCapture(e.pointerId)}catch(_){}idleSince=Date.now();if(mode==='sleep')wake();pstart={x:e.clientX,y:e.clientY,t:Date.now(),type:e.pointerType,moved:false};
 if(e.pointerType==='touch'||e.pointerType==='pen'){hold=setTimeout(function(){if(pstart&&!pstart.moved&&!dragging)beginDrag(e)},360)}});
el.addEventListener('pointermove',function(e){if(dragging){moveDrag(e);return}
 if(pstart){var d=Math.hypot(e.clientX-pstart.x,e.clientY-pstart.y);if(d>7){pstart.moved=true;if(pstart.type==='mouse'||pstart.type===undefined){beginDrag(e);return}else{clearTimeout(hold);rubMove(e.clientX);return}}}
 else if(e.pointerType==='mouse')rubMove(e.clientX)});
function up(e){clearTimeout(hold);if(dragging){endDrag(e);pstart=null;return}
 if(!pstart)return;var ps=pstart;pstart=null;if(ps.moved)return;
 // plain click
 suppress=Date.now();idleSince=Date.now();if(mode==='sleep'){wake();return}if(mode==='fall'||mode==='jump')return;
 setMode('sit');var now=Date.now();up.c=(up.c||[]).filter(function(t){return now-t<3000});up.c.push(now);busy=1;flag('j',false);void el.offsetWidth;flag('j',true);
 if(up.c.length>=5){show('dizzy');say('@_@',1800);up.c=[];setTimeout(function(){busy=0;flag('j',false);show('idle')},2000);return}
 var pk=['heart','happy','spark','wink','content'][Math.random()*5|0];show(pk);if(Math.random()<.4)say(S[lang()][Math.random()*S[lang()].length|0],1200);setTimeout(function(){busy=0;flag('j',false);show('idle')},1300)}
el.addEventListener('pointerup',up);el.addEventListener('pointercancel',function(e){clearTimeout(hold);if(dragging)endDrag(e);pstart=null});
xb.addEventListener('click',function(e){e.stopPropagation();try{localStorage.setItem('pp_pet','off')}catch(_){}clearInterval(zt);if(item)item.el.remove();dock.remove();el.remove()});

// ---- page-level: cursor follow, tap to call, armed throw
addEventListener('mousemove',function(e){mx=e.clientX;my=e.clientY;mt=Date.now();if(mode==='sleep')wake();idleSince=Date.now()},{passive:true});
document.addEventListener('click',function(e){if(Date.now()-suppress<350)return;if(el.contains(e.target)||dock.contains(e.target))return;
 if(armed){e.preventDefault();e.stopPropagation();throwItem(armed,e.clientX-13,e.clientY-13);return}
 if(e.target.tagName==='IMG'||(e.target.closest&&e.target.closest('a,button,input,textarea,select,label,summary,[role=button],.ppm-lb')))return;if(window.getSelection&&String(getSelection()))return;if(mode==='sleep')wake();idleSince=Date.now();if(busy||mode==='drag'||mode==='fall'||mode==='jump')return;walkTo(e.clientX-W()/2)},true);
addEventListener('touchstart',function(){idleSince=Date.now();if(mode==='sleep')wake()},{passive:true});

paint();
// debug handle (read-only helpers for tests)
window.ppCat={get mode(){return mode},get x(){return x},get by(){return by},get perch(){return perch&&(perch.className||perch.tagName)},get item(){return item&&item.kind},jumpTo:function(e){startJump(e)},fall:fall};
setTimeout(function(){if(!RM){show('peek');busy=1;setTimeout(function(){busy=0;show('idle')},1200)}},400);
})();
