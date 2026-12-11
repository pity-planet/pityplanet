(function(){
'use strict';
var W=1080,H=1350,EH=1530;
function $(s){return document.querySelector(s)}
var cv=$('#cv'),ctx=cv.getContext('2d');
var SUBJ=window.SUBJECTS;
var INKS=[
 {id:'lilac',hex:'#B7AEE0',en:'lilac',ko:'라일락'},
 {id:'red',hex:'#FF3B4E',en:'red',ko:'빨강'},
 {id:'ink',hex:'#0E0B14',en:'ink',ko:'먹'}];
var TOOLS=[
 {id:'grain',en:'grain',ko:'까슬',svg:'<path d="M3 16 C8 6 14 18 20 9 S26 12 28 8" fill="none" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="1 3.2"/>'},
 {id:'wet',en:'wet',ko:'번짐',svg:'<path d="M3 15 C8 7 14 17 20 10 S26 13 28 9" fill="none" stroke-width="5" stroke-linecap="round" opacity=".55"/>'},
 {id:'dots',en:'dots',ko:'점점',svg:'<g stroke-width="3" stroke-linecap="round"><path d="M5 6h.1M11 6h.1M17 6h.1M23 6h.1M8 11h.1M14 11h.1M20 11h.1M26 11h.1M5 16h.1M11 16h.1M17 16h.1"/></g>'},
 {id:'pour',en:'pour',ko:'붓기',svg:'<path d="M5 8 L16 3 L24 11 L13 18Z M24 11 C28 16 26 19 24 19 C22 19 21 16 24 11" fill="none" stroke-width="2" stroke-linejoin="round"/>'},
 {id:'erase',en:'erase',ko:'지우개',svg:'<path d="M6 17 L13 6 L25 12 L20 20 L10 20Z M10 14 L21 19" fill="none" stroke-width="2" stroke-linejoin="round"/>'}];
var T={
 hint:{en:'take your time. nothing here is counted.',ko:'천천히 해요. 여기엔 세는 게 없어요.'},
 sndOn:{en:'sound: on',ko:'소리: 켜짐'},sndOff:{en:'sound: off',ko:'소리: 꺼짐'},
 clock:{en:'planet time ',ko:'행성 시각 '},
 sure:{en:'Start a new sheet? What you painted on this one will be wiped.',ko:'새 종이로 바꿀까요? 지금 칠한 건 지워져요.'},
 saved:{en:'on the shelf',ko:'선반에 올렸어요'},
 dl:{en:'download',ko:'내려받기'},sh:{en:'share',ko:'보내기'},cl:{en:'close',ko:'닫기'},del:{en:'remove',ko:'치우기'},
 back:{en:'keep painting',ko:'계속 칠하기'},
 none:{en:'nothing on the shelf yet. paint something and pull a print.',ko:'선반이 비어 있어요. 칠하고 찍어 보세요.'},
 noP:{en:'the sheet is still blank',ko:'아직 빈 종이예요'},
 gone:{en:'removed',ko:'치웠어요'}
};
var lang='en';
try{lang=localStorage.getItem('pp_lang')||((navigator.language||'').indexOf('ko')==0?'ko':'en')}catch(e){}
if(lang!=='ko')lang='en';
function L(o){return o[lang]}
function both(o){return '<span class="en">'+o.en+'</span><span class="ko">'+o.ko+'</span>'}

/* ---------- state ---------- */
var inkI=0,tool='grain',cur=0;
var sessions={};
var off=[{x:0,y:0},{x:0,y:0},{x:0,y:0}];
(function(){function r(){return Math.round((Math.random()*8-4)*10)/10}
 off[0]={x:r(),y:r()};off[1]={x:r(),y:r()};off[2]={x:0,y:0}})();
var tmp=document.createElement('canvas');tmp.width=W;tmp.height=H;var tctx=tmp.getContext('2d');
var paper=(function(){var c=document.createElement('canvas');c.width=c.height=256;var x=c.getContext('2d');
 var d=x.createImageData(256,256);for(var i=0;i<d.data.length;i+=4){var v=244+Math.random()*11|0;d.data[i]=d.data[i+1]=d.data[i+2]=v;d.data[i+3]=255}
 x.putImageData(d,0,0);for(var k=0;k<140;k++){x.strokeStyle='rgba(120,100,80,'+(Math.random()*.08)+')';x.lineWidth=.7;x.beginPath();var a=Math.random()*256,b=Math.random()*256,an=Math.random()*6.28,l=6+Math.random()*16;x.moveTo(a,b);x.lineTo(a+Math.cos(an)*l,b+Math.sin(an)*l);x.stroke()}
 return ctx.createPattern(c,'repeat')})();

function mkCanvas(){var c=document.createElement('canvas');c.width=W;c.height=H;return c}
function newSession(){return{plates:[mkCanvas(),mkCanvas(),mkCanvas()],undo:[],used:[0,0,0],line:null,barrier:null,painted:false}}
function S(){return sessions[cur]}

/* ---------- toast ---------- */
var tt;function toast(s){var t=$('#toast');t.textContent=s;t.classList.add('on');clearTimeout(tt);tt=setTimeout(function(){t.classList.remove('on')},2200)}

/* ---------- compose ---------- */
var dirty=true;
function compose(){
 var s=S();if(!s)return;
 ctx.globalCompositeOperation='source-over';ctx.globalAlpha=1;ctx.fillStyle='#F2EDE4';ctx.fillRect(0,0,W,H);
 for(var i=0;i<3;i++){
  if(!s.used[i])continue;
  tctx.globalCompositeOperation='source-over';tctx.clearRect(0,0,W,H);tctx.drawImage(s.plates[i],0,0);
  tctx.globalCompositeOperation='source-in';tctx.fillStyle=INKS[i].hex;tctx.fillRect(0,0,W,H);
  ctx.globalCompositeOperation='multiply';ctx.globalAlpha=.95;ctx.drawImage(tmp,off[i].x,off[i].y);
 }
 ctx.globalAlpha=1;ctx.globalCompositeOperation='multiply';ctx.fillStyle=paper;ctx.fillRect(0,0,W,H);
 ctx.globalCompositeOperation='source-over';
 if(s.line)ctx.drawImage(s.line,0,0);
}
function frame(){if(dirty){dirty=false;compose()}requestAnimationFrame(frame)}
function redraw(){dirty=true}

/* ---------- subjects ---------- */
function loadSubject(idx){
 cur=idx;
 if(!sessions[idx])sessions[idx]=newSession();
 var s=sessions[idx];
 renderStrip();renderName();
 if(s.line){updateTime();redraw();return Promise.resolve()}
 var sub=SUBJ[idx];
 return fetch(sub[3]).then(function(r){return r.text()}).then(function(txt){
  if(sub[0]!=='cat')txt=txt.replace(/#F2EDE4/gi,'#0E0B14');
  var m=txt.match(/viewBox="([\d.\s-]+)"/);var vb=m[1].trim().split(/\s+/).map(Number);
  var sc=Math.min(880/vb[2],1040/vb[3]),w=Math.round(vb[2]*sc),h=Math.round(vb[3]*sc);
  txt=txt.replace(/<svg([^>]*)>/,function(mm,a){a=a.replace(/\s(width|height)="[^"]*"/g,'');return '<svg'+a+' width="'+w+'" height="'+h+'">'});
  var url=URL.createObjectURL(new Blob([txt],{type:'image/svg+xml'}));
  return new Promise(function(res,rej){var im=new Image();im.onload=function(){res({im:im,w:w,h:h,url:url})};im.onerror=rej;im.src=url});
 }).then(function(o){
  var lc=mkCanvas(),lx=lc.getContext('2d');var x=Math.round(540-o.w/2),y=Math.round(650-o.h/2);
  lx.drawImage(o.im,x,y,o.w,o.h);URL.revokeObjectURL(o.url);
  s.line=lc;
  // barrier: line alpha dilated ~2px so small gaps in the hand drawn outline do not leak
  var bc=mkCanvas(),bx=bc.getContext('2d');
  var offs=[[0,0],[2,0],[-2,0],[0,2],[0,-2],[1.5,1.5],[-1.5,1.5],[1.5,-1.5],[-1.5,-1.5],[3,0],[-3,0],[0,3],[0,-3]];
  offs.forEach(function(d){bx.drawImage(lc,d[0],d[1])});
  var id=bx.getImageData(0,0,W,H).data,b=new Uint8Array(W*H);
  for(var i=0;i<b.length;i++)b[i]=id[i*4+3]>14?1:0;
  s.barrier=b;
  if(sessions[idx]===s&&cur===idx){updateTime();redraw()}
 });
}

/* ---------- tips ---------- */
var tipCache={};
function grainTip(r){
 var k='g'+r;if(tipCache[k])return tipCache[k];
 var n=r*2,c=document.createElement('canvas');c.width=c.height=n;var x=c.getContext('2d'),d=x.createImageData(n,n);
 for(var j=0;j<n;j++)for(var i=0;i<n;i++){var dx=(i+.5-r)/r,dy=(j+.5-r)/r,q=dx*dx+dy*dy;if(q<1){var p=Math.pow(1-q,.4)*.9;if(Math.random()<p){var o=(j*n+i)*4;d.data[o]=d.data[o+1]=d.data[o+2]=255;d.data[o+3]=255}}}
 x.putImageData(d,0,0);return tipCache[k]=c}
function wetTip(r){
 var k='w'+r;if(tipCache[k])return tipCache[k];
 var n=r*2,c=document.createElement('canvas');c.width=c.height=n;var x=c.getContext('2d');
 var g=x.createRadialGradient(r,r,0,r,r,r);g.addColorStop(0,'rgba(255,255,255,.1)');g.addColorStop(.7,'rgba(255,255,255,.13)');g.addColorStop(.9,'rgba(255,255,255,.26)');g.addColorStop(1,'rgba(255,255,255,0)');
 x.fillStyle=g;x.beginPath();x.arc(r,r,r,0,6.2832);x.fill();return tipCache[k]=c}
var dotc=document.createElement('canvas'),dotx=dotc.getContext('2d');
function stampDots(pc,x,y,r){
 var x0=Math.floor(x-r),y0=Math.floor(y-r),n=r*2+1;
 dotc.width=n;dotc.height=n;var d=dotx.createImageData(n,n);
 for(var j=0;j<n;j++)for(var i=0;i<n;i++){var wx=x0+i,wy=y0+j,dist=Math.hypot(wx-x,wy-y)/r;if(dist<1){var dens=.12+.85*Math.pow(1-dist,.7);var bx=((wx/3)|0)&7,by=((wy/3)|0)&7;if(dens>BAY[by*8+bx]/64){var o=(j*n+i)*4;d.data[o]=d.data[o+1]=d.data[o+2]=255;d.data[o+3]=255}}}
 dotx.putImageData(d,0,0);pc.drawImage(dotc,x0,y0)}
var BAY=[0,48,12,60,3,51,15,63,32,16,44,28,35,19,47,31,8,56,4,52,11,59,7,55,40,24,36,20,43,27,39,23,2,50,14,62,1,49,13,61,34,18,46,30,33,17,45,29,10,58,6,54,9,57,5,53,42,26,38,22,41,25,37,21];

function stamp(pc,x,y,r,t){
 if(t==='dots'){stampDots(pc,x,y,r);return}
 var tip=t==='wet'?wetTip(r):grainTip(r);
 pc.save();pc.translate(x,y);pc.rotate(Math.random()*6.2832);pc.drawImage(tip,-r,-r);pc.restore()}

/* ---------- undo / time ---------- */
function snapshot(i){
 var s=S(),c=mkCanvas();c.getContext('2d').drawImage(s.plates[i],0,0);
 s.undo.push({i:i,c:c,used:s.used[i]});if(s.undo.length>14)s.undo.shift();
 $('#undo').disabled=false}
function undo(){
 var s=S();if(!s||!s.undo.length)return;
 var u=s.undo.pop(),p=s.plates[u.i].getContext('2d');p.globalCompositeOperation='source-over';p.clearRect(0,0,W,H);p.drawImage(u.c,0,0);
 s.used[u.i]=u.used;if(!s.undo.length)$('#undo').disabled=true;
 afterPaint()}
var sc=document.createElement('canvas');sc.width=90;sc.height=113;var scx=sc.getContext('2d',{willReadFrequently:true});
var tNow=0;
function coverage(){
 var s=S();scx.clearRect(0,0,90,113);scx.globalCompositeOperation='source-over';
 s.plates.forEach(function(p,i){if(s.used[i])scx.drawImage(p,0,0,90,113)});
 var d=scx.getImageData(0,0,90,113).data,a=0;for(var i=3;i<d.length;i+=4)a+=Math.min(1,d[i]/190);
 return a/(90*113)}
var SKY=[[0,[244,216,204]],[.35,[244,239,226]],[.7,[216,184,216]],[1,[166,154,214]]];
function skyAt(t){for(var i=1;i<SKY.length;i++){if(t<=SKY[i][0]){var a=SKY[i-1],b=SKY[i],f=(t-a[0])/(b[0]-a[0]);return a[1].map(function(v,k){return Math.round(v+(b[1][k]-v)*f)})}}return SKY[3][1]}
function updateTime(){
 var s=S();if(!s)return;
 var c=s.painted?coverage():0;
 var t=Math.max(0,Math.min(1,c/.5));tNow=t;
 var hr=6+t*14,h=Math.floor(hr),m=Math.floor((hr-h)*60);
 var str=(h<10?'0':'')+h+':'+(m<10?'0':'')+m;
 $('#clock').textContent=L(T.clock)+str;$('#clock').dataset.t=str;
 var col=skyAt(t);$('#stage').style.backgroundColor='rgb('+col.join(',')+')';
 var dark=false;$('#sky').style.color=dark?'#F2EDE4':'#0E0B14';$('#line').style.color=dark?'#F2EDE4':'#0E0B14';
 var sun=$('#sun');sun.style.left=(5+90*t)+'%';sun.style.top=(54-34*Math.sin(Math.PI*t))+'px';
 amb.setT(t);
}
function afterPaint(){
 var s=S();s.painted=s.used[0]||s.used[1]||s.used[2];updateTime();redraw();updateDots();saveSoon()}

/* ---------- pointer ---------- */
var drawing=null;
function pos(e){var r=cv.getBoundingClientRect();return{x:(e.clientX-r.left)*W/r.width,y:(e.clientY-r.top)*H/r.height}}
function tremor(t){return{x:Math.sin(t/310)*.9+Math.sin(t/97)*.5,y:Math.cos(t/270)*.9+Math.cos(t/113)*.5}}
function radius(){return Math.max(3,Math.round(+$('#size').value/2))}
function plateCtx(){var s=S(),i=inkI;if(tool==='erase'){return null}return s.plates[i].getContext('2d')}
function stampAt(x,y,r){
 var s=S();
 if(tool==='erase'){
  for(var i=0;i<3;i++){var pc=s.plates[i].getContext('2d');pc.globalCompositeOperation='destination-out';stamp(pc,x,y,r,'wet');stamp(pc,x,y,r,'grain');pc.globalCompositeOperation='source-over'}
 }else{
  var pc2=s.plates[inkI].getContext('2d');pc2.globalCompositeOperation='source-over';stamp(pc2,x,y,r,tool)}
}
function strokeTo(d,x,y){
 var r=d.r,step=tool==='dots'?Math.max(2,r*.45):tool==='wet'?Math.max(1.5,r*.12):Math.max(1.5,r*.17);
 var dx=x-d.lx,dy=y-d.ly,dist=Math.hypot(dx,dy);
 if(dist<step)return;
 var n=Math.floor(dist/step);
 for(var k=1;k<=n;k++){var px=d.lx+dx*k/dist*step,py=d.ly+dy*k/dist*step;stampAt(px,py,r);d.pts.push([px,py])}
 d.lx+=dx/dist*step*n;d.ly+=dy/dist*step*n;
 if(tool!=='erase'){S().used[inkI]=1}
 redraw()}
cv.addEventListener('pointerdown',function(e){
 if(!e.isPrimary||drawing)return;var s=S();if(!s||!s.line)return;
 e.preventDefault();try{cv.setPointerCapture(e.pointerId)}catch(_){}
 amb.wake();
 var p=pos(e);
 if(tool==='pour'){pour(Math.round(p.x),Math.round(p.y));return}
 if(tool==='erase'){for(var i=0;i<3;i++)snapshot(i)}else snapshot(inkI);
 drawing={id:e.pointerId,r:radius(),lx:p.x,ly:p.y,cx:p.x,cy:p.y,tx:p.x,ty:p.y,pts:[],tool:tool,ink:inkI};
 stampAt(p.x,p.y,drawing.r);drawing.pts.push([p.x,p.y]);if(tool!=='erase')s.used[inkI]=1;redraw();
});
cv.addEventListener('pointermove',function(e){
 var d=drawing;if(!d||e.pointerId!==d.id)return;e.preventDefault();
 var list=e.getCoalescedEvents?e.getCoalescedEvents():[e];if(!list.length)list=[e];
 list.forEach(function(ev){
  var p=pos(ev),tr=tremor(ev.timeStamp||performance.now());
  d.cx+=(p.x-d.cx)*.3;d.cy+=(p.y-d.cy)*.3;d.tx=p.x;d.ty=p.y;
  strokeTo(d,d.cx+tr.x,d.cy+tr.y)});
});
function endStroke(e){
 var d=drawing;if(!d||e.pointerId!==d.id)return;
 strokeTo(d,d.tx,d.ty);drawing=null;
 if(d.tool==='wet')bleed(d);
 S().painted=true;afterPaint();
}
cv.addEventListener('pointerup',endStroke);cv.addEventListener('pointercancel',endStroke);
cv.addEventListener('contextmenu',function(e){e.preventDefault()});

function bleed(d){
 var s=S(),pc=s.plates[d.ink].getContext('2d'),f=0,pts=d.pts,r=d.r,tip=wetTip(r);
 (function go(){
  if(f++>34||S()!==s)return;
  pc.save();pc.globalAlpha=.5;
  for(var k=0;k<4;k++){var p=pts[(Math.random()*pts.length)|0];var rr=r*(1+f*.012);
   pc.save();pc.translate(p[0]+(Math.random()-.5)*2,p[1]+(Math.random()-.5)*2);pc.drawImage(tip,-rr,-rr,rr*2,rr*2);pc.restore()}
  pc.restore();redraw();
  setTimeout(function(){requestAnimationFrame(go)},45);
  if(f===34)afterPaint();
 })();
}

function pour(x,y){
 var s=S(),b=s.barrier;if(!b)return;
 var idx=y*W+x;
 if(x<0||y<0||x>=W||y>=H)return;
 if(b[idx]){var found=-1;for(var rr=1;rr<=8&&found<0;rr++){for(var dy=-rr;dy<=rr&&found<0;dy++)for(var dx=-rr;dx<=rr;dx++){var xx=x+dx,yy=y+dy;if(xx>=0&&yy>=0&&xx<W&&yy<H&&!b[yy*W+xx]){found=yy*W+xx;break}}}if(found<0)return;idx=found}
 snapshot(inkI);
 var vis=new Uint8Array(W*H),st=[idx];vis[idx]=1;
 var list=[];
 var R=Math.max(90,+$('#size').value*8),ph1=Math.random()*6.28,ph2=Math.random()*6.28,sx=idx%W,sy=(idx/W)|0;
 var rmax=R*1.22,rmin=R*.8;
 function inside(p){var dx=p%W-sx,dy=((p/W)|0)-sy,d2=dx*dx+dy*dy;if(d2>rmax*rmax)return false;if(d2<rmin*rmin)return true;var a=Math.atan2(dy,dx);var rr=R*(1+.12*Math.sin(3*a+ph1)+.08*Math.sin(5*a+ph2)+.04*Math.sin(11*a+ph1));return d2<rr*rr}
 while(st.length){var p=st.pop();list.push(p);var px=p%W,q;
  if(px>0&&!vis[q=p-1]&&!b[q]){vis[q]=1;if(inside(q))st.push(q)}
  if(px<W-1&&!vis[q=p+1]&&!b[q]){vis[q]=1;if(inside(q))st.push(q)}
  if(p>=W&&!vis[q=p-W]&&!b[q]){vis[q]=1;if(inside(q))st.push(q)}
  if(p<W*H-W&&!vis[q=p+W]&&!b[q]){vis[q]=1;if(inside(q))st.push(q)}}
 var pc=s.plates[inkI].getContext('2d'),img=pc.getImageData(0,0,W,H),d=img.data;
 // pour spreads outward from where you touched, slowly
 list.sort(function(a,c){var da=Math.hypot(a%W-sx,((a/W)|0)-sy),dc=Math.hypot(c%W-sx,((c/W)|0)-sy);return da-dc});
 var total=list.length,per=Math.max(4000,Math.ceil(total/40)),pos0=0;
 s.used[inkI]=1;
 (function go(){
  if(S()!==s){return}
  var end=Math.min(total,pos0+per);
  for(var i=pos0;i<end;i++){var q=list[i]*4;if(Math.random()<.93){d[q]=d[q+1]=d[q+2]=255;d[q+3]=255}}
  pos0=end;pc.putImageData(img,0,0);redraw();
  if(pos0<total)requestAnimationFrame(go);else{s.painted=true;afterPaint()}
 })();
}

/* ---------- UI build ---------- */
function renderInks(){
 $('#inks').innerHTML=INKS.map(function(k,i){return '<button class="ink'+(i===inkI?' on':'')+'" data-i="'+i+'" style="background:'+k.hex+';color:'+(k.id==='ink'?'#F2EDE4':'#0E0B14')+'">'+both(k)+'</button>'}).join('')}
function renderTools(){
 $('#tools').innerHTML=TOOLS.map(function(t){return '<button class="tool'+(t.id===tool?' on':'')+'" data-t="'+t.id+'"><svg viewBox="0 0 32 24" stroke="#0E0B14" fill="none">'+t.svg+'</svg>'+both(t)+'</button>'}).join('')}
$('#inks').addEventListener('click',function(e){var b=e.target.closest('.ink');if(!b)return;inkI=+b.dataset.i;renderInks()});
$('#tools').addEventListener('click',function(e){var b=e.target.closest('.tool');if(!b)return;tool=b.dataset.t;renderTools()});
function renderStrip(){
 var h='';SUBJ.forEach(function(s,i){var p=sessions[i]&&sessions[i].painted;h+='<button class="sj'+(i===cur?' on':'')+(p?' dot':'')+'" data-i="'+i+'" title="'+s[1]+'" style="--u:url('+s[3]+')"><span class="m"></span></button>'});
 var st=$('#strip'),sl=st.scrollLeft;st.innerHTML=h;st.scrollLeft=sl;
 var on=st.querySelector('.on');if(on&&!renderStrip.did){renderStrip.did=1}}
function updateDots(){var bs=document.querySelectorAll('.sj');bs.forEach(function(b,i){b.classList.toggle('dot',!!(sessions[i]&&sessions[i].painted))})}
function renderName(){$('#sname').innerHTML=both({en:SUBJ[cur][1],ko:SUBJ[cur][2]})}
$('#strip').addEventListener('click',function(e){var b=e.target.closest('.sj');if(!b)return;var i=+b.dataset.i;if(i===cur)return;loadSubject(i)});
$('#rnd').onclick=function(){var i;do{i=(Math.random()*SUBJ.length)|0}while(i===cur);loadSubject(i).then(function(){var on=$('#strip .on');if(on)on.scrollIntoView({inline:'center',block:'nearest'})})};
$('#undo').onclick=undo;$('#undo').disabled=true;
$('#fresh').onclick=function(){
 if(S().painted&&!confirm(L(T.sure)))return;
 var s=S();s.plates.forEach(function(p){p.getContext('2d').clearRect(0,0,W,H)});s.used=[0,0,0];s.undo=[];s.painted=false;$('#undo').disabled=true;
 off[0]={x:Math.round((Math.random()*8-4)*10)/10,y:Math.round((Math.random()*8-4)*10)/10};off[1]={x:Math.round((Math.random()*8-4)*10)/10,y:Math.round((Math.random()*8-4)*10)/10};
 afterPaint()};
window.addEventListener('keydown',function(e){
 if((e.ctrlKey||e.metaKey)&&e.key==='z'){e.preventDefault();undo()}
 if(!e.ctrlKey&&!e.metaKey&&/^[123]$/.test(e.key)&&document.activeElement.tagName!=='INPUT'){inkI=+e.key-1;renderInks()}
});

/* ---------- tabs / lang ---------- */
function setLang(l){lang=l;try{localStorage.setItem('pp_lang',l)}catch(e){}
 document.documentElement.lang=l;$('#lg').textContent=l==='ko'?'EN':'한국어';
 document.title=l==='ko'?'pityplanet / 칠하기':'pityplanet / paint';
 $('#line').textContent=L(T.hint);$('#snd').innerHTML=amb.on?both(T.sndOn):both(T.sndOff);
 renderInks();renderTools();renderName();if(S())updateTime();renderShelf();renderGal()}
$('#lg').onclick=function(){setLang(lang==='ko'?'en':'ko')};
function showView(id){
 document.querySelectorAll('.tab').forEach(function(x){x.classList.toggle('on',x.dataset.v===id)});
 document.querySelectorAll('.view').forEach(function(v){v.classList.toggle('on',v.id===id)});
 if(id==='shelfv')renderShelf();
 if(id==='paintv')redraw()}
document.querySelectorAll('.tab').forEach(function(b){b.onclick=function(){showView(b.dataset.v)}});
function hashView(){var h=location.hash.slice(1);if(h==='films'||h==='reels'||h==='morph'){showView('filmv');var el=document.getElementById(h);if(el&&h!=='films')el.scrollIntoView()}else if(h==='paint')showView('paintv');else if(h==='shelf')showView('shelfv');else if(h==='note')showView('notev')}
addEventListener('hashchange',hashView);
function renderGal(){$('#gal').innerHTML=SUBJ.map(function(s,i){return '<button class="gt" data-i="'+i+'" style="--u:url('+s[3]+')"><span class="m"></span>'+(lang==='ko'?s[2]:s[1])+'</button>'}).join('')}
$('#gal').addEventListener('click',function(e){var b=e.target.closest('.gt');if(!b)return;loadSubject(+b.dataset.i).then(function(){showView('paintv');window.scrollTo(0,0);var on=$('#strip .on');if(on)on.scrollIntoView({inline:'center',block:'nearest'})})});

/* ---------- ambient ---------- */
var amb=(function(){
 var o={on:false,ac:null,master:null,t:0,timer:null};
 var SC=[73.42,146.83,185,220,246.94,293.66,329.63,369.99,440,493.88];
 function note(){
  if(!o.on||!o.ac)return;
  var ac=o.ac,now=ac.currentTime;
  var lo=Math.max(0,Math.round(o.t*3)),f=SC[lo+((Math.random()*6)|0)];
  var g=ac.createGain(),ofl=ac.createOscillator(),o2=ac.createOscillator();
  ofl.type='sine';o2.type='triangle';ofl.frequency.value=f;o2.frequency.value=f*2.003;
  var g2=ac.createGain();g2.gain.value=.12;
  g.gain.setValueAtTime(0,now);g.gain.linearRampToValueAtTime(.05,now+2.6);g.gain.linearRampToValueAtTime(0,now+8);
  ofl.connect(g);o2.connect(g2);g2.connect(g);g.connect(o.master);
  ofl.start(now);o2.start(now);ofl.stop(now+8.2);o2.stop(now+8.2);
  o.timer=setTimeout(note,2800+Math.random()*3600)}
 o.start=function(){
  if(!o.ac){var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return;o.ac=new AC();
   var lp=o.ac.createBiquadFilter();lp.type='lowpass';lp.frequency.value=1100;
   o.master=o.ac.createGain();o.master.gain.value=.8;o.master.connect(lp);lp.connect(o.ac.destination);
   var d=o.ac.createOscillator(),dg=o.ac.createGain();d.frequency.value=73.42;dg.gain.value=.018;d.connect(dg);dg.connect(o.master);d.start();
   var lf=o.ac.createOscillator(),lg=o.ac.createGain();lf.frequency.value=.07;lg.gain.value=.01;lf.connect(lg);lg.connect(dg.gain);lf.start()}
  if(o.ac.state==='suspended')o.ac.resume();
  o.on=true;clearTimeout(o.timer);note()};
 o.stop=function(){o.on=false;clearTimeout(o.timer);if(o.ac)o.ac.suspend()};
 o.wake=function(){if(o.on&&o.ac&&o.ac.state==='suspended')o.ac.resume()};
 o.setT=function(t){o.t=t};
 return o})();
$('#snd').onclick=function(){if(amb.on)amb.stop();else amb.start();try{localStorage.setItem('pp_snd',amb.on?'1':'0')}catch(e){}$('#snd').innerHTML=amb.on?both(T.sndOn):both(T.sndOff)};

/* ---------- db ---------- */
var dbp=null;
function db(){
 if(dbp)return dbp;
 dbp=new Promise(function(res,rej){var r=indexedDB.open('pp_paint',1);
  r.onupgradeneeded=function(){var d=r.result;if(!d.objectStoreNames.contains('prints'))d.createObjectStore('prints',{keyPath:'id',autoIncrement:true});if(!d.objectStoreNames.contains('drafts'))d.createObjectStore('drafts',{keyPath:'idx'})};
  r.onsuccess=function(){res(r.result)};r.onerror=function(){rej(r.error)}});
 return dbp}
function dbReq(store,mode,fn){return db().then(function(d){return new Promise(function(res,rej){var tx=d.transaction(store,mode),st=tx.objectStore(store),rq=fn(st);tx.oncomplete=function(){res(rq&&rq.result)};tx.onerror=function(){rej(tx.error)}})})}
var saveT;function saveSoon(){clearTimeout(saveT);saveT=setTimeout(saveDraft,1500)}
function toBlob(c){return new Promise(function(r){c.toBlob(r,'image/png')})}
function saveDraft(){
 var s=S(),idx=cur;if(!s)return;
 Promise.all(s.plates.map(toBlob)).then(function(bl){return dbReq('drafts','readwrite',function(st){return st.put({idx:idx,blobs:bl,used:s.used.slice(),off:off,painted:!!s.painted})})}).catch(function(){})}
function loadDraft(idx){
 return dbReq('drafts','readonly',function(st){return st.get(idx)}).then(function(r){
  if(!r||!r.painted)return;var s=sessions[idx];
  return Promise.all(r.blobs.map(function(b){return new Promise(function(res){var im=new Image();im.onload=function(){res(im)};im.src=URL.createObjectURL(b)})})).then(function(ims){
   ims.forEach(function(im,i){s.plates[i].getContext('2d').drawImage(im,0,0);URL.revokeObjectURL(im.src)});
   s.used=r.used;s.painted=true;if(r.off)off=r.off})}).catch(function(){})}

/* ---------- print ---------- */
function pad(n,l){n=''+n;while(n.length<l)n='0'+n;return n}
function loadImg(src){return new Promise(function(res,rej){var i=new Image();i.onload=function(){res(i)};i.onerror=rej;i.src=src})}
function doPrint(){
 var s=S();if(!s||!s.painted){toast(L(T.noP));return}
 var ed=1;try{ed=(+localStorage.getItem('pp_paint_ed')||0)+1;localStorage.setItem('pp_paint_ed',ed)}catch(e){}
 var sub=SUBJ[cur];
 Promise.all([document.fonts.load('30px Miraero','pityplanet 칠하기 No.'),loadImg('../assets/logo/logo_ink_transparent.png')]).then(function(r){
  var logo=r[1];compose();
  var ex=document.createElement('canvas');ex.width=W;ex.height=EH;var x=ex.getContext('2d');
  x.fillStyle='#F2EDE4';x.fillRect(0,0,W,EH);x.drawImage(cv,0,0);
  x.globalCompositeOperation='multiply';x.fillStyle=paper;x.fillRect(0,H,W,EH-H);x.globalCompositeOperation='source-over';
  x.strokeStyle='#0E0B14';x.lineWidth=3;x.beginPath();x.moveTo(0,H);x.lineTo(W,H);x.stroke();
  [[34,34],[W-34,34],[34,H-34],[W-34,H-34]].forEach(function(p){x.lineWidth=2;x.beginPath();x.moveTo(p[0]-14,p[1]);x.lineTo(p[0]+14,p[1]);x.moveTo(p[0],p[1]-14);x.lineTo(p[0],p[1]+14);x.stroke();x.beginPath();x.arc(p[0],p[1],7,0,6.2832);x.stroke()});
  x.drawImage(logo,40,40,1976,1015,28,H+16,210,112);
  var hr=$('#clock').dataset.t||'06:00',d=new Date(),ds=d.getFullYear()+'.'+pad(d.getMonth()+1,2)+'.'+pad(d.getDate(),2);
  var ko=lang==='ko';
  x.fillStyle='#0E0B14';x.font='38px Miraero';x.textBaseline='alphabetic';
  x.fillText(ko?('제 '+pad(ed,4)+'호 · 에디션 ∞'):('No. '+pad(ed,4)+' of ∞'),250,H+58);
  x.font='25px Miraero';
  x.fillText((ko?sub[2]:sub[1])+' · '+ds,250,H+94);
  x.fillText((ko?'행성 시각 ':'planet time ')+hr+' · '+(ko?'라일락 빨강 먹':'lilac red ink'),250,H+126);
  x.font='19px Miraero';x.globalAlpha=.75;
  x.fillText((ko?'판 어긋남 ':'plate slip ')+'lilac '+off[0].x+','+off[0].y+' · red '+off[1].x+','+off[1].y,250,H+152);
  x.globalAlpha=1;x.font='24px Miraero';x.textAlign='right';x.fillText('@pityplanet',W-30,H+58);x.font='17px Miraero';x.globalAlpha=.7;x.fillText('font Miraero (MIT)',W-30,H+152);x.textAlign='left';x.globalAlpha=1;
  var th=document.createElement('canvas');th.width=420;th.height=Math.round(420*EH/W);th.getContext('2d').drawImage(ex,0,0,th.width,th.height);
  return toBlob(ex).then(function(blob){
   var rec={ed:ed,en:sub[1],ko:sub[2],hour:hr,ts:Date.now(),blob:blob,thumb:th.toDataURL('image/jpeg',.85)};
   return dbReq('prints','readwrite',function(st){return st.add(rec)}).then(function(id){rec.id=id;toast(L(T.saved));refreshCount();showModal(rec,false)})})
 }).catch(function(e){toast('print failed')});
}
$('#print').onclick=doPrint;

/* ---------- shelf / modal ---------- */
var shelfCache=[];
function refreshCount(){return dbReq('prints','readonly',function(st){return st.getAll()}).then(function(a){shelfCache=(a||[]).sort(function(p,q){return q.ts-p.ts});$('#cnt').textContent=shelfCache.length?'('+shelfCache.length+')':'';return shelfCache}).catch(function(){shelfCache=[];return[]})}
function renderShelf(){
 refreshCount().then(function(a){
  var el=$('#shelf');
  if(!a.length){el.innerHTML='<div class="empty">'+both(T.none)+'</div>';return}
  el.innerHTML=a.map(function(r,i){return '<button class="pr" data-i="'+i+'"><img src="'+r.thumb+'" alt=""><small>No. '+pad(r.ed,4)+' · '+(lang==='ko'?r.ko:r.en)+' · '+r.hour+'</small></button>'}).join('')})}
$('#shelf').addEventListener('click',function(e){var b=e.target.closest('.pr');if(!b)return;showModal(shelfCache[+b.dataset.i],true)});
var mUrl=null;
function fname(r){return 'pityplanet-print-'+pad(r.ed,4)+'.png'}
function showModal(r,deletable){
 if(mUrl)URL.revokeObjectURL(mUrl);mUrl=URL.createObjectURL(r.blob);
 var m=$('#mbox');
 m.innerHTML='<img src="'+mUrl+'" alt="print '+r.ed+'"><div class="row"><a class="btn red" id="mdl" download="'+fname(r)+'" href="'+mUrl+'" style="text-decoration:none">'+both(T.dl)+'</a>'+(navigator.canShare?'<button class="btn" id="msh">'+both(T.sh)+'</button>':'')+(deletable?'<button class="btn" id="mdel">'+both(T.del)+'</button>':'')+'<button class="btn" id="mcl">'+both(deletable?T.cl:T.back)+'</button></div>';
 $('#modal').classList.add('on');
 $('#mcl').onclick=closeModal;
 if($('#msh'))$('#msh').onclick=function(){var f=new File([r.blob],fname(r),{type:'image/png'});if(navigator.canShare({files:[f]}))navigator.share({files:[f],title:'pityplanet print'}).catch(function(){});else toast('share not available')};
 if($('#mdel'))$('#mdel').onclick=function(){dbReq('prints','readwrite',function(st){return st.delete(r.id)}).then(function(){closeModal();toast(L(T.gone));renderShelf()})}}
function closeModal(){$('#modal').classList.remove('on')}
$('#modal').addEventListener('click',function(e){if(e.target.id==='modal')closeModal()});
window.addEventListener('keydown',function(e){if(e.key==='Escape')closeModal()});

/* ---------- init ---------- */
window.PP={setTool:function(t){tool=t;renderTools()},setInk:function(i){inkI=i;renderInks()},load:loadSubject,state:function(){return{cur:cur,t:tNow,off:off}},print:doPrint};
setLang(lang);
try{if(localStorage.getItem('pp_snd')==='1'){$('#snd').innerHTML=both(T.sndOff)}}catch(e){}
refreshCount();
var start=0;var q=new URLSearchParams(location.search).get('s');
if(q){for(var i=0;i<SUBJ.length;i++)if(SUBJ[i][0]===q)start=i}
loadSubject(start).then(function(){return loadDraft(start)}).then(function(){S().painted=S().used.some(Boolean);updateTime();redraw();renderStrip()});
requestAnimationFrame(frame);hashView();
})();
