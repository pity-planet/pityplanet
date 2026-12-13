(function(){
var ko=function(){return document.documentElement.lang==='ko'};
function copy(t,b){var done=function(){var o=b.textContent;b.textContent=ko()?'복사했다':'Copied';setTimeout(function(){b.textContent=o},1400)};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,done)}else{var x=document.createElement('textarea');x.value=t;document.body.appendChild(x);x.select();try{document.execCommand('copy')}catch(e){}x.remove();done()}}
document.querySelectorAll('.art-text h2[id],.art-text h3[id]').forEach(function(h){var a=document.createElement('button');a.type='button';a.className='hl';a.setAttribute('aria-label','link');a.textContent='#';
 a.addEventListener('click',function(){var u=location.href.split('#')[0]+'#'+h.id;history.replaceState(null,'',u);copy(u,a)});h.appendChild(a)});
})();