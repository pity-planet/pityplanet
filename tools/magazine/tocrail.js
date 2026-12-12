/* Chapter rail: a thin fixed list at the right edge of article pages (wide screens only).
   Collapsed: short ticks with chapter numbers. Hover or keyboard focus: titles unfold. The chapter being read is orange.
   No animation beyond the width change; hidden below 1400px and in print. */
(function () {
  var art = document.querySelector('.art-text'); if (!art) return;
  var nav = document.createElement('nav'); nav.className = 'toc-rail'; nav.setAttribute('aria-label', 'Chapters / 장 목차');
  document.body.appendChild(nav);
  var heads = [], links = [];
  function lang() { return document.documentElement.lang === 'ko' ? 'ko' : 'en'; }
  function build() {
    nav.innerHTML = ''; heads = []; links = [];
    [].slice.call(art.querySelectorAll('h2.ch')).forEach(function (h) {
      if (!h.offsetHeight && !h.querySelector('.shaft')) return;
      if (h.offsetParent === null) return;
      var c = h.querySelector('.cht'), n = h.querySelector('.num');
      var a = document.createElement('a'); a.href = '#' + (h.id || ''); a.tabIndex = 0;
      var num = n ? n.textContent.trim() : String(heads.length + 1);
      a.innerHTML = '<i>' + num + '</i><span>' + (c ? c.textContent.trim() : '') + '</span>';
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var y = h.getBoundingClientRect().top + window.scrollY - 70;
        var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
        window.scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
      });
      nav.appendChild(a); heads.push(h); links.push(a);
    });
    nav.hidden = heads.length < 2; mark();
  }
  var tick = false;
  function mark() {
    tick = false; var cur = -1, line = innerHeight * 0.35;
    heads.forEach(function (h, i) { if (h.getBoundingClientRect().top <= line) cur = i; });
    links.forEach(function (a, i) { a.className = i === cur ? 'on' : ''; a.setAttribute('aria-current', i === cur ? 'true' : 'false'); });
  }
  addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(mark); } }, { passive: true });
  addEventListener('resize', mark);
  new MutationObserver(function () { setTimeout(build, 60); }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
  build(); addEventListener('load', build);
})();
