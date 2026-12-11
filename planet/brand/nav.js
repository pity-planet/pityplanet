/* The one site header and menu, used by every page.
   usage: <script src="../brand/nav.js" data-base="../"></script>
   data-mode="float": for full-screen pages (games). No bar; a small button opens the same menu.
   A page's own language button (#lg) is moved into the header; without one, a toggle is added. */
(function(){
var s=document.currentScript,b=s.getAttribute('data-base')||'',float=s.getAttribute('data-mode')==='float';
var abs=new URL(b||'./',document.baseURI).href,p=location.pathname.replace(/index\.html$/,'');
var T=[
['about/','about','소개',[['about/#bible','world bible','세계관 바이블'],['about/#cat','the cat','고양이'],['about/#zine','lookbook zine','룩북 진'],['about/#artist','artist','아티스트'],['instagram/','instagram','인스타']]],
['map/','map','지도',[]],
['sketches/','sketchbook','스케치북',[]],
['drop/','drop','드롭',[['drop/#ins','01 instruments','01 악기'],['drop/#drop','02 first light','02 first light'],['drop/#imp','03 impossible','03 불가능한 것들']]],
['doodles/','doodles','낙서',[['doodles/','doodles','낙서'],['doodles/#paint','paint','칠하기'],['films/','films','영상']]],
['play/','play','게임',[['escape/','escape','방탈출'],['twine/','stories','이야기'],['instruments/','instruments','악기'],['pixelgame/','pixel run','픽셀 게임']]],
['../','magazine','매거진',[]]];
var L=T.map(function(t){return [t[0],t[1],t[2]]});
var C='#F2EDE4',K='#0E0B14',R='#FF3B4E',LI='#B7AEE0';
var css=document.createElement('style');
css.textContent='.ppbar,.ppbar *{box-sizing:border-box}.ppbar{position:fixed;left:0;right:0;top:0;z-index:2147482000;margin:0;background:'+C+';color:'+K+';border-bottom:3px solid '+K+';font:15px/1.3 Miraero,MiraeroNormal,monospace;width:100%;box-sizing:border-box}'
+'.ppbar .in{width:100%;max-width:1120px;margin:0 auto;padding:0 20px;display:flex;align-items:center;gap:26px;min-height:78px}'
+'.ppbar .lg0{flex:none;display:block}.ppbar .lg0 img{display:block;height:54px;width:auto}'
+'.ppbar .nv{display:flex;gap:4px 22px;flex:1;white-space:nowrap}.ppbar .it{position:relative}.ppbar .sub{display:none;position:absolute;left:-12px;top:100%;padding-top:14px;min-width:190px;z-index:3}.ppbar .sub div{background:'+C+';border:3px solid '+K+';box-shadow:4px 4px 0 '+K+'}.ppbar .sub a{display:block;padding:8px 14px;border:0;border-bottom:1px solid '+K+';font-size:15px}.ppbar .sub a:last-child{border:0}.ppbar .sub a:hover{background:'+LI+';border-color:'+K+'}.ppbar .it:hover .sub,.ppbar .it.o .sub{display:block}.ppbar .it>a.hs:after{content:"";display:inline-block;margin-left:6px;border:4px solid transparent;border-top-color:'+K+';border-bottom:0;vertical-align:middle}'
+'.ppbar .nv a{color:'+K+';text-decoration:none;font-size:16px;padding:3px 0;border-bottom:3px solid transparent}.ppbar .nv a:hover{border-color:'+R+'}.ppbar .nv a.on{border-color:'+K+'}'
+'.ppbar #lg,.ppbar .lgb{font:inherit!important;font-size:14px!important;background:'+K+'!important;color:'+C+'!important;border:0!important;padding:7px 12px!important;cursor:pointer;flex:none;margin:0!important;position:static!important;box-shadow:none!important;border-radius:0!important;width:auto!important;height:auto!important}.ppbar #lg:hover,.ppbar .lgb:hover{background:'+R+'!important}'
+'@media(max-width:700px){.ppbar .in{flex-wrap:wrap;gap:6px 12px;min-height:0;padding-top:8px;padding-bottom:6px}.ppbar .lg0 img{height:40px}.ppbar .nv{order:3;flex:1 0 100%;gap:2px 16px;flex-wrap:wrap;white-space:normal}.ppbar .it{position:static}.ppbar .sub{position:static;flex:1 0 100%;padding:4px 0 6px;min-width:0}.ppbar .sub div{box-shadow:none;border-width:2px}.ppbar .it:hover .sub{display:none}.ppbar .it.o .sub{display:block}.ppbar .it{display:contents}.ppbar .it>a{padding:4px 0}.ppbar #lg,.ppbar .lgb{margin-left:auto!important}}'
+'#ppm{position:fixed;left:8px;top:8px;z-index:2147483000;font:15px/1.3 Miraero,MiraeroNormal,monospace}#ppm>button{display:flex;align-items:center;gap:8px;background:'+C+';color:'+K+';border:3px solid '+K+';padding:4px 10px;cursor:pointer;font:inherit}#ppm>button img{height:24px;width:auto;display:block}'
+'#ppm .nv{display:none;margin-top:6px;background:'+C+';border:3px solid '+K+';min-width:200px;max-height:80vh;overflow:auto}#ppm.o nav{display:block}#ppm .nv a{display:flex;justify-content:space-between;gap:18px;padding:9px 14px;color:'+K+';text-decoration:none;border-bottom:1px solid '+K+'}#ppm .nv a:last-child{border:0}#ppm .nv a:hover,#ppm .nv a.on{background:'+LI+'}#ppm .nv a.sb{padding-left:30px;font-size:14px;opacity:.9}#ppm .nv a i{font-style:normal;opacity:.65}';
document.head.appendChild(css);
// remove any older menu or header
Array.prototype.slice.call(document.querySelectorAll('#ppm,header.bar,.ppbar,.ppsp')).forEach(function(e){var l=e.querySelector&&e.querySelector('#lg');if(l&&!float){document.body.appendChild(l)}e.remove()});
function on(x){return p.indexOf('/'+x[0])>-1}
var logo='<img src="'+abs+'assets/logo/wordmark_ink_transparent.png" alt="pityplanet" width="1930" height="452">';
function lang(){var l=null;try{l=localStorage.getItem('pp_lang')}catch(e){}return l==='ko'||l==='en'?l:document.documentElement.lang==='ko'?'ko':'en'}
if(float){
 var d=document.createElement('div');d.id='ppm';
 d.innerHTML='<button type="button" aria-expanded="false"><img src="'+abs+'assets/logo/wordmark_ink_transparent.png" alt="pityplanet"><span>☰</span></button><div class="nv"><a href="'+abs+'">home<i>홈</i></a>'+T.map(function(t){return '<a href="'+abs+t[0]+'"'+(on(t)?' class="on"':'')+'>'+t[1]+'<i>'+t[2]+'</i></a>'+t[3].map(function(u){return '<a class="sb" href="'+abs+u[0]+'">'+u[1]+'<i>'+u[2]+'</i></a>'}).join('')}).join('')+'</div>';
 document.body.appendChild(d);
 var bt=d.querySelector('button');bt.onclick=function(e){e.stopPropagation();var o=d.classList.toggle('o');bt.setAttribute('aria-expanded',o)};
 document.addEventListener('click',function(e){if(!d.contains(e.target))d.classList.remove('o')});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')d.classList.remove('o')});
 return;
}
var h=document.createElement('div');h.className='ppbar';h.setAttribute('role','banner');
function sp(en,ko){return '<span class="en">'+en+'</span><span class="ko">'+ko+'</span>'}
h.innerHTML='<div class="in"><a class="lg0" href="'+abs+'" aria-label="pityplanet home">'+logo+'</a><div class="nv">'+T.map(function(t){var has=t[3].length;return '<div class="it"><a href="'+abs+t[0]+'"'+(on(t)?' class="on'+(has?' hs':'')+'"':(has?' class="hs"':''))+'>'+sp(t[1],t[2])+'</a>'+(has?'<div class="sub"><div>'+t[3].map(function(u){return '<a href="'+abs+u[0]+'">'+sp(u[1],u[2])+'</a>'}).join('')+'</div></div>':'')+'</div>'}).join('')+'</div></div>';
h.addEventListener('click',function(e){var a=e.target.closest('.it>a.hs');if(!a)return;if(matchMedia('(max-width:700px),(hover:none)').matches){var it=a.parentNode,o=it.classList.contains('o');[].forEach.call(h.querySelectorAll('.it.o'),function(x){x.classList.remove('o')});if(!o){e.preventDefault();it.classList.add('o')}}});
document.addEventListener('click',function(e){if(!h.contains(e.target))[].forEach.call(h.querySelectorAll('.it.o'),function(x){x.classList.remove('o')})});
document.body.insertBefore(h,document.body.firstChild);
var sp0=document.createElement('div');sp0.className='ppsp';sp0.setAttribute('aria-hidden','true');h.after(sp0);
function fit(){sp0.style.height=h.offsetHeight+'px';document.documentElement.style.setProperty('--ppbar',h.offsetHeight+'px')}fit();addEventListener('resize',fit);if(window.ResizeObserver)new ResizeObserver(fit).observe(h);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);
var inn=h.firstChild,lg=document.getElementById('lg');
if(lg){lg.hidden=false;lg.removeAttribute('style');inn.appendChild(lg)}
else{var bn=document.createElement('button');bn.type='button';bn.className='lgb';bn.textContent=lang()==='ko'?'EN':'한국어';
 bn.onclick=function(){var n=lang()==='ko'?'en':'ko';try{localStorage.setItem('pp_lang',n);localStorage.setItem('pl',n)}catch(e){}document.documentElement.lang=n;bn.textContent=n==='ko'?'EN':'한국어';document.dispatchEvent(new Event('pplang'))};inn.appendChild(bn)}
// make sure the en/ko spans in the menu work on pages that lack the shared CSS
if(!document.getElementById('ppl')){var l2=document.createElement('style');l2.id='ppl';l2.textContent='html[lang=ko] .ppbar .en,html[lang=en] .ppbar .ko{display:none!important}';document.head.appendChild(l2)}
})();
