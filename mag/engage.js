(function(){
var d=document,h=d.documentElement;
function ko(){return h.lang==='ko'}
function rd(k,f){try{var v=JSON.parse(localStorage.getItem(k));return v==null?f:v}catch(e){return f}}
function wr(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var bars=[].slice.call(d.querySelectorAll('.act')),counts={},busy={};
function saved(){var s=rd('ww_saved',[]);return Array.isArray(s)?s:[]}
function liked(){var l=rd('ww_liked',{});return l&&typeof l==='object'?l:{}}
function say(bar,t){var m=bar.querySelector('.act-msg');if(!m)return;m.textContent=t;clearTimeout(m._t);m._t=setTimeout(function(){m.textContent=''},2600)}
function msg(bar,k,e){say(bar,ko()?k:e)}
function paint(){var s=saved(),l=liked();
 bars.forEach(function(b){var id=b.getAttribute('data-id'),lk=b.querySelector('.ab-like'),sv=b.querySelector('.ab-save'),ls=b.querySelector('.ab-list .sn');
  if(lk){lk.setAttribute('aria-pressed',l[id]?'true':'false');var c=lk.querySelector('.cnt'),n=counts[id];if(c){if(typeof n==='number'&&n>0){c.textContent=n;c.hidden=false}else c.hidden=true}}
  if(sv)sv.setAttribute('aria-pressed',s.some(function(x){return x.id===id})?'true':'false');
  if(ls){if(s.length){ls.textContent=s.length;ls.hidden=false}else ls.hidden=true}})}
function url(b){return (b.getAttribute('data-base')||'https://webwobble.kr/')+b.getAttribute('data-p')}
function title(b){return b.getAttribute(ko()?'data-tk':'data-te')||d.title}
function copy(t,done){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,done)}else{var x=d.createElement('textarea');x.value=t;x.setAttribute('readonly','');x.style.position='fixed';x.style.opacity='0';d.body.appendChild(x);x.select();try{d.execCommand('copy')}catch(e){}x.remove();done()}}
function api(b,path,opt){var a=b.getAttribute('data-api');if(!a)return null;return fetch(a.replace(/\/$/,'')+path,opt)}
function loadCounts(){var b=bars[0];if(!b||!b.getAttribute('data-api'))return;var ids=b.getAttribute('data-id');
 var r=api(b,'/likes?ids='+encodeURIComponent(ids));if(!r)return;r.then(function(x){return x.json()}).then(function(j){for(var k in j)counts[k]=j[k];paint()}).catch(function(){})}
function loadKakao(key,cb){if(window.Kakao&&Kakao.isInitialized&&Kakao.isInitialized())return cb(true);
 var s=d.createElement('script');s.src='https://t1.kakaocdn.net/kakao_js_sdk/2.7.4/kakao.min.js';s.async=true;s.crossOrigin='anonymous';
 s.onload=function(){try{if(!Kakao.isInitialized())Kakao.init(key);cb(true)}catch(e){cb(false)}};s.onerror=function(){cb(false)};d.head.appendChild(s)}
function act(btn){var b=btn.closest('.act'),id=b&&b.getAttribute('data-id'),a=btn.getAttribute('data-act');
 if(a==='like'){var l=liked(),on=!l[id];if(on)l[id]=1;else delete l[id];wr('ww_liked',l);
  if(typeof counts[id]==='number')counts[id]=Math.max(0,counts[id]+(on?1:-1));
  var r=api(b,'/like',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:id,on:on})});
  if(r)r.then(function(x){return x.json()}).then(function(j){if(j&&typeof j.n==='number'){counts[id]=j.n;paint()}}).catch(function(){});
  paint();msg(b,on?'좋아요를 눌렀다':'좋아요를 취소했다',on?'Liked':'Like removed')}
 else if(a==='save'){var s=saved(),i=s.findIndex(function(x){return x.id===id});
  if(i>=0){s.splice(i,1);msg(b,'저장을 취소했다','Removed from saved')}
  else{s.unshift({id:id,u:b.getAttribute('data-p'),tk:b.getAttribute('data-tk'),te:b.getAttribute('data-te'),d:b.getAttribute('data-d'),i:b.getAttribute('data-iss'),t:Date.now()});msg(b,'저장했다. 저장한 글에서 다시 볼 수 있다','Saved. Find it under Saved')}
  wr('ww_saved',s);paint()}
 else if(a==='copy'){copy(url(b),function(){msg(b,'링크를 복사했다','Link copied')})}
 else if(a==='native'){if(navigator.share)navigator.share({title:title(b),url:url(b)}).catch(function(){})}
 else if(a==='kakao'){var key=b.getAttribute('data-kakao'),u=url(b);
  var fb=function(){if(navigator.share){navigator.share({title:title(b),url:u}).catch(function(){})}else copy(u,function(){msg(b,'링크를 복사했다. 카카오톡 대화창에 붙여넣으면 된다','Link copied. Paste it into KakaoTalk')})};
  if(!key)return fb();
  loadKakao(key,function(ok){if(!ok)return fb();try{Kakao.Share.sendDefault({objectType:'feed',content:{title:title(b),description:'.webwobble',imageUrl:b.getAttribute('data-og'),link:{mobileWebUrl:u,webUrl:u}},buttons:[{title:ko()?'글 읽기':'Read',link:{mobileWebUrl:u,webUrl:u}}]})}catch(e){fb()}})}}
d.addEventListener('click',function(e){
 var sns=e.target.closest('.act a[data-sns]');
 if(sns){var b=sns.closest('.act'),u=encodeURIComponent(url(b)),t=encodeURIComponent(title(b)),k=sns.getAttribute('data-sns');
  sns.href=k==='x'?'https://x.com/intent/post?text='+t+'&url='+u:k==='fb'?'https://www.facebook.com/sharer/sharer.php?u='+u:'https://www.threads.com/intent/post?text='+encodeURIComponent(title(b)+'\n'+url(b));return}
 var btn=e.target.closest('.act [data-act]');if(btn)act(btn)});
if(navigator.share)d.querySelectorAll('.act [data-act=native]').forEach(function(n){n.hidden=false});
window.addEventListener('storage',paint);
paint();loadCounts();
/* /saved/ list */
var list=d.querySelector('.svl');
if(list){var b0=list.getAttribute('data-b')||'',em=d.querySelector('.svempty'),clr=d.querySelector('[data-act=clear]');
 function mk(tag,cls,txt){var n=d.createElement(tag);if(cls)n.className=cls;if(txt!=null)n.textContent=txt;return n}
 function pair(cls,en,k){var s=mk('span');s.appendChild(mk('span','en',en));s.appendChild(mk('span','ko',k));return s}
 function render(){var s=saved();list.textContent='';em.hidden=s.length>0;if(clr)clr.hidden=!s.length;
  s.forEach(function(x){var li=mk('li'),a=mk('a','st');a.href=b0+x.u;a.appendChild(mk('span','en',x.te||x.tk));a.appendChild(mk('span','ko',x.tk||x.te));li.appendChild(a);
   var m=mk('div','sm',(x.i?'No.'+x.i+' · ':'')+(x.d||''));li.appendChild(m);
   var r=mk('button','ab rm');r.type='button';r.setAttribute('data-rm',x.id);r.appendChild(mk('span','tx')).appendChild(pair('','Remove','삭제'));li.appendChild(r);list.appendChild(li)})}
 d.addEventListener('click',function(e){var r=e.target.closest('[data-rm]');if(r){wr('ww_saved',saved().filter(function(x){return x.id!==r.getAttribute('data-rm')}));render();return}
  if(e.target.closest('[data-act=clear]')){if(confirm(ko()?'저장한 글을 모두 지울까?':'Remove all saved articles?')){wr('ww_saved',[]);render()}}});
 window.addEventListener('storage',render);render()}
})();