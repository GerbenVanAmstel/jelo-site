// Jelo — small, quiet motion for every page.
//  • content eases in as it scrolls into view
//  • the Jelo eyes follow the pointer and blink now and then
//  • the header gets a soft edge once you scroll
(function () {
  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = document.documentElement;

  // ---------- Header ----------
  var nav = document.querySelector('.nav');
  var onScroll = function () { if (nav) nav.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  if (reduced) return;

  // ---------- Reveal on scroll ----------
  // Only for things below the fold, so nothing on screen ever blinks out.
  var groups = [
    '.section-head', '.services > li', '.steps li', '.link-list li',
    '.cta-box', '.faq details', '.garments', '.footer__cols > *'
  ];
  var vh = window.innerHeight;
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (!en.isIntersecting) return;
      en.target.classList.add('is-in');
      io.unobserve(en.target);
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 }) : null;
  if (io) {
    groups.forEach(function (sel) {
      var els = document.querySelectorAll(sel);
      var row = 0, lastTop = null;
      Array.prototype.forEach.call(els, function (el) {
        var top = el.getBoundingClientRect().top;
        if (top < vh * 0.92) return;
        // stagger items that sit on the same row
        if (lastTop !== null && Math.abs(top - lastTop) < 4) row++; else row = 0;
        lastTop = top;
        el.style.setProperty('--rv-d', Math.min(row, 4) * 0.07 + 's');
        el.classList.add('rv');
        io.observe(el);
      });
    });
  }

  // ---------- Living eyes ----------
  var eyes = Array.prototype.map.call(document.querySelectorAll('svg.eye'), function (svg) {
    return { svg: svg, pupil: svg.querySelector('.eye__pupil'), x: 0, y: 0, tx: 0, ty: 0 };
  }).filter(function (e) { return e.pupil; });
  if (!eyes.length) return;

  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var running = false;
  var tick = function () {
    var moving = false;
    eyes.forEach(function (e) {
      e.x += (e.tx - e.x) * 0.12;
      e.y += (e.ty - e.y) * 0.12;
      if (Math.abs(e.tx - e.x) > 0.01 || Math.abs(e.ty - e.y) > 0.01) moving = true;
      e.pupil.style.transform = 'translate(' + e.x.toFixed(2) + 'px,' + e.y.toFixed(2) + 'px)';
    });
    if (moving) requestAnimationFrame(tick); else running = false;
  };
  var kick = function () { if (!running) { running = true; requestAnimationFrame(tick); } };
  var lookAt = function (x, y) {
    eyes.forEach(function (e) {
      var r = e.svg.getBoundingClientRect();
      if (!r.width) return;
      var dx = x - (r.left + r.width / 2), dy = y - (r.top + r.height / 2);
      var k = 1 / (Math.hypot(dx, dy) + 160);
      e.tx = dx * k * 4.5;   // the eye shape is 35 × 21 units: keep the pupil inside
      e.ty = dy * k * 2.2;
    });
    kick();
  };
  if (fine) {
    window.addEventListener('pointermove', function (ev) { lookAt(ev.clientX, ev.clientY); }, { passive: true });
  } else {
    // touch screens: an occasional idle glance
    setInterval(function () {
      eyes.forEach(function (e) { e.tx = (Math.random() - 0.5) * 7; e.ty = (Math.random() - 0.5) * 2.5; });
      kick();
    }, 2600);
  }

  // blink every few seconds
  var blink = function () {
    eyes.forEach(function (e) { e.svg.classList.add('is-blink'); });
    setTimeout(function () { eyes.forEach(function (e) { e.svg.classList.remove('is-blink'); }); }, 140);
    setTimeout(blink, 3500 + Math.random() * 4500);
  };
  setTimeout(blink, 2500);
})();
