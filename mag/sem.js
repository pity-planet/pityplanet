(function(){
var $=function(s,r){return(r||document).querySelector(s)},$$=function(s,r){return[].slice.call((r||document).querySelectorAll(s))};
/* concept index: text filter and type chips */
var q=$('#sxq');
if(q){var secs=$$('.sx-g'),chips=$$('.sx-chip'),none=$('#sxn');
 function run(){var t=q.value.trim().toLowerCase(),on={};chips.forEach(function(c){if(c.classList.contains('on'))on[c.dataset.t]=1});var any=0;
  secs.forEach(function(s){var show=!!on[s.dataset.t],n=0;$$('li',s).forEach(function(li){var ok=!t||li.dataset.q.indexOf(t)>=0;li.hidden=!ok;if(ok)n++});s.hidden=!show||!n;if(!s.hidden)any++});none.hidden=any>0}
 q.addEventListener('input',run);chips.forEach(function(c){c.addEventListener('click',function(){c.classList.toggle('on');run()})});
 if(location.hash.length>1){q.value=decodeURIComponent(location.hash.slice(1));run()}}
})();
