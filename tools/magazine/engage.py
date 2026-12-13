"""Share / like / save bar for article pages and the saved-articles page (/saved/).

Everything is static markup from build.py plus mag/engage.js:
- share: copy link, OS share sheet (navigator.share), X, Facebook, Threads, KakaoTalk
- save: localStorage list (ww_saved), shown on /saved/
- like: local toggle (ww_liked); a shared count appears once engage.json has "likes_api" (see tools/engage/likes-worker.js)
- comments: giscus section is built by build.comments_html(); the bar links to it only when it exists
Settings are in engage.json. Share links always use "base" (webwobble.kr), whatever SITE says.
"""
import json, os, html, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))


def cfg():
    try: return json.load(open(os.path.join(HERE, 'engage.json'), encoding='utf-8'))
    except Exception: return {}


def _px(rows):
    """ASCII bitmap -> (filled path, outline path) of 1x1 squares, for crisp pixel icons"""
    cells = {(x, y) for y, r in enumerate(rows) for x, c in enumerate(r) if c == 'X'}
    def sq(s): return ''.join(f'M{x} {y}h1v1h-1z' for x, y in sorted(s, key=lambda p: (p[1], p[0])))
    edge = {(x, y) for x, y in cells if any((x + dx, y + dy) not in cells for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    return sq(cells), sq(edge)


HEART = ['.XX...XX.', 'XXXX.XXXX', 'XXXXXXXXX', 'XXXXXXXXX', '.XXXXXXX.', '..XXXXX..', '...XXX...', '....X....']
MARK = ['XXXXXXX'] * 8 + ['XXX.XXX', 'XX...XX']


def icon(rows, cls):
    f, o = _px(rows)
    w, h = len(rows[0]), len(rows)
    return (f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w * 2}" height="{h * 2}" aria-hidden="true" focusable="false">'
            f'<path class="i-o" d="{o}"/><path class="i-f" d="{f}"/></svg>')


def _bi(en, ko): return f'<span class="en">{en}</span><span class="ko">{ko}</span>'


def _btn(act, en, ko, extra='', ic=''):
    return f'<button type="button" class="ab" data-act="{act}"{extra}>{ic}<span class="tx">{_bi(en, ko)}</span></button>'


def bar(B, issue_num, a, title_en, title_ko, kind, comments=False, esc=html.escape):
    """kind: 'top' (under the byline) or 'end' (after the text)"""
    c = cfg()
    base = c.get('base', 'https://webwobble.kr/')
    path = f'issues/{issue_num}/{a["slug"]}/'
    url = base + path
    og = f'{base}mag/img/og-{issue_num}-{a["slug"]}.png'
    tk, te = esc(title_ko), esc(title_en)
    date = esc(str(a['fm'].get('date', '')).replace('-', '.'))
    attrs = (f'data-id="{issue_num}/{a["slug"]}" data-p="{path}" data-iss="{issue_num}" data-d="{date}" data-tk="{tk}" data-te="{te}" '
             f'data-base="{esc(base)}" data-og="{esc(og)}"')
    if c.get('likes_api'): attrs += f' data-api="{esc(c["likes_api"])}"'
    if c.get('kakao_key'): attrs += f' data-kakao="{esc(c["kakao_key"])}"'
    like = (f'<button type="button" class="ab ab-like" data-act="like" aria-pressed="false">{icon(HEART, "pi")}'
            f'<span class="tx">{_bi("Like", "좋아요")}</span><b class="cnt" hidden></b></button>')
    save = f'<button type="button" class="ab ab-save" data-act="save" aria-pressed="false">{icon(MARK, "pi")}<span class="tx">{_bi("Save", "저장")}</span></button>'
    copy_ = _btn('copy', 'Copy link', '링크 복사')
    native = _btn('native', 'Share', '공유', ' hidden')
    saved = f'<a class="ab ab-list" href="{B}saved/"><span class="tx">{_bi("Saved", "저장한 글")}</span><b class="sn" hidden></b></a>'
    cm = f'<a class="ab" href="#comments"><span class="tx">{_bi("Comments", "댓글")}</span></a>' if comments else ''
    q_url = urllib.parse.quote(url, safe='')
    q_t = urllib.parse.quote(title_ko, safe='')
    sns = (f'<a class="ab" data-sns="x" target="_blank" rel="noopener noreferrer" href="https://x.com/intent/post?text={q_t}&amp;url={q_url}"><span class="tx">X</span></a>'
           f'<a class="ab" data-sns="fb" target="_blank" rel="noopener noreferrer" href="https://www.facebook.com/sharer/sharer.php?u={q_url}"><span class="tx">Facebook</span></a>'
           f'<a class="ab" data-sns="th" target="_blank" rel="noopener noreferrer" href="https://www.threads.com/intent/post?text={urllib.parse.quote(title_ko + chr(10) + url, safe="")}"><span class="tx">Threads</span></a>'
           f'<button type="button" class="ab" data-act="kakao"><span class="tx">{_bi("KakaoTalk", "카카오톡")}</span></button>')
    msg = '<p class="act-msg" role="status" aria-live="polite"></p>'
    label = f'role="group" aria-label="Share and save / 공유와 저장"'
    if kind == 'top':
        return (f'<div class="act act-top" {label} {attrs}><div class="ag ag-a">{like}{save}</div><div class="ag ag-b">{copy_}{native}{cm}</div>'
                f'<div class="ag ag-s">{sns}</div>{msg}</div>')
    return (f'<section class="act act-end" {label} {attrs}><p class="kick">{_bi("Share and save", "공유와 저장")}</p>'
            f'<div class="act-row ag ag-a">{like}{save}{saved}{cm}</div><div class="act-row ag ag-s">{copy_}{native}{sns}</div>{msg}</section>')


def saved_main(B, esc=html.escape):
    return (f'<main><section class="pagehd"><div class="in"><div class="kick">{_bi("Saved", "저장")}</div><h1 class="hdf">{_bi("Saved articles", "저장한 글")}</h1>'
            f'<p class="svnote">{_bi("Saved in this browser only. They will not show on another device or after the site data is cleared.", "이 브라우저에만 저장된다. 다른 기기에서는 보이지 않고, 사이트 데이터를 지우면 사라진다.")}</p></div></section>'
            f'<section class="sec"><div class="in"><p class="svempty" hidden>{_bi("Nothing saved yet. Press Save on an article.", "아직 저장한 글이 없다. 글에서 저장 버튼을 누르면 여기에 모인다.")}</p>'
            f'<ol class="svl" data-b="{B}"></ol><p class="svtool"><button type="button" class="ab" data-act="clear" hidden><span class="tx">{_bi("Remove all", "모두 지우기")}</span></button></p></div></section></main>')


CSS = r"""
/* share / like / save bar (engage.py, mag/engage.js) */
.act{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center}
.act-top{margin:.9rem 0 0}
.ab{font-family:'MagPx','MagKR',sans-serif;font-size:14px;line-height:1;display:inline-flex;align-items:center;justify-content:center;gap:.5rem;min-height:40px;padding:0 .9rem;border:1px solid var(--k);background:transparent;color:var(--k);cursor:pointer;text-decoration:none;border-radius:0;letter-spacing:0;word-break:keep-all}
.ab:hover,.ab:focus-visible{background:var(--k);color:var(--p)}
.art-text a.ab,.art-text a.ab:visited{color:var(--k);text-decoration:none}.art-text a.ab:hover,.art-text a.ab:focus-visible{color:var(--p)}
.ab:focus-visible{outline:2px solid var(--a);outline-offset:2px}
.ab .pi{width:18px;height:auto;display:block;fill:currentColor;shape-rendering:crispEdges;flex:none}
.ab .pi .i-f{display:none}
.ab[aria-pressed=true] .pi .i-f{display:inline}
.ab[aria-pressed=true] .pi .i-o{display:none}
.ab[aria-pressed=true] .pi{color:var(--a)}
.ab .cnt,.ab .sn{font-weight:700;min-width:1ch}
.ab[hidden],.ab .cnt[hidden],.ab .sn[hidden]{display:none}
.act-msg{flex:1 0 100%;margin:0;min-height:1.4em;font:13px/1.4 'MagPx','MagKR',sans-serif;color:var(--m)}
.act-end{margin:64px 0 0;padding:18px 0 0;border-top:2px solid var(--k)}
.act-end .kick{flex:1 0 100%;margin:0 0 4px}
.act-row{display:flex;flex-wrap:wrap;gap:.5rem;flex:1 0 100%}
@media(max-width:560px){.act-end .ab{flex:1 1 calc(50% - .5rem)}.act-top .ab{flex:1 1 calc(50% - .5rem)}.act-top [data-sns],.act-top [data-act=kakao]{display:none}}
.svnote{font:13px/1.6 'MagPx','MagKR',sans-serif;color:var(--m);margin:14px 0 0}
.svl{list-style:none;margin:0;padding:0;counter-reset:sv}
.svl li{display:grid;grid-template-columns:3.2rem minmax(0,1fr) auto;gap:0 14px;align-items:baseline;padding:18px 0;border-top:1px solid var(--l);counter-increment:sv}
.svl li:last-child{border-bottom:1px solid var(--l)}
.svl li:before{content:counter(sv,decimal-leading-zero);font:13px/1 'MagPx','MagKR',sans-serif;color:var(--m)}
.svl a.st{font-family:'MagKR','MagSerif',sans-serif;font-weight:700;font-size:clamp(18px,2.2vw,26px);line-height:1.4;letter-spacing:-.04em;text-decoration:none;word-break:keep-all}
.svl a.st:hover{color:var(--a)}
.svl .sm{grid-column:2;font:12px/1.5 'MagPx','MagKR',sans-serif;color:var(--m);margin-top:4px}
.svl .rm{grid-row:1;grid-column:3}
.svempty{font-size:16px;margin:0 0 24px}.svtool{margin:24px 0 0}
@media(max-width:560px){.svl li{grid-template-columns:2.4rem minmax(0,1fr)}.svl .rm{grid-column:2;grid-row:auto;justify-self:start;margin-top:10px}}
@media print{.act{display:none!important}}
"""

JS = r"""(function(){
var d=document,h=d.documentElement;
function ko(){return h.lang==='ko'}
function rd(k,f){try{var v=JSON.parse(localStorage.getItem(k));return v==null?f:v}catch(e){return f}}
function wr(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var bars=[].slice.call(d.querySelectorAll('.act')),counts={},busy={};
function saved(){var s=rd('ww_saved',[]);return Array.isArray(s)?s:[]}
function liked(){var l=rd('ww_liked',{});return l&&typeof l==='object'?l:{}}
function say(bar,t){var m=bar.querySelector('.act-msg');if(!m)return;m.textContent=t;clearTimeout(m._t);m._t=setTimeout(function(){m.textContent=''},2600)}
function msg(bar,k,e){say(bar,ko()?k:e)}
function paint(){var s=saved(),l=liked();
 bars.forEach(function(b){var id=b.getAttribute('data-id'),lk=b.querySelector('.ab-like'),sv=b.querySelector('.ab-save'),ls=b.querySelector('.ab-list .sn');
  if(lk){lk.setAttribute('aria-pressed',l[id]?'true':'false');var c=lk.querySelector('.cnt'),n=counts[id];if(c){if(typeof n==='number'&&n>0){c.textContent=n;c.hidden=false}else c.hidden=true}}
  if(sv)sv.setAttribute('aria-pressed',s.some(function(x){return x.id===id})?'true':'false');
  if(ls){if(s.length){ls.textContent=s.length;ls.hidden=false}else ls.hidden=true}})}
function url(b){return (b.getAttribute('data-base')||'https://webwobble.kr/')+b.getAttribute('data-p')}
function title(b){return b.getAttribute(ko()?'data-tk':'data-te')||d.title}
function copy(t,done){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,done)}else{var x=d.createElement('textarea');x.value=t;x.setAttribute('readonly','');x.style.position='fixed';x.style.opacity='0';d.body.appendChild(x);x.select();try{d.execCommand('copy')}catch(e){}x.remove();done()}}
function api(b,path,opt){var a=b.getAttribute('data-api');if(!a)return null;return fetch(a.replace(/\/$/,'')+path,opt)}
function loadCounts(){var b=bars[0];if(!b||!b.getAttribute('data-api'))return;var ids=b.getAttribute('data-id');
 var r=api(b,'/likes?ids='+encodeURIComponent(ids));if(!r)return;r.then(function(x){return x.json()}).then(function(j){for(var k in j)counts[k]=j[k];paint()}).catch(function(){})}
function loadKakao(key,cb){if(window.Kakao&&Kakao.isInitialized&&Kakao.isInitialized())return cb(true);
 var s=d.createElement('script');s.src='https://t1.kakaocdn.net/kakao_js_sdk/2.7.4/kakao.min.js';s.async=true;s.crossOrigin='anonymous';
 s.onload=function(){try{if(!Kakao.isInitialized())Kakao.init(key);cb(true)}catch(e){cb(false)}};s.onerror=function(){cb(false)};d.head.appendChild(s)}
function act(btn){var b=btn.closest('.act'),id=b&&b.getAttribute('data-id'),a=btn.getAttribute('data-act');
 if(a==='like'){var l=liked(),on=!l[id];if(on)l[id]=1;else delete l[id];wr('ww_liked',l);
  if(typeof counts[id]==='number')counts[id]=Math.max(0,counts[id]+(on?1:-1));
  var r=api(b,'/like',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:id,on:on})});
  if(r)r.then(function(x){return x.json()}).then(function(j){if(j&&typeof j.n==='number'){counts[id]=j.n;paint()}}).catch(function(){});
  paint();msg(b,on?'좋아요를 눌렀다':'좋아요를 취소했다',on?'Liked':'Like removed')}
 else if(a==='save'){var s=saved(),i=s.findIndex(function(x){return x.id===id});
  if(i>=0){s.splice(i,1);msg(b,'저장을 취소했다','Removed from saved')}
  else{s.unshift({id:id,u:b.getAttribute('data-p'),tk:b.getAttribute('data-tk'),te:b.getAttribute('data-te'),d:b.getAttribute('data-d'),i:b.getAttribute('data-iss'),t:Date.now()});msg(b,'저장했다. 저장한 글에서 다시 볼 수 있다','Saved. Find it under Saved')}
  wr('ww_saved',s);paint()}
 else if(a==='copy'){copy(url(b),function(){msg(b,'링크를 복사했다','Link copied')})}
 else if(a==='native'){if(navigator.share)navigator.share({title:title(b),url:url(b)}).catch(function(){})}
 else if(a==='kakao'){var key=b.getAttribute('data-kakao'),u=url(b);
  var fb=function(){if(navigator.share){navigator.share({title:title(b),url:u}).catch(function(){})}else copy(u,function(){msg(b,'링크를 복사했다. 카카오톡 대화창에 붙여넣으면 된다','Link copied. Paste it into KakaoTalk')})};
  if(!key)return fb();
  loadKakao(key,function(ok){if(!ok)return fb();try{Kakao.Share.sendDefault({objectType:'feed',content:{title:title(b),description:'.webwobble',imageUrl:b.getAttribute('data-og'),link:{mobileWebUrl:u,webUrl:u}},buttons:[{title:ko()?'글 읽기':'Read',link:{mobileWebUrl:u,webUrl:u}}]})}catch(e){fb()}})}}
d.addEventListener('click',function(e){
 var sns=e.target.closest('.act a[data-sns]');
 if(sns){var b=sns.closest('.act'),u=encodeURIComponent(url(b)),t=encodeURIComponent(title(b)),k=sns.getAttribute('data-sns');
  sns.href=k==='x'?'https://x.com/intent/post?text='+t+'&url='+u:k==='fb'?'https://www.facebook.com/sharer/sharer.php?u='+u:'https://www.threads.com/intent/post?text='+encodeURIComponent(title(b)+'\n'+url(b));return}
 var btn=e.target.closest('.act [data-act]');if(btn)act(btn)});
if(navigator.share)d.querySelectorAll('.act [data-act=native]').forEach(function(n){n.hidden=false});
window.addEventListener('storage',paint);
paint();loadCounts();
/* /saved/ list */
var list=d.querySelector('.svl');
if(list){var b0=list.getAttribute('data-b')||'',em=d.querySelector('.svempty'),clr=d.querySelector('[data-act=clear]');
 function mk(tag,cls,txt){var n=d.createElement(tag);if(cls)n.className=cls;if(txt!=null)n.textContent=txt;return n}
 function pair(cls,en,k){var s=mk('span');s.appendChild(mk('span','en',en));s.appendChild(mk('span','ko',k));return s}
 function render(){var s=saved();list.textContent='';em.hidden=s.length>0;if(clr)clr.hidden=!s.length;
  s.forEach(function(x){var li=mk('li'),a=mk('a','st');a.href=b0+x.u;a.appendChild(mk('span','en',x.te||x.tk));a.appendChild(mk('span','ko',x.tk||x.te));li.appendChild(a);
   var m=mk('div','sm',(x.i?'No.'+x.i+' · ':'')+(x.d||''));li.appendChild(m);
   var r=mk('button','ab rm');r.type='button';r.setAttribute('data-rm',x.id);r.appendChild(mk('span','tx')).appendChild(pair('','Remove','삭제'));li.appendChild(r);list.appendChild(li)})}
 d.addEventListener('click',function(e){var r=e.target.closest('[data-rm]');if(r){wr('ww_saved',saved().filter(function(x){return x.id!==r.getAttribute('data-rm')}));render();return}
  if(e.target.closest('[data-act=clear]')){if(confirm(ko()?'저장한 글을 모두 지울까?':'Remove all saved articles?')){wr('ww_saved',[]);render()}}});
 window.addEventListener('storage',render);render()}
})();"""
