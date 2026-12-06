/* background music: a cozy loop. starts on the first tap/click (browser rule), mute toggle remembered across pages.
   usage: <script src="../brand/music.js" data-base="../"></script> */
(function(){
var sc=document.currentScript,B=new URL(sc.getAttribute('data-base')||'./',document.baseURI).href,URL_=B+'assets/music/cozy_loop.mp3';
var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
var vplaying=new Set(),muted=get('pp_music')==='off',ctx=null,gain=null,src=null,buf=null,started=false,t0=0,off=0,loading=false;
function lang(){var l=get('pp_lang');return l==='ko'||l==='en'?l:((navigator.language||'').slice(0,2)==='ko'?'ko':'en')}
var css=document.createElement('style');
css.textContent='#ppmus{position:fixed;right:10px;bottom:58px;z-index:2147481000;width:38px;height:38px;border-radius:50%;border:3px solid #0E0B14;background:#F2EDE4;color:#0E0B14;font:20px/1 sans-serif;cursor:pointer;box-shadow:2px 2px 0 #0E0B14;padding:0;touch-action:manipulation}#ppmus.m:after{content:"";position:absolute;left:6px;right:6px;top:50%;border-top:3px solid #FF3B4E;transform:rotate(-40deg)}#ppmus.w{animation:ppmw 1.6s ease-in-out infinite}@keyframes ppmw{50%{transform:translateY(-3px)}}#ppmh{position:fixed;right:56px;bottom:66px;z-index:2147481000;background:#F2EDE4;color:#0E0B14;border:2px solid #0E0B14;font:12px/1 Miraero,monospace;padding:5px 8px;box-shadow:2px 2px 0 #0E0B14;pointer-events:none;transition:opacity .4s}@media(prefers-reduced-motion:reduce){#ppmus.w{animation:none}}';
document.head.appendChild(css);
var bt=document.createElement('button');bt.id='ppmus';bt.type='button';bt.textContent='♪';document.body.appendChild(bt);
var hint=document.createElement('div');hint.id='ppmh';
function label(){var ko=lang()==='ko';bt.setAttribute('aria-label',muted?(ko?'음악 켜기':'music on'):(ko?'음악 끄기':'music off'));bt.title=bt.getAttribute('aria-label');hint.textContent=ko?'아무 데나 누르면 음악이 나와요':'tap anywhere for music'}
function paint(){bt.classList.toggle('m',muted);label()}
paint();
function pos(){return ctx&&started&&buf?((off+(ctx.currentTime-t0))%buf.duration):parseFloat(get('pp_music_pos')||'0')}
function save(){if(started&&buf)set('pp_music_pos',pos().toFixed(2))}
setInterval(save,1500);addEventListener('pagehide',save);
function play(){if(started||!buf||muted)return;src=ctx.createBufferSource();src.buffer=buf;src.loop=true;src.connect(gain);off=parseFloat(get('pp_music_pos')||'0')%buf.duration||0;t0=ctx.currentTime;src.start(0,off);started=true;gain.gain.cancelScheduledValues(ctx.currentTime);gain.gain.setValueAtTime(0,ctx.currentTime);gain.gain.linearRampToValueAtTime(vplaying.size?0:.32,ctx.currentTime+.6);hint.remove();paint()}
function boot(){if(ctx||muted){return}ctx=new AC();gain=ctx.createGain();gain.gain.value=0;gain.connect(ctx.destination);
 if(ctx.state==='suspended')ctx.resume();
 if(!loading){loading=true;fetch(URL_).then(function(r){return r.arrayBuffer()}).then(function(a){return new Promise(function(res,rej){ctx.decodeAudioData(a,res,rej)})}).then(function(b){buf=b;play()}).catch(function(){})}}
function gesture(){if(muted)return;if(!ctx)boot();else if(ctx.state==='suspended')ctx.resume();if(buf&&!started)play()}
['pointerdown','pointermove','mousemove','keydown','touchstart','touchend','wheel','scroll','click'].forEach(function(ev){addEventListener(ev,function(e){if(e.target===bt)return;gesture()},{passive:true,capture:true})});
if(document.readyState==='loading')addEventListener('DOMContentLoaded',gesture);else gesture();
bt.addEventListener('click',function(e){e.stopPropagation();
 if(muted){muted=false;set('pp_music','on');ctx?(ctx.state==='suspended'&&ctx.resume(),buf&&!started?play():(gain.gain.cancelScheduledValues(ctx.currentTime),gain.gain.linearRampToValueAtTime(vplaying.size?0:.32,ctx.currentTime+.8))):boot();paint()}
 else{muted=true;set('pp_music','off');if(gain){gain.gain.cancelScheduledValues(ctx.currentTime);gain.gain.linearRampToValueAtTime(0,ctx.currentTime+.5)}paint()}});
/* pause the music while a video with sound is playing */
function duck(){if(!ctx||!gain||muted||!started)return;gain.gain.cancelScheduledValues(ctx.currentTime);gain.gain.setValueAtTime(gain.gain.value,ctx.currentTime);gain.gain.linearRampToValueAtTime(vplaying.size?0:.32,ctx.currentTime+.4)}
function isV(e){return e.target&&e.target.tagName==='VIDEO'&&!e.target.muted}
document.addEventListener('play',function(e){if(isV(e)){vplaying.add(e.target);duck()}},true);
['pause','ended','emptied'].forEach(function(ev){document.addEventListener(ev,function(e){if(e.target&&e.target.tagName==='VIDEO'&&vplaying.delete(e.target))duck()},true)});
document.addEventListener('volumechange',function(e){if(e.target&&e.target.tagName==='VIDEO'){if(e.target.muted){if(vplaying.delete(e.target))duck()}else if(!e.target.paused){vplaying.add(e.target);duck()}}},true);
window.__ppMuted=function(){return muted};Object.defineProperty(window,'__ppGain',{get:function(){return gain}});Object.defineProperty(window,'__ppCtx',{get:function(){return ctx}});
document.addEventListener('visibilitychange',function(){if(!ctx)return;if(document.hidden)ctx.suspend();else if(!muted)ctx.resume()});
})();

/* soft navigation: keep the page (and the music) alive when moving between simple pages */
(function(){
if(window.__ppNav)return;window.__ppNav=1;
var sc=document.currentScript,B=sc.getAttribute('data-base')||'',root=new URL(B||'./',location.href).pathname;
var OK=/^(|index\.html|about\/|character\/|doodles\/|drop\/|products\/|bible\/|instagram\/|morph\/|paint\/|posters\/|reels\/|sketches\/|webtoon\/|zine\/)(index\.html)?$/;
function rel(u){var p=u.pathname;if(p.indexOf(root)!==0)return null;return p.slice(root.length)}
function ok(u){if(u.origin!==location.origin)return false;var r=rel(u);return r!==null&&OK.test(r)}
var KEEP=/^(ppcat|ppdock|pplb|ppmus|ppmh)$/;
var busy=false;
function fadeOut(){var g=window.__ppGain,c=window.__ppCtx;if(g&&c&&!window.__ppMuted()){g.gain.cancelScheduledValues(c.currentTime);g.gain.linearRampToValueAtTime(0,c.currentTime+.25)}}
function runScripts(list,base){return list.reduce(function(p,old){return p.then(function(){return new Promise(function(res){
 var n=document.createElement('script');for(var i=0;i<old.attributes.length;i++)n.setAttribute(old.attributes[i].name,old.attributes[i].value);
 if(old.src){
  var f=old.getAttribute('src');if(/(^|\/)brand\/(music|pet|lightbox)\.js/.test(f)){return res()}
  n.src=new URL(f,base).href;n.onload=n.onerror=function(){res()};document.head.appendChild(n)
 }else{n.text=old.text;document.head.appendChild(n);res()}
})})},Promise.resolve())}
function swap(url,push){
 if(busy)return;busy=true;
 fetch(url.href,{credentials:'same-origin'}).then(function(r){if(!r.ok||!/html/.test(r.headers.get('content-type')||''))throw 0;return r.text()}).then(function(t){
  var d=new DOMParser().parseFromString(t,'text/html');
  if(push)history.pushState(null,'',url.href);
  // head: drop page-owned nodes, keep widget styles
  Array.prototype.slice.call(document.head.children).forEach(function(e){
   if(e.tagName==='STYLE'&&/#pp(cat|dock|lb|mus|mh)/.test(e.textContent))return;
   if(e.tagName==='META'&&(e.name==='viewport'||e.getAttribute('charset')))return;
   e.remove()});
  var scripts=[];
  Array.prototype.slice.call(d.head.children).forEach(function(e){
   if(e.tagName==='SCRIPT'){scripts.push(e);return}
   if(e.tagName==='META'&&(e.name==='viewport'||e.getAttribute('charset')))return;
   document.head.appendChild(document.importNode(e,true))});
  document.title=d.title;
  // body
  Array.prototype.slice.call(document.body.children).forEach(function(e){
   if(KEEP.test(e.id)||/^ppf|ppitem/.test(e.className||''))return;e.remove()});
  ['class','style'].forEach(function(a){document.body.removeAttribute(a);if(d.body.hasAttribute(a))document.body.setAttribute(a,d.body.getAttribute(a))});
  document.documentElement.lang=d.documentElement.lang||document.documentElement.lang;
  Array.prototype.slice.call(d.body.childNodes).forEach(function(e){
   if(e.nodeType===1&&e.tagName==='SCRIPT'){scripts.push(e);return}
   document.body.insertBefore(document.importNode(e,true),document.body.firstChild&&document.getElementById('ppcat')||null)});
  var h=url.hash;scrollTo(0,0);
  return runScripts(scripts,url.href).then(function(){
   // pages that never included the widgets still get them kept; add them if the page is new to this session
   if(h){var el=document.getElementById(h.slice(1));if(el)el.scrollIntoView()}
   busy=false;
  });
 }).catch(function(){busy=false;location.href=url.href});
}
document.addEventListener('click',function(e){
 if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
 var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.target||a.hasAttribute('download'))return;
 var u=new URL(a.href,location.href);if(u.origin!==location.origin)return;
 if(u.pathname===location.pathname&&u.search===location.search&&u.hash)return;
 var here=ok(new URL(location.href));
 if(here&&ok(u)){e.preventDefault();swap(u,true)}
 else if(u.pathname!==location.pathname){ if(here&&rel(u)!==null){e.preventDefault();fadeOut();setTimeout(function(){location.href=u.href},260)} }
},false);
addEventListener('popstate',function(){var u=new URL(location.href);if(ok(u))swap(u,false);else location.reload()});
})();
