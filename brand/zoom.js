/* full-screen zoom viewer. window.ppZoom([{lo:'small.jpg',hi:'big.jpg'}, ...])  (several items are shown side by side, like a spread)
   wheel / pinch / + - buttons / double click to zoom, drag to move, Esc or x to close. */
(function(){
if(window.ppZoom)return;
var box,zc,imgs=[],S=1,X=0,Y=0,W0=1000,H0=1000,N=1,fit=1,MAX=8,pts={},drag=null,pinch=null,vw=0,vh=0;
var css=document.createElement('style');
css.textContent='#ppz{position:fixed;inset:0;z-index:2147483600;background:rgba(14,11,20,.95);overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;cursor:grab}#ppz.g{cursor:grabbing}#ppz .c{position:absolute;left:0;top:0;transform-origin:0 0;display:flex;will-change:transform}#ppz .c>*{display:block;flex:none;background:#14111a}#ppz .c img{-webkit-user-drag:none;pointer-events:none}#ppz .t{position:fixed;top:10px;right:10px;display:flex;gap:6px;z-index:2}#ppz .t button{font:16px/1 Miraero,MiraeroNormal,monospace;background:#F2EDE4;color:#0E0B14;border:2px solid #0E0B14;min-width:42px;height:42px;padding:0 10px;cursor:pointer}#ppz .t button:hover{background:#B7AEE0}#ppz .h{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);color:#F2EDE4;font:13px Miraero,MiraeroNormal,monospace;opacity:.7;pointer-events:none;white-space:nowrap}';
document.head.appendChild(css);
function apply(){zc.style.transform='translate('+X+'px,'+Y+'px) scale('+S+')'}
function center(){X=(vw-N*W0*S)/2;Y=(vh-H0*S)/2}
function zoomAt(f,cx,cy){var ns=Math.max(fit*.6,Math.min(fit*MAX,S*f));f=ns/S;X=cx-(cx-X)*f;Y=cy-(cy-Y)*f;S=ns;apply()}
function reset(){S=fit;center();apply()}
function layout(){vw=innerWidth;vh=innerHeight;var f=Math.min(vw*.97/(N*W0),vh*.94/H0);var was=S===fit;fit=f;if(was||!S)S=f;center();apply()}
function close(){if(!box)return;box.remove();box=null;document.removeEventListener('keydown',key,true);removeEventListener('resize',layout)}
function key(e){if(e.key==='Escape'){e.stopPropagation();close()}else if(e.key==='+'||e.key==='='){zoomAt(1.3,vw/2,vh/2)}else if(e.key==='-'){zoomAt(1/1.3,vw/2,vh/2)}else if(e.key==='0'){reset()}}
window.ppZoom=function(items){
 close();pts={};drag=null;pinch=null;S=0;
 box=document.createElement('div');box.id='ppz';
 var ko=document.documentElement.lang==='ko';
 box.innerHTML='<div class="c"></div><div class="t"><button data-a="o" aria-label="zoom out">−</button><button data-a="i" aria-label="zoom in">+</button><button data-a="f">'+(ko?'맞춤':'fit')+'</button><button data-a="x" aria-label="close">✕</button></div><div class="h">'+(ko?'휠·핀치로 확대, 끌어서 이동, 두 번 누르면 확대':'wheel or pinch to zoom, drag to move, double-tap to zoom')+'</div>';
 document.body.appendChild(box);zc=box.firstChild;N=items.length;
 imgs=items.map(function(it){if(!it){var d=document.createElement('div');zc.appendChild(d);return d}var im=new Image();im.draggable=false;im.alt='';im.src=it.lo||it.hi;zc.appendChild(im);return im});
 var first=items.filter(Boolean)[0],probe=new Image();
 function size(w,h){var ar=w/h;H0=1000;W0=1000*ar;imgs.forEach(function(e){e.style.width=W0+'px';e.style.height=H0+'px'});zc.style.width=N*W0+'px';zc.style.height=H0+'px';layout()}
 probe.onload=function(){size(probe.naturalWidth,probe.naturalHeight)};probe.src=first.lo||first.hi;
 size(1,1.41);
 items.forEach(function(it,i){if(it&&it.hi&&it.hi!==it.lo){var h=new Image();h.onload=function(){imgs[i].src=it.hi};h.src=it.hi}});
 addEventListener('resize',layout);document.addEventListener('keydown',key,true);
 box.querySelector('.t').addEventListener('click',function(e){var a=e.target.getAttribute&&e.target.getAttribute('data-a');if(!a)return;e.stopPropagation();if(a==='x')close();if(a==='i')zoomAt(1.4,vw/2,vh/2);if(a==='o')zoomAt(1/1.4,vw/2,vh/2);if(a==='f')reset()});
 box.addEventListener('wheel',function(e){e.preventDefault();zoomAt(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)),e.clientX,e.clientY)},{passive:false});
 box.addEventListener('dblclick',function(e){if(e.target.closest('.t'))return;if(S>fit*1.3)reset();else zoomAt(2.6*fit/S,e.clientX,e.clientY)});
 box.addEventListener('pointerdown',function(e){if(e.target.closest('.t'))return;box.setPointerCapture&&box.setPointerCapture(e.pointerId);pts[e.pointerId]=[e.clientX,e.clientY];var k=Object.keys(pts);if(k.length===1){drag={x:e.clientX,y:e.clientY,X:X,Y:Y,moved:0,t:Date.now()};box.classList.add('g')}else if(k.length===2){var a=pts[k[0]],b=pts[k[1]];pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1]),S:S};drag=null}});
 box.addEventListener('pointermove',function(e){if(!pts[e.pointerId])return;pts[e.pointerId]=[e.clientX,e.clientY];var k=Object.keys(pts);
  if(k.length===2&&pinch){var a=pts[k[0]],b=pts[k[1]],d=Math.hypot(a[0]-b[0],a[1]-b[1]),cx=(a[0]+b[0])/2,cy=(a[1]+b[1])/2;zoomAt(pinch.S*d/pinch.d/S,cx,cy)}
  else if(drag){var dx=e.clientX-drag.x,dy=e.clientY-drag.y;drag.moved=Math.max(drag.moved,Math.abs(dx)+Math.abs(dy));X=drag.X+dx;Y=drag.Y+dy;apply()}});
 function up(e){delete pts[e.pointerId];box.classList.remove('g');if(Object.keys(pts).length<2)pinch=null;
  if(Object.keys(pts).length===0)drag=null}
 box.addEventListener('pointerup',up);box.addEventListener('pointercancel',up);
};
})();
