/* Aryan portfolio: motion + interaction layer. No dependencies.
   Content is fully readable without this file; under prefers-reduced-motion
   everything appears immediately. See DESIGN.md "Motion". */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  function once(el, fn, margin) {
    if (!el) return;
    if (!hasIO || reduce) { fn(); return; }
    var io = new IntersectionObserver(function (es) {
      if (es[0].isIntersecting) { io.disconnect(); fn(); }
    }, { rootMargin: margin || '0px 0px -12% 0px', threshold: 0.05 });
    io.observe(el);
  }

  /* ---------- Header: solid on scroll, progress, back-to-top, menu ---------- */
  var top = $('.top');
  var bar = $('.progress');
  var totop = $('.totop');
  function onScroll() {
    var y = scrollY;
    if (top) top.classList.toggle('solid', y > 24);
    var max = root.scrollHeight - innerHeight;
    if (bar) bar.style.setProperty('--p', max > 0 ? Math.min(1, y / max) : 0);
    if (totop) totop.classList.toggle('show', y > 700);
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();
  if (totop) totop.addEventListener('click', function () { scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  var menu = $('.menu');
  if (menu) {
    menu.addEventListener('click', function () {
      var open = top.classList.toggle('open');
      menu.setAttribute('aria-expanded', String(open));
    });
    $$('.nav a').forEach(function (a) { a.addEventListener('click', function () { top.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); }); });
  }

  /* ---------- Theme toggle with a circular reveal ---------- */
  var themeBtn = $('.theme');
  if (themeBtn) {
    var sync = function () { themeBtn.setAttribute('aria-pressed', String(root.dataset.theme === 'dark')); };
    sync();
    themeBtn.addEventListener('click', function (e) {
      var flip = function () {
        root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
        try { localStorage.setItem('aryan-theme', root.dataset.theme); } catch (err) {}
        sync();
      };
      if (!document.startViewTransition || reduce) { flip(); return; }
      var r = themeBtn.getBoundingClientRect();
      var x = r.left + r.width / 2, y = r.top + r.height / 2;
      var end = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
      root.classList.add('theme-swap');
      var t = document.startViewTransition(flip);
      t.ready.then(function () {
        root.animate({ clipPath: ['circle(0px at ' + x + 'px ' + y + 'px)', 'circle(' + end + 'px at ' + x + 'px ' + y + 'px)'] },
          { duration: 650, easing: 'cubic-bezier(.22,1,.36,1)', pseudoElement: '::view-transition-new(root)' });
      });
      t.finished.then(function () { root.classList.remove('theme-swap'); });
    });
  }

  /* ---------- Scroll reveals with sibling stagger ---------- */
  var anim = $$('[data-a]');
  if (!hasIO || reduce) {
    anim.forEach(function (el) { el.classList.add('in'); });
  } else {
    var rio = new IntersectionObserver(function (es) {
      var batch = es.filter(function (e) { return e.isIntersecting; }).map(function (e) { return e.target; });
      batch.sort(function (a, b) { return a.getBoundingClientRect().top - b.getBoundingClientRect().top || a.getBoundingClientRect().left - b.getBoundingClientRect().left; });
      batch.forEach(function (el, i) {
        if (!el.style.getPropertyValue('--d')) el.style.setProperty('--d', Math.min(i, 6) * 0.08 + 's');
        el.classList.add('in');
        rio.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    anim.forEach(function (el) { rio.observe(el); });
  }

  /* ---------- Count-up numbers ---------- */
  $$('[data-count]').forEach(function (el) {
    var target = parseFloat(el.dataset.count);
    var dec = (el.dataset.count.split('.')[1] || '').length;
    if (reduce) return;
    el.textContent = (0).toFixed(dec);
    once(el, function () {
      var t0 = performance.now(), dur = 1400;
      (function step(now) {
        var p = Math.min(1, (now - t0) / dur);
        var e = 1 - Math.pow(1 - p, 4);
        el.textContent = (target * e).toFixed(dec);
        if (p < 1) requestAnimationFrame(step); else el.textContent = target.toFixed(dec);
      })(t0);
    });
  });

  /* ---------- Typed role line ---------- */
  var typed = $('[data-typed]');
  if (typed) {
    var words = JSON.parse(typed.dataset.typed);
    if (!reduce) {
      var w = 0, i = words[0].length, del = true;
      var tick = function () {
        var word = words[w];
        typed.textContent = word.slice(0, i);
        if (!del && i === word.length) { del = true; return setTimeout(tick, 2000); }
        if (del && i === 0) { del = false; w = (w + 1) % words.length; return setTimeout(tick, 300); }
        i += del ? -1 : 1;
        setTimeout(tick, del ? 30 : 65);
      };
      setTimeout(tick, 2600);
    }
  }

  /* ---------- Skills matrix, bars, timeline line ---------- */
  $$('.matrix').forEach(function (m) {
    $$('tbody tr', m).forEach(function (tr, r) {
      $$('.dot', tr).forEach(function (d, c) { d.style.setProperty('--dd', (r * 0.045 + c * 0.03) + 's'); });
    });
    if (!reduce) m.classList.add('pre');
    once(m, function () { m.classList.remove('pre'); });
  });
  $$('.bars, .zz').forEach(function (b) {
    if (!reduce) b.classList.add('pre');
    once(b, function () { b.classList.remove('pre'); }, '0px 0px -20% 0px');
  });

  /* ---------- Project filter ---------- */
  $$('.filters').forEach(function (bar) {
    var grid = document.getElementById(bar.dataset.for);
    if (!grid) return;
    var cards = $$('.card', grid);
    var btns = $$('button', bar);
    function apply(f, instant) {
      btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.f === f)); });
      cards.forEach(function (c) {
        var show = f === 'all' || (' ' + c.dataset.cat + ' ').indexOf(' ' + f + ' ') > -1;
        if (instant || reduce) { c.classList.toggle('hide', !show); c.classList.remove('out'); return; }
        if (show && c.classList.contains('hide')) {
          c.classList.add('out'); c.classList.remove('hide');
          requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.remove('out'); }); });
        } else if (!show && !c.classList.contains('hide')) {
          c.classList.add('out');
          setTimeout(function () { if (c.classList.contains('out')) c.classList.add('hide'); }, 320);
        }
      });
    }
    btns.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.f); }); });
    apply(bar.dataset.preset || 'all', true);
  });

  /* ---------- Case-study table of contents ---------- */
  var toc = $$('.toc a');
  if (toc.length && hasIO) {
    var map = {};
    toc.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var tio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          toc.forEach(function (a) { a.classList.remove('on'); });
          var a = map[e.target.id]; if (a) a.classList.add('on');
        }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) tio.observe(s); });
  }
  /* Home page: highlight nav item for the section in view */
  var secLinks = $$('.nav a[data-sec]');
  if (secLinks.length && hasIO) {
    var sio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        secLinks.forEach(function (a) { a.toggleAttribute('aria-current', a.dataset.sec === e.target.id); });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    secLinks.forEach(function (a) { var s = document.getElementById(a.dataset.sec); if (s) sio.observe(s); });
  }

  /* ---------- Lightbox ---------- */
  var lb;
  $$('a.fig').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey) return;
      e.preventDefault();
      if (!lb) {
        lb = document.createElement('div');
        lb.className = 'lb';
        lb.setAttribute('role', 'dialog');
        lb.setAttribute('aria-modal', 'true');
        lb.innerHTML = '<button type="button" aria-label="Close">✕</button><img alt=""><p></p>';
        document.body.appendChild(lb);
        var close = function () { lb.classList.remove('on'); };
        lb.addEventListener('click', close);
        addEventListener('keydown', function (k) { if (k.key === 'Escape') close(); });
      }
      var img = a.querySelector('img');
      var cap = a.parentElement.querySelector('figcaption');
      $('img', lb).src = a.getAttribute('href');
      $('img', lb).alt = img ? img.alt : '';
      $('p', lb).textContent = cap ? cap.textContent : '';
      lb.classList.add('on');
      $('button', lb).focus();
    });
  });

  /* ---------- AXI4-Lite timing diagram ---------- */
  var box = $('[data-timing]');
  if (box) drawTiming(box);

  function drawTiming(box) {
    var NS = 'http://www.w3.org/2000/svg';
    var N = 12, NAME = 92, VAL = 70, L = NAME + VAL + 14, W = 52, H = 18, ROW = 30, TOP = 46;
    var S = [
      { n: 'ACLK', clk: true },
      { n: 'AWVALID', v: [0,1,1,0,0,0,0,0,0,0,0,0] },
      { n: 'AWREADY', v: [0,0,1,0,0,0,0,0,0,0,0,0] },
      { n: 'AWADDR',  b: ['','0x12','0x12','','','','','','','','',''] },
      { n: 'WVALID',  v: [0,1,1,1,0,0,0,0,0,0,0,0] },
      { n: 'WREADY',  v: [0,0,0,1,0,0,0,0,0,0,0,0] },
      { n: 'WDATA',   b: ['','0x41','0x41','0x41','','','','','','','',''] },
      { n: 'BVALID',  v: [0,0,0,0,1,1,0,0,0,0,0,0] },
      { n: 'BREADY',  v: [0,0,0,0,0,1,0,0,0,0,0,0] },
      { n: 'ARVALID', v: [0,0,0,0,0,0,0,1,1,0,0,0] },
      { n: 'ARREADY', v: [0,0,0,0,0,0,0,0,1,0,0,0] },
      { n: 'RVALID',  v: [0,0,0,0,0,0,0,0,0,1,1,0] },
      { n: 'RDATA',   b: ['','','','','','','','','','0x41','0x41',''] }
    ];
    var EV = { 2: 'AW accepted', 3: 'W accepted → VRAM[0x12] = "A"', 5: 'B: OKAY', 8: 'AR accepted', 10: 'R: 0x41 ✓ matches write' };
    var width = L + N * W + 10, height = TOP + S.length * ROW + 34;
    var svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + width + ' ' + height);
    svg.setAttribute('role', 'img');
    svg.setAttribute('aria-label', 'AXI4-Lite write of 0x41 to address 0x12, then a read that returns 0x41. Handshakes complete in cycles 2, 3, 5, 8 and 10.');
    function mk(tag, at, parent) {
      var e = document.createElementNS(NS, tag);
      for (var k in at) e.setAttribute(k, at[k]);
      (parent || svg).appendChild(e);
      return e;
    }
    function x(c) { return L + c * W; }
    // header
    var t = mk('text', { class: 'hdr', x: 0, y: 14 }); t.textContent = 'SIGNAL';
    t = mk('text', { class: 'hdr', x: NAME, y: 14 }); t.textContent = '@ CURSOR';
    [['WRITE', 1, 6], ['READ', 7, 11]].forEach(function (p) {
      mk('line', { class: 'phasebar', x1: x(p[1]) + 4, x2: x(p[2]) - 4, y1: 22, y2: 22 });
      var tx = mk('text', { class: 'phase', x: (x(p[1]) + x(p[2])) / 2, y: 16 }); tx.textContent = p[0];
    });
    for (var c = 0; c <= N; c++) {
      mk('line', { class: 'gl', x1: x(c), x2: x(c), y1: TOP - 14, y2: height - 30 });
      if (c < N) { var ct = mk('text', { class: 'hdr', x: x(c) + W / 2 - 4, y: TOP - 18 }); ct.textContent = c; }
    }
    mk('line', { class: 'colsep', x1: L - 8, x2: L - 8, y1: 4, y2: height - 4 });
    // handshake highlights
    [[2, 1], [3, 4], [5, 7], [8, 9], [10, 11]].forEach(function (h) {
      mk('rect', { class: 'hs', x: x(h[0]), y: TOP + h[1] * ROW - 4, width: W, height: ROW * 2 - 4, rx: 4 });
    });
    var vals = [];
    S.forEach(function (s, k) {
      var y0 = TOP + k * ROW, hi = y0 + 2, lo = y0 + H, mid = (hi + lo) / 2;
      var lt = mk('text', { class: 'lbl', x: 0, y: mid + 4 }); lt.textContent = s.n;
      vals.push(mk('text', { class: 'val', x: NAME, y: mid + 4 }));
      var d;
      if (s.clk) {
        d = 'M' + x(0) + ',' + lo;
        for (var c = 0; c < N; c++) d += ' L' + x(c) + ',' + hi + ' L' + (x(c) + W / 2) + ',' + hi + ' L' + (x(c) + W / 2) + ',' + lo + ' L' + x(c + 1) + ',' + lo;
        mk('path', { class: 'tr clk', d: d });
      } else if (s.v) {
        var y = s.v[0] ? hi : lo; d = 'M' + x(0) + ',' + y;
        s.v.forEach(function (v, c) { var ny = v ? hi : lo; if (ny !== y) { d += ' L' + (x(c) + 4) + ',' + y + ' L' + (x(c) + 4) + ',' + ny; y = ny; } d += ' L' + (x(c + 1)) + ',' + y; });
        mk('path', { class: 'tr', d: d });
      } else {
        var c = 0;
        while (c < N) {
          if (!s.b[c]) { mk('path', { class: 'tr', d: 'M' + x(c) + ',' + mid + ' L' + x(c + 1) + ',' + mid }); c++; continue; }
          var e = c; while (e + 1 < N && s.b[e + 1] === s.b[c]) e++;
          var x1 = x(c) + 4, x2 = x(e + 1) + 4;
          mk('path', { class: 'bus', d: 'M' + x1 + ',' + mid + ' L' + (x1 + 5) + ',' + hi + ' L' + (x2 - 5) + ',' + hi + ' L' + x2 + ',' + mid + ' L' + (x2 - 5) + ',' + lo + ' L' + (x1 + 5) + ',' + lo + ' Z' });
          var bt = mk('text', { class: 'bt', x: (x1 + x2) / 2, y: mid + 4 }); bt.textContent = s.b[c];
          c = e + 1;
        }
      }
    });
    var evY = TOP + S.length * ROW + 14;
    var evLabel = mk('text', { class: 'lbl', x: 0, y: evY }); evLabel.textContent = 'event';
    var evText = mk('text', { class: 'ev', x: L, y: evY });
    // cursor
    var cur = mk('g', { class: 'cur' });
    var cl = mk('line', { x1: 0, x2: 0, y1: TOP - 10, y2: height - 30 }, cur);
    var cr = mk('rect', { x: 0, y: TOP - 30, width: 30, height: 15, rx: 3 }, cur);
    var ctt = mk('text', { x: 0, y: TOP - 19 }, cur);
    box.querySelector('.timing-scroll').appendChild(svg);
    $$('.tr, .bus', svg).forEach(function (p) { try { p.style.setProperty('--len', Math.ceil(p.getTotalLength())); } catch (err) {} });

    function show(c) {
      c = Math.max(0, Math.min(N - 1, c));
      var cx = x(c) + W / 2 + 4;
      cl.setAttribute('x1', cx); cl.setAttribute('x2', cx);
      cr.setAttribute('x', cx - 15); ctt.setAttribute('x', cx); ctt.textContent = 't' + c;
      S.forEach(function (s, k) {
        vals[k].textContent = s.clk ? '↑' : s.v ? String(s.v[c]) : (s.b[c] || 'x');
      });
      evText.textContent = EV[c] || '·';
      evText.setAttribute('class', EV[c] ? 'ev hit' : 'ev');
      evText.setAttribute('x', Math.min(cx + 8, width - 260));
    }
    function fromEvt(e) {
      var pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY;
      var p = pt.matrixTransform(svg.getScreenCTM().inverse());
      if (p.x < L) return;
      show(Math.floor((p.x - L) / W));
    }
    svg.addEventListener('pointermove', fromEvt);
    svg.addEventListener('pointerdown', fromEvt);
    show(3);
    if (reduce) { box.classList.add('on'); return; }
    once(box, function () {
      box.classList.add('on');
      // auto-sweep the cursor once so visitors see it move
      var c = 0;
      var iv = setInterval(function () { show(c++); if (c > 10) { clearInterval(iv); show(3); } }, 160);
      svg.addEventListener('pointermove', function () { clearInterval(iv); }, { once: true });
    }, '0px 0px -25% 0px');
  }
})();
