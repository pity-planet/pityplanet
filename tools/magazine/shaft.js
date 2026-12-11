(function () {
  var cards = [].slice.call(document.querySelectorAll('.shaft'));
  if (!cards.length) return;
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
})();
