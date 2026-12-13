(function(){if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var on=false,acc=0,last=0,SPEED=22,idle=null;
function stop(){on=false;clearTimeout(idle)}
function tick(t){if(!on)return;if(!last)last=t;var dt=(t-last)/1000;last=t;acc+=SPEED*dt;var n=Math.floor(acc);if(n>=1){acc-=n;var y=window.scrollY;window.scrollBy({top:n,left:0,behavior:'instant'});if(window.scrollY===y&&y>0&&window.innerHeight+y>=document.documentElement.scrollHeight-2){stop();return}}requestAnimationFrame(tick)}
function start(){if(on||document.hidden)return;on=true;last=0;acc=0;requestAnimationFrame(tick)}
['wheel','touchstart','mousedown','keydown'].forEach(function(e){addEventListener(e,stop,{passive:true})});
document.addEventListener('visibilitychange',function(){if(document.hidden)stop()});
idle=setTimeout(start,4000)})();