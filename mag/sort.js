(function(){
var bar=document.querySelector('.sortbar:not([data-own])');if(!bar)return;
var runs=[];
var all=[].slice.call(document.querySelectorAll('[data-d][data-o]'));
all.forEach(function(el){var prev=el.previousElementSibling;if(prev&&prev.hasAttribute('data-o')&&prev.parentNode===el.parentNode){runs[runs.length-1].items.push(el)}else{runs.push({items:[el]})}});
runs.forEach(function(r){var last=r.items[r.items.length-1];r.parent=last.parentNode;r.after=last.nextSibling});
function key(el){return el.getAttribute('data-d')||''}
function sort(m){runs.forEach(function(r){var a=r.items.slice();a.sort(function(x,y){var o=(+x.getAttribute('data-o'))-(+y.getAttribute('data-o'));if(m==='ord')return o;var c=key(x)<key(y)?-1:key(x)>key(y)?1:0;return (m==='new'?-c:c)||o});var f=document.createDocumentFragment();a.forEach(function(e){f.appendChild(e)});r.parent.insertBefore(f,r.after)})}
var bs=bar.querySelectorAll('.sb');bs.forEach(function(b){b.addEventListener('click',function(){bs.forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});sort(b.dataset.s)})})
})();