(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---- Theme: stored choice, else system preference ----
  let stored = null;
  try { stored = localStorage.getItem('aryan-theme'); } catch {}
  root.dataset.theme = stored || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');

  document.addEventListener('DOMContentLoaded', () => {
    // Theme toggle
    const button = document.querySelector('.theme');
    if (button) {
      const sync = () => {
        const dark = root.dataset.theme === 'dark';
        button.setAttribute('aria-pressed', String(dark));
        button.textContent = dark ? '☀ Light' : '☾ Dark';
      };
      sync();
      button.hidden = false;
      button.addEventListener('click', () => {
        const flip = () => {
          root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
          try { localStorage.setItem('aryan-theme', root.dataset.theme); } catch {}
          sync();
        };
        if (document.startViewTransition && !reduce) document.startViewTransition(flip); else flip();
      });
    }

    // Mark the current page in the nav
    const here = location.pathname.split('/').pop() || 'index.html';
    document.querySelectorAll('.mast nav a').forEach(a => {
      if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page');
    });

    // Scroll progress bar under the header
    const header = document.querySelector('body > header');
    if (header) {
      const bar = document.createElement('div');
      bar.className = 'progress';
      header.appendChild(bar);
      const update = () => {
        const max = document.documentElement.scrollHeight - innerHeight;
        bar.style.setProperty('--p', max > 0 ? Math.min(1, scrollY / max) : 0);
      };
      addEventListener('scroll', update, { passive: true });
      addEventListener('resize', update);
      update();
    }

    // Scroll reveals: tag common blocks automatically, stagger siblings
    const targets = document.querySelectorAll(
      '.reveal, main .titlecard, .case > section, .case figure, .skill, .timeline > li, .stats, .contact, .sechead, .wave, .facts'
    );
    if ('IntersectionObserver' in window && !reduce) {
      const io = new IntersectionObserver(entries => {
        entries.forEach(e => {
          if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: .08 });
      targets.forEach(el => {
        if (el.closest('.home-hero')) return;
        el.classList.add('reveal');
        const sibs = [...el.parentElement.children].filter(c => c.matches('.titlecard, .skill, .timeline > li'));
        const i = sibs.indexOf(el);
        if (i > 0) el.style.setProperty('--d', `${Math.min(i, 5) * 80}ms`);
        io.observe(el);
      });
    }

    typeRoles();
    drawWave();
  });

  // ---- Typing effect for the hero role line ----
  function typeRoles() {
    const el = document.querySelector('[data-roles]');
    if (!el) return;
    const roles = JSON.parse(el.dataset.roles);
    if (reduce) { el.textContent = roles[0]; return; }
    let r = 0, i = 0, del = false;
    const tick = () => {
      const word = roles[r];
      el.textContent = word.slice(0, i);
      if (!del && i === word.length) { del = true; return setTimeout(tick, 1900); }
      if (del && i === 0) { del = false; r = (r + 1) % roles.length; return setTimeout(tick, 350); }
      i += del ? -1 : 1;
      setTimeout(tick, del ? 28 : 62);
    };
    tick();
  }

  // ---- AXI4-Lite write transaction waveform ----
  function drawWave() {
    const box = document.querySelector('.wave[data-wave]');
    if (!box) return;
    const NS = 'http://www.w3.org/2000/svg';
    const cycles = 10, L = 96, W = 64, H = 22, rowH = 38, top = 14;
    // Each signal: one value per clock cycle
    const sigs = [
      { name: 'ACLK', clk: true },
      { name: 'AWVALID', v: [0,1,1,0,0,0,0,0,0,0] },
      { name: 'AWREADY', v: [0,0,1,0,0,0,0,0,0,0] },
      { name: 'WVALID',  v: [0,1,1,1,0,0,0,0,0,0] },
      { name: 'WREADY',  v: [0,0,0,1,0,0,0,0,0,0] },
      { name: 'WDATA',   bus: ['', 'x0041', 'x0041', 'x0041', '', '', '', '', '', ''] },
      { name: 'BVALID',  v: [0,0,0,0,1,1,0,0,0,0] },
      { name: 'BREADY',  v: [0,0,0,0,0,1,0,0,0,0] },
    ];
    const width = L + cycles * W + 8;
    const height = top + sigs.length * rowH;
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
    svg.setAttribute('role', 'img');
    svg.setAttribute('aria-label', 'AXI4-Lite write: address and data handshakes complete in cycles 2 and 3, write response handshake in cycle 5.');
    const mk = (tag, attrs, parent = svg) => {
      const n = document.createElementNS(NS, tag);
      for (const k in attrs) n.setAttribute(k, attrs[k]);
      parent.appendChild(n);
      return n;
    };
    for (let c = 0; c <= cycles; c++) mk('line', { class: 'gridline', x1: L + c * W, x2: L + c * W, y1: 4, y2: height - 4 });
    // Highlight handshake beats (VALID && READY)
    [[2, 1], [3, 3], [5, 6]].forEach(([c, row]) => mk('rect', { class: 'hs', x: L + c * W + 6, y: top + row * rowH - 6, width: W, height: rowH * 2 - 2, rx: 4 }));

    sigs.forEach((s, k) => {
      const y0 = top + k * rowH;
      const hi = y0 + 2, lo = y0 + H;
      const t = mk('text', { class: 'lbl', x: 0, y: y0 + H / 2 + 6 });
      t.textContent = s.name;
      let d = '';
      if (s.clk) {
        d = `M${L},${lo}`;
        for (let c = 0; c < cycles; c++) {
          const x = L + c * W;
          d += ` L${x},${hi} L${x + W / 2},${hi} L${x + W / 2},${lo} L${x + W},${lo}`;
        }
        mk('path', { class: 'trace clk', d });
      } else if (s.v) {
        let y = s.v[0] ? hi : lo;
        d = `M${L},${y}`;
        s.v.forEach((v, c) => {
          const ny = v ? hi : lo, x = L + c * W;
          if (ny !== y) { d += ` L${x + 6},${y} L${x + 6},${ny}`; y = ny; }
          d += ` L${x + W + 6},${y}`;
        });
        mk('path', { class: 'trace', d });
      } else if (s.bus) {
        // Draw contiguous segments as hexagonal bus shapes
        let c = 0;
        while (c < cycles) {
          if (!s.bus[c]) { mk('line', { class: 'trace', x1: L + c * W, x2: L + (c + 1) * W, y1: (hi + lo) / 2, y2: (hi + lo) / 2 }); c++; continue; }
          let e = c; while (e + 1 < cycles && s.bus[e + 1] === s.bus[c]) e++;
          const x1 = L + c * W + 6, x2 = L + (e + 1) * W + 6, m = (hi + lo) / 2;
          mk('path', { class: 'bus', d: `M${x1},${m} L${x1 + 6},${hi} L${x2 - 6},${hi} L${x2},${m} L${x2 - 6},${lo} L${x1 + 6},${lo} Z` });
          const tx = mk('text', { class: 'bustxt', x: (x1 + x2) / 2, y: m + 4 });
          tx.textContent = s.bus[c];
          c = e + 1;
        }
      }
    });

    // Cursor + live readout
    const cur = mk('g', { class: 'cursor' });
    const cl = mk('line', { x1: 0, x2: 0, y1: 2, y2: height - 2 }, cur);
    const ct = mk('text', { x: 0, y: 11 }, cur);
    box.querySelector('.wave-plot').appendChild(svg);
    svg.querySelectorAll('.trace, .bus').forEach(p => {
      try { p.style.setProperty('--len', Math.ceil(p.getTotalLength())); } catch {}
    });

    const read = box.querySelector('.wave-read');
    const show = c => {
      c = Math.max(0, Math.min(cycles - 1, c));
      const x = L + c * W + W / 2 + 6;
      cl.setAttribute('x1', x); cl.setAttribute('x2', x);
      ct.setAttribute('x', x + 4); ct.textContent = `t${c}`;
      const v = n => sigs.find(s => s.name === n);
      const phase = c === 2 ? 'AW handshake' : c === 3 ? 'W handshake' : c === 5 ? 'B handshake' : (c < 2 ? 'idle → request' : c === 4 ? 'awaiting resp' : 'idle');
      if (read) read.innerHTML =
        `<div><span>cycle</span><b>${c}</b></div>` +
        `<div><span>AW v/r</span><b>${v('AWVALID').v[c]}/${v('AWREADY').v[c]}</b></div>` +
        `<div><span>W v/r</span><b>${v('WVALID').v[c]}/${v('WREADY').v[c]}</b></div>` +
        `<div><span>B v/r</span><b>${v('BVALID').v[c]}/${v('BREADY').v[c]}</b></div>` +
        `<div><span>phase</span><b>${phase}</b></div>`;
    };
    const fromEvent = e => {
      const pt = svg.createSVGPoint();
      pt.x = e.clientX; pt.y = e.clientY;
      const p = pt.matrixTransform(svg.getScreenCTM().inverse());
      show(Math.floor((p.x - L - 6) / W));
    };
    svg.addEventListener('pointermove', fromEvent);
    svg.addEventListener('pointerdown', fromEvent);
    show(2);

    if (reduce || !('IntersectionObserver' in window)) { box.classList.add('drawn'); return; }
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) { box.classList.add('drawn'); io.disconnect(); }
    }, { threshold: .3 });
    io.observe(box);
  }
})();
