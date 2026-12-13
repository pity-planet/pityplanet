(function(){
var L=function(){return document.documentElement.lang==='ko'?'ko':'en'};
var q=document.getElementById('sq'),out=document.getElementById('sres'),note=document.getElementById('sn');
if(!q)return;var base=document.getElementById('sres').dataset.b;
var M=null,Bd=null,loading=0,sm='rel';
var sbs=document.querySelectorAll('.sortbar .sb');sbs.forEach(function(b){b.addEventListener('click',function(){sm=b.dataset.s;sbs.forEach(function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')});run()})});
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function rx(t){return new RegExp(t.split('').map(function(c){return c.replace(/[.*+?^${}()|[\]\\/]/g,'\$&')}).join('\s*'),'i')}
function hl(s,rs){var spans=[];rs.forEach(function(r){var g=new RegExp(r.source,'gi'),m;while((m=g.exec(s))&&m[0].length){spans.push([m.index,m.index+m[0].length])}});spans.sort(function(a,b){return a[0]-b[0]});var o='',p=0;spans.forEach(function(x){if(x[0]<p)return;o+=esc(s.slice(p,x[0]))+'<mark>'+esc(s.slice(x[0],x[1]))+'</mark>';p=x[1]});return o+esc(s.slice(p))}
function snip(txt,rs){var best=-1;for(var i=0;i<rs.length;i++){var m=rs[i].exec(txt);if(m&&(best<0||m.index<best))best=m.index}if(best<0)return null;var a=Math.max(0,best-40),z=Math.min(txt.length,best+110);return(a>0?'…':'')+txt.slice(a,z)+(z<txt.length?'…':'')}
function run(){
 var v=q.value.trim();
 try{history.replaceState(null,'',v?'?q='+encodeURIComponent(v):location.pathname)}catch(e){}
 if(!v){out.innerHTML='';note.textContent='';return}
 if(!M){if(!loading){loading=1;Promise.all([fetch(base+'mag/search.json').then(function(r){return r.json()}),fetch(base+'mag/search-body.json').then(function(r){return r.json()})]).then(function(r){M=r[0];Bd=r[1];run()}).catch(function(){note.textContent=L()==='ko'?'색인을 불러오지 못했다.':'Could not load the index.'})}note.textContent=L()==='ko'?'색인을 불러오는 중':'Loading';return}
 var terms=v.toLowerCase().split(/\s+/).filter(Boolean),rs=terms.map(rx),lang=L(),res=[];
 M.forEach(function(m,i){
  var ti=lang==='ko'?m.tk:m.te,de=lang==='ko'?m.dk:m.de,su=lang==='ko'?m.sk:m.se;
  var fields=[[m.tk+' '+m.te,10],[m.dk+' '+m.de,4],[m.sk+' '+m.se,4],[m.g+' '+m.a+' '+m.ck+' '+m.ce+' '+m.c+' '+m.sr,6],[Bd[i],1]],sc=0;
  for(var t=0;t<rs.length;t++){var hit=0;for(var f=0;f<fields.length;f++){if(rs[t].test(fields[f][0])){hit=Math.max(hit,fields[f][1])}}if(!hit)return;sc+=hit}
  var ex=snip(su,rs)||snip(de,rs)||snip(Bd[i],rs)||(su||de).slice(0,120);
  res.push({m:m,sc:sc,ti:ti,ex:ex})});
 res.sort(function(a,b){if(sm==='new')return b.m.d<a.m.d?-1:b.m.d>a.m.d?1:b.m.n-a.m.n;if(sm==='old')return a.m.d<b.m.d?-1:a.m.d>b.m.d?1:a.m.n-b.m.n;return b.sc-a.sc||b.m.n-a.m.n});
 note.textContent=lang==='ko'?res.length+'편':res.length+(res.length===1?' article':' articles');
 out.innerHTML=res.slice(0,60).map(function(r){var m=r.m;return '<li class="sh" style="--ic:'+m.k+'"><a href="'+base+m.u+'"><span class="sh-n">'+(lang==='ko'?m.n+'호':'No.'+m.n)+'</span><span class="sh-c">'+esc(lang==='ko'?m.ck:m.ce)+'</span><span class="sh-t hdf">'+hl(r.ti,rs)+'</span><span class="sh-x">'+hl(r.ex,rs)+'</span></a></li>'}).join('')||'<li class="sh-0">'+(lang==='ko'?'일치하는 글이 없다.':'No matching article.')+'</li>'}
q.addEventListener('input',run);
document.getElementById('sform').addEventListener('submit',function(e){e.preventDefault();run()});
new MutationObserver(run).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
var m=location.search.match(/[?&]q=([^&]*)/);if(m){q.value=decodeURIComponent(m[1].replace(/\+/g,' '))}run();
})();