(function () {
  var cards = [].slice.call(document.querySelectorAll('.shaft'));
  if (!cards.length) return;
  function fit() {
    var w = document.documentElement.clientWidth;
    cards.forEach(function (c) {
      c.style.width = w + 'px'; c.style.marginLeft = '0';
      if (!c.offsetParent) return;
      c.style.marginLeft = -c.parentElement.getBoundingClientRect().left + 'px';
    });
  }
  var lg = document.getElementById('lg'); if (lg) lg.addEventListener('click', function () { setTimeout(fit, 60); });
  fit(); addEventListener('resize', fit); addEventListener('load', fit);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window)) { cards.forEach(function (c) { c.classList.add('on'); }); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } });
  }, { threshold: .3 });
  cards.forEach(function (c) { io.observe(c); });
  if (reduce) return;
  var tick = false;
  function upd() {
    tick = false;
    var vh = innerHeight;
    cards.forEach(function (c) {
      var r = c.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = (vh - r.top) / (vh + r.height);
      c.style.setProperty('--st', Math.max(0, Math.min(3, Math.floor(p * 4))));
    });
  }
  addEventListener('scroll', function () { if (!tick) { tick = true; requestAnimationFrame(upd); } }, { passive: true });
  upd();

  /* chapter marker: small fixed label, switches by hard cut */
  var hud = document.createElement('div'); hud.className = 'sh-hud'; hud.setAttribute('aria-hidden', 'true'); document.body.appendChild(hud);
  function hudUpd() {
    var vis = cards.filter(function (c) { return c.offsetParent; });
    var vh = innerHeight, cur = -1, inCard = false;
    vis.forEach(function (c, i) {
      var r = c.getBoundingClientRect();
      if (r.top < vh * .5) cur = i;
      if (r.top < vh * .6 && r.bottom > vh * .4) inCard = true;
    });
    var txt = cur < 0 ? '' : (('0' + (cur + 1)).slice(-2) + ' / ' + ('0' + vis.length).slice(-2));
    if (hud.textContent !== txt) hud.textContent = txt;
    hud.className = 'sh-hud' + (txt && !inCard ? ' show' : '');
  }
  addEventListener('scroll', function () { requestAnimationFrame(hudUpd); }, { passive: true });
  hudUpd();
})();
