(function(){
var root=document.getElementById('wobble-maker');if(!root)return;
var cv=root.querySelector('canvas'),ctx=cv.getContext('2d'),inp=root.querySelector('input[type=text]'),pal=root.querySelectorAll('[data-pal]');
var P={paper:['#F7F6F3','#101010','#FF3D00'],ink:['#101010','#F7F6F3','#FF3D00'],orange:['#FF3D00','#101010','#F7F6F3']};
var cur='paper',S=1200;cv.width=cv.height=S;
function isLatin(c){return /[\x20-\x7e]/.test(c)}
function font(c,px){return isLatin(c)?'800 '+px+'px Unbounded,"Inter Tight",sans-serif':'700 '+px+'px WwPx,Galmuri11,sans-serif'}
function draw(){
 var t=(inp.value||'.webwobble').slice(0,24),c=P[cur];
 ctx.fillStyle=c[0];ctx.fillRect(0,0,S,S);
 var ch=Array.from(t),n=ch.length,px=300;
 function width(px){var w=0;ch.forEach(function(x){ctx.font=font(x,px);w+=ctx.measureText(x).width*0.96});return w}
 while(px>40&&width(px)>S*0.86)px-=4;
 var w=width(px),x=(S-w)/2,y=S*0.52;
 var cut=ch.indexOf(' ')>0?ch.indexOf(' '):Math.max(1,Math.round(n*0.4));
 if(t.indexOf('.web')===0)cut=4;
 ch.forEach(function(k,i){
  ctx.font=font(k,px);var cw=ctx.measureText(k).width*0.96;
  var dy=Math.sin(i*0.95)*px*0.16,rot=Math.sin(i*1.3+1)*0.14,sc=1+Math.sin(i*0.7)*0.1;
  ctx.save();ctx.translate(x+cw/2,y+dy);ctx.rotate(rot);ctx.scale(1,sc);
  ctx.fillStyle=i<cut?c[2]:c[1];ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(k,0,0);ctx.restore();x+=cw});
 ctx.font='400 30px WwPx,Galmuri11,monospace';ctx.fillStyle=c[1];ctx.textAlign='right';ctx.fillText('.webwobble',S-48,S-48);
}
pal.forEach(function(b){b.addEventListener('click',function(){cur=b.dataset.pal;pal.forEach(function(o){o.setAttribute('aria-pressed',o===b)});draw()})});
inp.addEventListener('input',draw);
function blob(cb){cv.toBlob(cb,'image/png')}
root.querySelector('[data-save]').addEventListener('click',function(){blob(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='webwobble.png';a.click()})});
var sh=root.querySelector('[data-share]');
if(navigator.canShare){sh.hidden=false;sh.addEventListener('click',function(){blob(function(b){var f=new File([b],'webwobble.png',{type:'image/png'});if(navigator.canShare({files:[f]}))navigator.share({files:[f]}).catch(function(){})})})}
(document.fonts&&document.fonts.load?Promise.all([document.fonts.load('800 100px Unbounded'),document.fonts.load('700 100px WwPx'),document.fonts.load('400 30px WwPx')]).catch(function(){}):Promise.resolve()).then(draw);draw();
})();
