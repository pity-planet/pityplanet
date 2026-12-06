/* background music: a cozy loop. starts on the first tap/click (browser rule), mute toggle remembered across pages.
   usage: <script src="../brand/music.js" data-base="../"></script> */
(function(){
var sc=document.currentScript,B=sc.getAttribute('data-base')||'',URL_=B+'assets/music/cozy_loop.mp3';
var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
var muted=get('pp_music')==='off',ctx=null,gain=null,src=null,buf=null,started=false,t0=0,off=0,loading=false;
function lang(){var l=get('pp_lang');return l==='ko'||l==='en'?l:((navigator.language||'').slice(0,2)==='ko'?'ko':'en')}
var css=document.createElement('style');
css.textContent='#ppmus{position:fixed;right:10px;bottom:58px;z-index:2147481000;width:38px;height:38px;border-radius:50%;border:3px solid #0E0B14;background:#F2EDE4;color:#0E0B14;font:20px/1 sans-serif;cursor:pointer;box-shadow:2px 2px 0 #0E0B14;padding:0;touch-action:manipulation}#ppmus.m:after{content:"";position:absolute;left:6px;right:6px;top:50%;border-top:3px solid #FF3B4E;transform:rotate(-40deg)}#ppmus.w{animation:ppmw 1.6s ease-in-out infinite}@keyframes ppmw{50%{transform:translateY(-3px)}}#ppmh{position:fixed;right:56px;bottom:66px;z-index:2147481000;background:#F2EDE4;color:#0E0B14;border:2px solid #0E0B14;font:12px/1 Miraero,monospace;padding:5px 8px;box-shadow:2px 2px 0 #0E0B14;pointer-events:none;transition:opacity .4s}@media(prefers-reduced-motion:reduce){#ppmus.w{animation:none}}';
document.head.appendChild(css);
var bt=document.createElement('button');bt.id='ppmus';bt.type='button';bt.textContent='♪';document.body.appendChild(bt);
var hint=document.createElement('div');hint.id='ppmh';
function label(){var ko=lang()==='ko';bt.setAttribute('aria-label',muted?(ko?'음악 켜기':'music on'):(ko?'음악 끄기':'music off'));bt.title=bt.getAttribute('aria-label');hint.textContent=ko?'아무 데나 누르면 음악이 나와요':'tap anywhere for music'}
function paint(){bt.classList.toggle('m',muted);bt.classList.toggle('w',!muted&&!started);label()}
paint();
if(!muted){document.body.appendChild(hint);setTimeout(function(){hint.style.opacity='0'},6000);setTimeout(function(){hint.remove()},6600)}
function pos(){return ctx&&started&&buf?((off+(ctx.currentTime-t0))%buf.duration):parseFloat(get('pp_music_pos')||'0')}
function save(){if(started&&buf)set('pp_music_pos',pos().toFixed(2))}
setInterval(save,1500);addEventListener('pagehide',save);
function play(){if(started||!buf||muted)return;src=ctx.createBufferSource();src.buffer=buf;src.loop=true;src.connect(gain);off=parseFloat(get('pp_music_pos')||'0')%buf.duration||0;t0=ctx.currentTime;src.start(0,off);started=true;gain.gain.cancelScheduledValues(ctx.currentTime);gain.gain.setValueAtTime(0,ctx.currentTime);gain.gain.linearRampToValueAtTime(.32,ctx.currentTime+2.5);hint.remove();paint()}
function boot(){if(ctx||muted){return}ctx=new AC();gain=ctx.createGain();gain.gain.value=0;gain.connect(ctx.destination);
 if(ctx.state==='suspended')ctx.resume();
 if(!loading){loading=true;fetch(URL_).then(function(r){return r.arrayBuffer()}).then(function(a){return new Promise(function(res,rej){ctx.decodeAudioData(a,res,rej)})}).then(function(b){buf=b;play()}).catch(function(){})}}
function gesture(){if(muted)return;if(!ctx)boot();else if(ctx.state==='suspended')ctx.resume();if(buf&&!started)play()}
['pointerdown','keydown','touchend'].forEach(function(ev){addEventListener(ev,function(e){if(e.target===bt)return;gesture()},{passive:true,capture:true})});
bt.addEventListener('click',function(e){e.stopPropagation();
 if(muted){muted=false;set('pp_music','on');ctx?(ctx.state==='suspended'&&ctx.resume(),buf&&!started?play():(gain.gain.cancelScheduledValues(ctx.currentTime),gain.gain.linearRampToValueAtTime(.32,ctx.currentTime+.8))):boot();paint()}
 else{muted=true;set('pp_music','off');if(gain){gain.gain.cancelScheduledValues(ctx.currentTime);gain.gain.linearRampToValueAtTime(0,ctx.currentTime+.5)}paint()}});
document.addEventListener('visibilitychange',function(){if(!ctx)return;if(document.hidden)ctx.suspend();else if(!muted)ctx.resume()});
})();
