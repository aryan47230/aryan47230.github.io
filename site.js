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

  /* ---------- Role view (set in <head> from for-*.html / ?for=) ---------- */
  var role = root.dataset.role;
  var PDF = { hw: 'Hardware', embedded: 'Embedded', ai: 'AI-ML', robotics: 'Robotics', swe: 'Software' };
  if (role && PDF[role]) {
    $$('[data-resume-link]').forEach(function (el) { el.href = 'resumes/Aryan-Aryan-' + PDF[role] + '-Resume.pdf'; el.target = '_blank'; el.rel = 'noopener'; });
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
      grid.classList.toggle('filtered', f !== 'all');
      cards.forEach(function (c) {
        var show = f === 'all' || (' ' + (c.dataset[bar.dataset.key || 'cat'] || '') + ' ').indexOf(' ' + f + ' ') > -1;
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
    bar.__apply = apply;
    var preset = bar.dataset.preset || 'all';
    try { var qd = new URLSearchParams(location.search).get('d'); if (qd && btns.some(function (x) { return x.dataset.f === qd; })) preset = qd; } catch (e) {}
    if (role && grid.classList.contains('scoped') && btns.some(function (x) { return x.dataset.f === role; })) preset = role;
    apply(preset, true);
    grid.classList.add('ready');
  });

  /* ---------- Home showcase loop: still under reduced motion, paused off screen ---------- */
  $$('video.sc-loop').forEach(function (v) {
    if (reduce) { v.removeAttribute('autoplay'); v.pause(); return; }
    if (hasIO) new IntersectionObserver(function (es) {
      if (es[0].isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause();
    }).observe(v);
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

  /* ---------- Tabs (swing phases) ---------- */
  $$('[data-rail]').forEach(function (rail) {
    var tabs = $$('[role="tab"]', rail), panels = $$('[role="tabpanel"]', rail);
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        tabs.forEach(function (x, j) { x.setAttribute('aria-selected', String(i === j)); panels[j].hidden = i !== j; });
      });
    });
  });

  /* ---------- F1TENTH intro-lab simulation ---------- */
  $$('[data-sim]').forEach(initSim);

  function initSim(box) {
    var cv = $('canvas', box), ctx = cv.getContext('2d');
    var W = 960, H = 540, dpr = Math.min(2, window.devicePixelRatio || 1);
    cv.width = W * dpr; cv.height = H * dpr; ctx.scale(dpr, dpr);
    var rd = {}; $$('[data-r]', box).forEach(function (e) { rd[e.dataset.r] = e; });
    var playBtn = $('.sim-play', box);
    function poly(pts) { var s = []; for (var i = 0; i < pts.length; i++) { var a = pts[i], b = pts[(i + 1) % pts.length]; s.push([a[0], a[1], b[0], b[1]]); } return s; }
    function rr(x0, y0, x1, y1, c) { return [[x0 + c, y0], [x1 - c, y0], [x1, y0 + c], [x1, y1 - c], [x1 - c, y1], [x0 + c, y1], [x0, y1 - c], [x0, y0 + c]]; }
    var OUT = rr(30, 30, 930, 510, 110), IN = rr(230, 190, 730, 350, 60);
    var base = poly(OUT).concat(poly(IN));
    var obstacles = [], aebObs = null, mode = 'wall', playing = !reduce, visible = false;
    var car, trail, prevErr, braking, stopT, lastScan = [], target = null, minTTC = Infinity;
    function reset() { car = { x: 470, y: 110, th: 0, v: 0, d: 0 }; trail = []; prevErr = 0; braking = false; stopT = 0; aebObs = null; }
    reset();
    function boxSegs(o) { var r = o.r; return poly([[o.x - r, o.y - r], [o.x + r, o.y - r], [o.x + r, o.y + r], [o.x - r, o.y + r]]); }
    function segs() { var s = base.slice(); obstacles.concat(aebObs ? [aebObs] : []).forEach(function (o) { s = s.concat(boxSegs(o)); }); return s; }
    function cast(px, py, ang, S) {
      var dx = Math.cos(ang), dy = Math.sin(ang), best = 420;
      for (var i = 0; i < S.length; i++) {
        var s = S[i], ex = s[2] - s[0], ey = s[3] - s[1];
        var den = dx * ey - dy * ex; if (Math.abs(den) < 1e-9) continue;
        var t = ((s[0] - px) * ey - (s[1] - py) * ex) / den;
        var u = ((s[0] - px) * dy - (s[1] - py) * dx) / den;
        if (t > 0 && u >= 0 && u <= 1 && t < best) best = t;
      }
      return best;
    }
    var N = 81, FOV = 270 * Math.PI / 180;
    function beamAng(i) { return -FOV / 2 + FOV * i / (N - 1); }
    function rangeAt(scan, a) { var i = Math.round((a + FOV / 2) / FOV * (N - 1)); return scan[Math.max(0, Math.min(N - 1, i))]; }
    function inCorridor(x, y) {
      function inside(P, x, y) { var c = false; for (var i = 0, j = P.length - 1; i < P.length; j = i++) { if (((P[i][1] > y) !== (P[j][1] > y)) && (x < (P[j][0] - P[i][0]) * (y - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0])) c = !c; } return c; }
      return inside(OUT, x, y) && !inside(IN, x, y);
    }
    function step(dt) {
      var S = segs(), scan = [];
      for (var i = 0; i < N; i++) scan.push(cast(car.x, car.y, car.th + beamAng(i), S));
      lastScan = scan; target = null;
      var vT = 0, d = 0;
      if (mode === 'gap') {
        var lo = Math.round((FOV / 2 - Math.PI / 2) / FOV * (N - 1)), hi = N - 1 - lo, r = scan.slice(lo, hi + 1).map(function (x) { return Math.min(x, 300); });
        var mi = 0; r.forEach(function (x, k) { if (x < r[mi]) mi = k; });
        var bub = Math.atan2(45, Math.max(r[mi], 1)), step_ = FOV / (N - 1);
        r = r.map(function (x, k) { return Math.abs(k - mi) * step_ < bub ? 0 : x; });
        var bs = 0, bl = 0, cs = -1;
        for (var k = 0; k <= r.length; k++) { if (k < r.length && r[k] > 130) { if (cs < 0) cs = k; } else if (cs >= 0) { if (k - cs > bl) { bl = k - cs; bs = cs; } cs = -1; } }
        if (bl > 0) {
          var bi = bs; for (var k2 = bs; k2 < bs + bl; k2++) if (r[k2] > r[bi]) bi = k2;
          var mid = bs + (bl - 1) / 2, pick = Math.round(0.5 * bi + 0.5 * mid);
          var ang = beamAng(lo + pick); target = ang;
          d = Math.max(-0.4, Math.min(0.4, ang * 0.7));
        }
        vT = Math.abs(d) < 0.12 ? 190 : Math.abs(d) < 0.28 ? 140 : 100;
      } else {
        var th = 50 * Math.PI / 180, b = rangeAt(scan, -Math.PI / 2), a = rangeAt(scan, -Math.PI / 2 + th);
        var al = Math.atan2(a * Math.cos(th) - b, a * Math.sin(th)), D = b * Math.cos(al) + 60 * Math.sin(al);
        var err = 85 - D, de = (err - prevErr) / dt; prevErr = err;
        d = Math.max(-0.4, Math.min(0.4, 0.010 * err + 0.0012 * de));
        target = -Math.PI / 2;
        vT = mode === 'aeb' ? 220 : (Math.abs(d) < 0.1 ? 200 : Math.abs(d) < 0.25 ? 140 : 100);
        if (mode === 'aeb' && !aebObs && !braking && car.v > 150) {
          var ox = car.x + Math.cos(car.th) * 230, oy = car.y + Math.sin(car.th) * 230;
          if (inCorridor(ox, oy)) aebObs = { x: ox, y: oy, r: 16 };
        }
      }
      // iTTC on every beam
      minTTC = Infinity;
      for (var j = 0; j < N; j++) { var rdot = -car.v * Math.cos(beamAng(j)); if (rdot < -1) { var t = scan[j] / -rdot; if (t < minTTC) minTTC = t; } }
      if (minTTC < 0.5) braking = true;
      if (braking) {
        car.v = Math.max(0, car.v - 900 * dt);
        if (car.v === 0) { stopT += dt; if (stopT > 1.1) { braking = false; stopT = 0; aebObs = null; if (mode !== 'aeb') { car.th += 0.0; } } }
      } else {
        car.v += Math.max(-500 * dt, Math.min(300 * dt, vT - car.v));
      }
      car.d += (d - car.d) * Math.min(1, dt * 12);
      car.th += car.v / 33 * Math.tan(car.d) * dt;
      car.x += Math.cos(car.th) * car.v * dt; car.y += Math.sin(car.th) * car.v * dt;
      var mn = Infinity; scan.forEach(function (x) { if (x < mn) mn = x; });
      if (mn < 10 || !inCorridor(car.x, car.y)) reset();
      trail.push([car.x, car.y]); if (trail.length > 160) trail.shift();
    }
    var col = {};
    function colors() { var cs = getComputedStyle(document.documentElement); ['--paper', '--sheet', '--ink', '--ink-2', '--accent', '--signal', '--rule', '--band-1', '--grid'].forEach(function (k) { col[k] = cs.getPropertyValue(k).trim(); }); }
    colors();
    new MutationObserver(colors).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
    function Y(y) { return H - y; }
    function path(P) { ctx.beginPath(); P.forEach(function (p, i) { i ? ctx.lineTo(p[0], Y(p[1])) : ctx.moveTo(p[0], Y(p[1])); }); ctx.closePath(); }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      ctx.fillStyle = col['--paper']; ctx.fillRect(0, 0, W, H);
      ctx.strokeStyle = col['--grid']; ctx.lineWidth = 1;
      for (var gx = 0; gx < W; gx += 40) { ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, H); ctx.stroke(); }
      for (var gy = 0; gy < H; gy += 40) { ctx.beginPath(); ctx.moveTo(0, gy); ctx.lineTo(W, gy); ctx.stroke(); }
      path(OUT); ctx.fillStyle = col['--sheet']; ctx.fill();
      path(IN); ctx.fillStyle = col['--paper']; ctx.fill();
      ctx.lineWidth = 4; ctx.strokeStyle = col['--ink']; path(OUT); ctx.stroke(); path(IN); ctx.stroke();
      obstacles.concat(aebObs ? [aebObs] : []).forEach(function (o) { ctx.fillStyle = o === aebObs ? col['--band-1'] : col['--ink']; ctx.fillRect(o.x - o.r, Y(o.y + o.r), o.r * 2, o.r * 2); });
      ctx.strokeStyle = col['--accent']; ctx.globalAlpha = .35; ctx.lineWidth = 3; ctx.beginPath();
      trail.forEach(function (p, i) { i ? ctx.lineTo(p[0], Y(p[1])) : ctx.moveTo(p[0], Y(p[1])); }); ctx.stroke(); ctx.globalAlpha = 1;
      ctx.lineWidth = 1;
      lastScan.forEach(function (r, i) {
        var a = car.th + beamAng(i), hx = car.x + Math.cos(a) * r, hy = car.y + Math.sin(a) * r;
        ctx.strokeStyle = col['--signal']; ctx.globalAlpha = .18; ctx.beginPath(); ctx.moveTo(car.x, Y(car.y)); ctx.lineTo(hx, Y(hy)); ctx.stroke();
        ctx.globalAlpha = .9; ctx.fillStyle = col['--signal']; if (r < 420) ctx.fillRect(hx - 2, Y(hy) - 2, 4, 4);
      });
      ctx.globalAlpha = 1;
      if (target !== null) { var ta = car.th + target, tl = mode === 'gap' ? 150 : 90; ctx.strokeStyle = col['--accent']; ctx.lineWidth = 3; ctx.setLineDash([8, 6]); ctx.beginPath(); ctx.moveTo(car.x, Y(car.y)); ctx.lineTo(car.x + Math.cos(ta) * tl, Y(car.y + Math.sin(ta) * tl)); ctx.stroke(); ctx.setLineDash([]); }
      ctx.save(); ctx.translate(car.x, Y(car.y)); ctx.rotate(-car.th);
      if (braking) { ctx.shadowColor = '#ff3b30'; ctx.shadowBlur = 18; }
      ctx.fillStyle = braking ? '#ff3b30' : col['--band-1']; ctx.fillRect(-18, -10, 36, 20);
      ctx.shadowBlur = 0; ctx.fillStyle = col['--paper']; ctx.fillRect(6, -6, 8, 12);
      ctx.restore();
      if (rd.v) rd.v.textContent = (car.v / 100).toFixed(2);
      if (rd.d) rd.d.textContent = (car.d * 180 / Math.PI).toFixed(1);
      if (rd.ttc) rd.ttc.textContent = isFinite(minTTC) && minTTC < 99 ? minTTC.toFixed(2) : '∞';
      if (rd.state) { rd.state.textContent = braking ? 'iTTC BRAKE' : 'driving'; rd.state.classList.toggle('brake', braking); }
    }
    var last = 0;
    function loop(t) {
      if (!playing || !visible) { last = 0; return; }
      var dt = last ? Math.min(0.05, (t - last) / 1000) : 1 / 60; last = t;
      for (var k = 0; k < 2; k++) step(dt / 2);
      draw(); requestAnimationFrame(loop);
    }
    function kick() { if (playing && visible) requestAnimationFrame(loop); }
    $$('[data-mode]', box).forEach(function (b) {
      b.addEventListener('click', function () {
        mode = b.dataset.mode; $$('[data-mode]', box).forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); });
        reset(); if (!playing) { step(1 / 60); draw(); }
      });
    });
    playBtn.addEventListener('click', function () { playing = !playing; playBtn.setAttribute('aria-pressed', String(playing)); playBtn.textContent = playing ? 'Pause' : 'Play'; kick(); });
    if (!playing) { playBtn.setAttribute('aria-pressed', 'false'); playBtn.textContent = 'Play'; }
    cv.addEventListener('click', function (e) {
      var r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W, y = H - (e.clientY - r.top) / r.height * H;
      if (!inCorridor(x, y) || Math.hypot(x - car.x, y - car.y) < 60) return;
      obstacles.push({ x: x, y: y, r: 14 }); if (obstacles.length > 6) obstacles.shift();
      if (!playing) { step(1 / 60); draw(); }
    });
    box.__sim = { step: step, reset: reset, get car() { return car; }, setMode: function (m) { mode = m; reset(); }, get braking() { return braking; }, get minTTC() { return minTTC; } };
    step(1 / 60); draw();
    if (hasIO) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; kick(); }, { threshold: 0.15 }).observe(box);
    else { visible = true; kick(); }
  }
})();

/* Interactive architecture: click (or arrow-key) a component to show its panel. */
(function () {
  document.querySelectorAll('[data-arch]').forEach(function (box) {
    var tabs = Array.prototype.slice.call(box.querySelectorAll('[role="tab"]'));
    var panels = Array.prototype.slice.call(box.querySelectorAll('[role="tabpanel"]'));
    function select(i, focus) {
      tabs.forEach(function (t, k) { t.setAttribute('aria-selected', k === i ? 'true' : 'false'); t.tabIndex = k === i ? 0 : -1; });
      panels.forEach(function (p, k) { p.hidden = k !== i; });
      if (focus) tabs[i].focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(i); });
      t.addEventListener('keydown', function (e) {
        var n = tabs.length;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); select((i + 1) % n, true); }
        else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); select((i - 1 + n) % n, true); }
        else if (e.key === 'Home') { e.preventDefault(); select(0, true); }
        else if (e.key === 'End') { e.preventDefault(); select(n - 1, true); }
      });
    });
    select(parseInt(box.getAttribute('data-start') || '0', 10) || 0);
    box.classList.add('is-ready');
  });
})();


/* Stack map: clicking a discipline row filters the project grid and scrolls to it. */
(function () {
  var map = document.querySelector('.smap');
  var bar = document.querySelector('.filters[data-key="disc"]');
  if (!map || !bar) return;
  map.querySelectorAll('[data-pick]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (bar.__apply) bar.__apply(b.dataset.pick);
      map.querySelectorAll('tr').forEach(function (tr) { tr.classList.toggle('sel', !!tr.querySelector('[data-pick="' + b.dataset.pick + '"]')); });
      bar.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    });
  });
})();
