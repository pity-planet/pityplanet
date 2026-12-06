/* shared site menu for pages without brand/site.css. usage: <script src="../brand/nav.js" data-base="../"></script> */
(function(){
var s=document.currentScript,b=s.getAttribute('data-base')||'',p=location.pathname.replace(/index\.html$/,'');
<<<<<<< Updated upstream
var L=[['','pityplanet','홈'],['explore.html','explore','탐험'],['planet3d/','walk 3D','3D 산책'],['escape/','escape','방탈출'],['pixelgame/','games','게임'],['twine/','stories','이야기'],['drop/','drop','드롭'],['products/','products','상품 48'],['instruments/','instruments','악기'],['paint/','paint','칠하기'],['doodles/','doodles','낙서'],['character/','cat','고양이'],['about/','about','소개']];
=======
var L=[['','pityplanet','홈'],['explore.html','explore','탐험'],['planet3d/','walk 3D','3D 산책'],['escape/','escape','방탈출'],['pixelgame/','games','게임'],['twine/','stories','이야기'],['drop/','drop','드롭'],['instruments/','instruments','악기'],['paint/','paint','칠하기'],['doodles/','doodles','낙서'],['sketches/','sketchbook','스케치북'],['posters/','posters','포스터'],['zine/','zine','진'],['instagram/','instagram','인스타'],['reels/','ascii reels','아스키 릴'],['morph/','morph film','모핑 영상'],['bible/','world bible','세계관'],['character/','cat','고양이'],['about/','about','소개']];
>>>>>>> Stashed changes
var st=document.createElement('style');
st.textContent='#ppm{position:fixed;left:8px;top:8px;z-index:2147483000;font:13px/1.2 Miraero,"MiraeroNormal",monospace}#ppm button{font:inherit;background:#0E0B14;color:#F2EDE4;border:2px solid #F2EDE4;padding:6px 10px;cursor:pointer;box-shadow:3px 3px 0 #FF3B4E}#ppm nav{max-height:80vh;overflow:auto;display:none;margin-top:8px;background:#F2EDE4;color:#0E0B14;border:3px solid #0E0B14;box-shadow:5px 5px 0 #0E0B14;min-width:190px}#ppm.o nav{display:block}#ppm a{display:flex;justify-content:space-between;gap:16px;padding:9px 12px;color:inherit;text-decoration:none;border-bottom:1px solid #0E0B14}#ppm a:last-child{border:0}#ppm a:hover,#ppm a.on{background:#B7AEE0}#ppm a i{font-style:normal;opacity:.7}';
document.head.appendChild(st);
var d=document.createElement('div');d.id='ppm';
d.innerHTML='<button type="button" aria-expanded="false">pityplanet ☰</button><nav>'+L.map(function(x){var u=b+x[0];var on=x[0]&&p.indexOf('/'+x[0].replace(/index\.html$/,''))>-1||(!x[0]&&/\/pityplanet\/$|^\/$/.test(p));return '<a href="'+(u||'./')+'"'+(on?' class="on"':'')+'>'+x[1]+'<i>'+x[2]+'</i></a>'}).join('')+'</nav>';
document.body.appendChild(d);
if(s.getAttribute('data-pad')!=='0'){var cs=parseFloat(getComputedStyle(document.body).paddingTop)||0;document.body.style.paddingTop=Math.max(cs,46)+'px'}
var bt=d.querySelector('button');bt.onclick=function(e){e.stopPropagation();var o=d.classList.toggle('o');bt.setAttribute('aria-expanded',o)};
if(location.hash==='#menu')d.classList.add('o');
document.addEventListener('click',function(e){if(!d.contains(e.target))d.classList.remove('o')});
document.addEventListener('keydown',function(e){if(e.key==='Escape')d.classList.remove('o')});
})();
