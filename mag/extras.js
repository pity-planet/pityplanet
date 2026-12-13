(function(){
var ko=function(){return document.documentElement.lang==='ko'};
function copy(t,b){var done=function(){var o=b.textContent;b.textContent=ko()?'복사했다':'Copied';setTimeout(function(){b.textContent=o},1400)};
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,done)}else{var x=document.createElement('textarea');x.value=t;document.body.appendChild(x);x.select();try{document.execCommand('copy')}catch(e){}x.remove();done()}}
document.querySelectorAll('.art-text h2[id],.art-text h3[id]').forEach(function(h){var a=document.createElement('button');a.type='button';a.className='hl';a.setAttribute('aria-label','link');a.textContent='#';
 a.addEventListener('click',function(){var u=location.href.split('#')[0]+'#'+h.id;history.replaceState(null,'',u);copy(u,a)});h.appendChild(a)});
var by=document.querySelector('.byline');
if(by){var w=document.createElement('span');w.className='shr';
 var c=document.createElement('button');c.type='button';c.className='shb';c.textContent=ko()?'링크 복사':'Copy link';c.addEventListener('click',function(){copy(location.href.split('#')[0],c)});w.appendChild(c);
 var s=document.createElement('button');s.type='button';s.className='shb';s.textContent=ko()?'공유':'Share';s.addEventListener('click',function(){var u=location.href.split('#')[0];if(navigator.share){navigator.share({title:document.title,url:u}).catch(function(){})}else{copy(u,s)}});w.appendChild(s);
 by.insertAdjacentElement('afterend',w);
 new MutationObserver(function(){c.textContent=ko()?'링크 복사':'Copy link';s.textContent=ko()?'공유':'Share'}).observe(document.documentElement,{attributes:true,attributeFilter:['lang']})}
})();