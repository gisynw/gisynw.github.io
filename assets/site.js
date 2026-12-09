/* Yanan Wu personal site: progressive enhancements. Every page works without this file.
   Generated pages: index.html, 3d-maps.html, historical-maps.html, teaching.html (build_site.py). */
(() => {
'use strict';
const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
const LAND = "000000000000000000000000000000000000000000000,000000000000000000000000000000000000000000000,000000000000000000000000000000000000000000000,0000000000007f800ffc0000000000000000000000000,000000000017ff3fffffe000000000000040000000000,00000000061df0ffffff0000f8000000003c000000000,000000030027c3ffffff8000200000000006000000000,0000000038afc007ffff00000000030007ffc001d8000,0000000e88b7b003fffe000000000c003ffffec000000,80180009fc33fc00fffa00000300041dffffffeffc801,00fffbfe725d8f00fff800001ff000edfffffffffffdf,e0ffffffffff87c1ff8000007ffebffdfffffffffffff,31fffffffffd1f80fc01e000f9ebfffffffffffffffff,00fffffffff8034078000003e7fffffffffffffffffff,01fdffffffe01e0038000007e7ffffffffffffffff2f0,007807ffffe01e4000000007e3ffffffffffffff82200,001001fffff80fe000000182c7fffffffffffffe00f00,0080007fffff9ff8000003820ffffffffffffffc00e00,0000007fffff9ffc000006cfffffffffffffffffc0800,0000003ffffffffc000000dfffffffffffffffff40000,00000017ffffff460000007fffffffffffffffff40000,0000000fffffffc10000007ffffffffffffffffe40000,0000000fffffff600000007f7f97fffffffffffc00000,0000000ffffffe00000007f19f03fffffffffff8c0000,0000000ffffffc00000003c26f7fffffffffffe080000,0000000ffffff000000007c02dfffffffffff84080000,00000007fffff0000000018740fffffffffffe6300000,00000003fffff000000001fe022ffffffffffc4f00000,00000001ffffc000000003ff000ffffffffffc1800000,00000000ffff8000000007ffef7ffffffffffe0000000,000000003fc04000000007ffffffdffffffffe0000000,000000005f80400000001fffffefe7fffffffc0000000,000000002f80000000001fffffe7f41ffffffc0000000,000000000780c00000003ffffff7ff07fffff20000000,000000000786100000007ffffffbfe07fcff000000000,0000000003cc020000003ffffff9fe03f07e800000000,0000000000fc000000003ffffff9f801e07f020000000,00000000000f000000007ffffffde001c01f020000000,000000000003000000003ffffffe8001c01f820000000,0000000000010f0000003fffffff3000c013008000000,000000000000aff000001fffffffe000a012000000000,0000000000001ff800000fffffffe0002000008000000,0000000000001fff00000687ffffc000002c180000000,0000000000001fff80000001ffff80000014380000000,0000000000003fff80000001ffff000000187a0000000,0000000000003fffe0000003fffe0000000c781800000,0000000000003ffffc000001fffc00000006762b80000,0000000000007fffff000000fffc000000020101e0000,0000000000003fffff800000fffc00000001c001f0800,0000000000001fffff000000fffc000000000880d0200,0000000000001ffffe0000007ffc00000000000000000,0000000000000ffffe000000fffc20000000001c40000,0000000000000ffffe000000fffc2000000000fc60040,00000000000003fffc000000fff8e000000001fe60000,00000000000001fffc000000fff0e000000001ffe0000,00000000000001fffc0000007ff0c00000000ffff8080,00000000000001fff00000007ff0c00000001ffff8000,00000000000001ffc00000007fe0800000001ffffc000,00000000000001ffc00000003fc0000000001ffffe000,00000000000003ff800000003fc0000000001ffffe000,00000000000003ff800000001f80000000000ffffe000,00000000000003ff000000001f00000000000f07fc000,00000000000003f8000000000000000000000801f8008,00000000000007fc000000000000000000000000f8004,00000000000007e000000000000000000000000000006,00000000000007a00000000000000000000000003000c,00000000000003c000000000000000000000000010018,000000000000078000000000000000000000000000030,000000000000078000000000000000000000000000000,0000000000000f0000000000000000080000000000000,0000000000000e0000000000000000000000000000000,000000000000070000000000000000000000000000000,000000000000030000000000000000000000000000000,000000000000000000000000000000000000000000000,000000000000000000000000000000000000000000000,000000000000000000000000000000000000000000000,000000000000000000000000000000000000000000000,000000000000002000000000000000000000000000000,00000000000000c00000000000001e00020ff9ffe0000,00000000000000c0000000000013fff87fffffffff000,00000000000003e00000001ffffffff3fffffffffffc0,00000000038400f000001ffffffffffffffffffffffe0,00000ffff4ffffc000007ffffffffffffffffffffff80,0001ffffffffe000001ffffffffffffffffffffffff00,004fffffffffe00070fffffffffffffffffffffffff00,0000fffffffffe0080ffffffffffffffffffffffffc00,0007fffffffffffffffffffffffffffffffffffffff80,ff803ffffffffffffffffffffffffffffffffffffffff,fffffffffffffffffffffffffffffffffffffffffffff,fffffffffffffffffffffffffffffffffffffffffffff";
const D2R = Math.PI / 180;

/* ---------- Section reveal (IntersectionObserver, once) ---------- */
if ('IntersectionObserver' in window && !reduce) {
  document.documentElement.classList.add('js-rv');
  const io = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  $$('.reveal').forEach((el) => io.observe(el));
}

/* ---------- Scroll-spy and back-to-top ---------- */
const spyLinks = $$('.nav-links a[data-spy]');
const toTop = $('.to-top');
const onScroll = () => {
  if (spyLinks.length) {
    let active = null;
    spyLinks.forEach((a) => { const s = document.getElementById(a.dataset.spy); if (s && s.getBoundingClientRect().top < 160) active = a; });
    spyLinks.forEach((a) => a.classList.toggle('is-active', a === active));
  }
  if (toTop) toTop.classList.toggle('is-on', window.scrollY > 700);
};
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

/* ---------- Swap helper: fade a container out, change it, fade back in ---------- */
const swap = (box, change) => {
  if (reduce || !box) { change(); return; }
  clearTimeout(box._t);
  box.classList.add('is-out');
  box._t = setTimeout(() => { change(); box.classList.remove('is-out'); }, 280);
};
const setOn = (els, pred) => els.forEach((el, i) => { const on = pred(el, i); el.classList.toggle('is-on', on); if (el.hasAttribute('aria-selected')) el.setAttribute('aria-selected', String(on)); });

/* ---------- Typewriter ---------- */
const typed = $('[data-typed]');
if (typed) {
  const words = JSON.parse(typed.dataset.typed);
  if (reduce) typed.textContent = words[0];
  else {
    let w = 0, c = 0, del = false;
    const step = () => {
      const word = words[w]; let wait = del ? 35 : 75;
      if (!del) { c += 1; if (c >= word.length) { c = word.length; del = true; wait = 1700; } }
      else { c -= 1; if (c <= 0) { c = 0; del = false; w = (w + 1) % words.length; wait = 350; } }
      typed.textContent = word.slice(0, c);
      setTimeout(step, wait);
    };
    step();
  }
}

/* ---------- Count-up figures ---------- */
const counters = $$('[data-count]');
if (counters.length) {
  const t0 = performance.now();
  const tick = (now) => {
    const p = reduce ? 1 : Math.min(1, (now - t0) / 1600), e = 1 - Math.pow(1 - p, 3);
    counters.forEach((el) => { el.textContent = Math.round(Number(el.dataset.count) * e).toLocaleString('en-US'); });
    if (p < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

/* ---------- Research tabs (crossfade handled in CSS) ---------- */
const tabs = $$('.tab'), panels = $$('.panel');
tabs.forEach((t, i) => t.addEventListener('click', () => { setOn(tabs, (_, j) => j === i); setOn(panels, (_, j) => j === i); panels.forEach((p, j) => p.setAttribute('aria-hidden', String(j !== i))); }));

/* ---------- Gallery: crossfade, autoplay, pause on hover ---------- */
const gallery = $('.gallery');
if (gallery) {
  const imgs = $$('img', gallery), dots = $$('.dots button'), cap = $('.g-cap');
  let cur = 0, hold = false;
  const go = (i) => {
    cur = (i + imgs.length) % imgs.length;
    setOn(imgs, (_, j) => j === cur); setOn(dots, (_, j) => j === cur);
    if (cap) swap(cap, () => { cap.textContent = imgs[cur].alt; });
  };
  dots.forEach((d, i) => d.addEventListener('click', () => go(i)));
  $('.g-prev').addEventListener('click', () => go(cur - 1));
  $('.g-next').addEventListener('click', () => go(cur + 1));
  const box = gallery.parentElement;
  box.addEventListener('mouseenter', () => { hold = true; });
  box.addEventListener('mouseleave', () => { hold = false; });
  if (!reduce) setInterval(() => { if (!hold && !document.hidden) go(cur + 1); }, 5500);
}

/* ---------- Publications: type filter + search, regrouped by year ---------- */
const pubBox = $('#pub-list');
if (pubBox) {
  const chips = $$('[data-kind]'), input = $('#pub-search'), items = $$('.pub', pubBox), groups = $$('.year-group', pubBox);
  const empty = $('#pub-empty'), summary = $('#pub-summary');
  let kind = 'all';
  const apply = () => {
    const q = input.value.trim().toLowerCase();
    const match = (el) => !q || el.textContent.toLowerCase().includes(q) || el.dataset.year.includes(q);
    let shown = 0;
    items.forEach((el) => { const on = (kind === 'all' || el.dataset.k === kind) && match(el); el.hidden = !on; if (on) shown += 1; });
    groups.forEach((g) => { g.hidden = !$$('.pub', g).some((el) => !el.hidden); });
    chips.forEach((ch) => { const k = ch.dataset.kind; ch.querySelector('.n').textContent = items.filter((el) => (k === 'all' || el.dataset.k === k) && match(el)).length; });
    empty.hidden = shown > 0;
    summary.textContent = 'Showing ' + shown + ' of ' + items.length + ' publications.';
  };
  chips.forEach((ch) => ch.addEventListener('click', () => {
    if (ch.dataset.kind === kind) return;
    kind = ch.dataset.kind; setOn(chips, (c) => c === ch); swap(pubBox, apply);
  }));
  input.addEventListener('input', apply);
  $('#pub-clear').addEventListener('click', () => { input.value = ''; kind = 'all'; setOn(chips, (c) => c.dataset.kind === 'all'); apply(); });
  apply();
}

/* ---------- Generic switchers (grants, awards): buttons[data-show] toggle [data-pane] inside one box ---------- */
$$('[data-switch]').forEach((wrap) => {
  const btns = $$('[data-show]', wrap), box = document.getElementById(wrap.dataset.switch), panes = $$('[data-pane]', box);
  btns.forEach((b) => b.addEventListener('click', () => {
    if (b.classList.contains('is-on')) return;
    setOn(btns, (x) => x === b);
    swap(box, () => panes.forEach((p) => { p.hidden = p.dataset.pane !== b.dataset.show; }));
  }));
});

/* ---------- Lightbox for figures ---------- */
const lb = $('.lightbox');
if (lb) {
  const img = $('img', lb);
  const close = () => lb.classList.remove('is-on');
  const cap = $('figcaption', lb);
  $$('[data-lightbox]').forEach((b) => b.addEventListener('click', () => {
    img.src = b.dataset.lightbox; img.alt = b.dataset.alt || '';
    if (cap) cap.textContent = b.dataset.alt || '';
    lb.classList.add('is-on'); $('button', lb).focus();
  }));
  lb.addEventListener('click', (e) => { if (e.target === lb || e.target.closest('button')) close(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
}

/* ---------- Globe: orthographic dot globe with arcs from Conway ---------- */
const canvas = $('#globe');
if (canvas && canvas.getContext) {
  const CITIES = JSON.parse($('#globe-data').textContent);
  const ctx = canvas.getContext('2d');
  const land = [];
  LAND.split(',').forEach((hex, k) => {
    const lat = (89 - 2 * k) * D2R;
    for (let h = 0; h < hex.length; h++) {
      const v = parseInt(hex[h], 16);
      for (let b = 0; b < 4; b++) if (v & (8 >> b)) land.push(Math.sin(lat), Math.cos(lat), (-179 + 2 * (h * 4 + b)) * D2R);
    }
  });
  const L = new Float32Array(land);
  const arc = (a, b) => {
    const v = (c) => [Math.cos(c.lat * D2R) * Math.cos(c.lon * D2R), Math.cos(c.lat * D2R) * Math.sin(c.lon * D2R), Math.sin(c.lat * D2R)];
    const A = v(a), B = v(b), w = Math.acos(Math.max(-1, Math.min(1, A[0] * B[0] + A[1] * B[1] + A[2] * B[2]))), out = [];
    for (let i = 0; i <= 48; i++) {
      const t = i / 48, s = Math.sin(w) || 1, f1 = Math.sin((1 - t) * w) / s, f2 = Math.sin(t * w) / s;
      const x = f1 * A[0] + f2 * B[0], y = f1 * A[1] + f2 * B[1], z = f1 * A[2] + f2 * B[2];
      out.push(Math.asin(z), Math.atan2(y, x), 1 + Math.sin(Math.PI * t) * Math.min(0.28, 0.06 + w * 0.12));
    }
    return out;
  };
  const arcs = CITIES.slice(1).map((c) => arc(CITIES[0], c));
  const g = { lam: -92, phi: 24, target: null, drag: null, idle: 0, focus: 0 };
  let pulse = null;  // { path: arc samples (lat, lon, height), t0 } while a light travels between cities
  const PULSE_MS = 1600;
  let dpr = 1;
  const size = () => { dpr = window.devicePixelRatio || 1; canvas.width = Math.round(canvas.clientWidth * dpr); canvas.height = Math.round(canvas.clientHeight * dpr); };
  size();
  if (window.ResizeObserver) new ResizeObserver(size).observe(canvas); else window.addEventListener('resize', size);
  canvas.addEventListener('pointerdown', (e) => { g.drag = { x: e.clientX, y: e.clientY, lam: g.lam, phi: g.phi }; g.target = null; canvas.style.cursor = 'grabbing'; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', (e) => {
    if (!g.drag) return;
    const R = canvas.clientWidth * 0.43;
    g.lam = g.drag.lam - (e.clientX - g.drag.x) / R / D2R;
    g.phi = Math.max(-70, Math.min(70, g.drag.phi + (e.clientY - g.drag.y) / R / D2R));
  });
  const up = () => { g.drag = null; g.idle = performance.now() + 2500; canvas.style.cursor = 'grab'; };
  canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  const chips = $$('.cities button');
  chips.forEach((b) => b.addEventListener('click', () => {
    const i = Number(b.dataset.city), c = CITIES[i];
    if (!reduce && i !== g.focus) pulse = { path: arc(CITIES[g.focus], c), t0: performance.now() };
    g.focus = i; g.target = { lam: c.lon, phi: Math.max(-45, Math.min(55, c.lat)) }; g.drag = null;
    setOn(chips, (x) => x === b);
    setOn($$('.city-photos'), (x) => x.dataset.for === b.dataset.city);  // photos pinned to this city
  }));
  const start = chips.find((b) => b.classList.contains('is-on'));
  if (start && start.dataset.city !== '0') start.click();
  const draw = (now) => {
    const W = canvas.width, H = canvas.height; if (!W || !H) return;
    const cx = W / 2, cy = H / 2, R = Math.min(W, H) * 0.43, lc = g.lam * D2R, pc = g.phi * D2R, sp = Math.sin(pc), cp = Math.cos(pc);
    const proj = (sl, cl, lon, h) => {
      const dl = lon - lc, cd = Math.cos(dl), cosc = sp * sl + cp * cl * cd;
      return [cx + R * h * cl * Math.sin(dl), cy - R * h * (cp * sl - sp * cl * cd), cosc, cosc > 0 || h * Math.sqrt(Math.max(0, 1 - cosc * cosc)) > 1];
    };
    ctx.clearRect(0, 0, W, H);
    const glow = ctx.createRadialGradient(cx, cy, R * 0.92, cx, cy, R * 1.22);
    glow.addColorStop(0, 'rgba(120,180,255,0.45)'); glow.addColorStop(1, 'rgba(120,180,255,0)');
    ctx.fillStyle = glow; ctx.beginPath(); ctx.arc(cx, cy, R * 1.22, 0, Math.PI * 2); ctx.fill();
    const sea = ctx.createRadialGradient(cx - R * 0.35, cy - R * 0.4, R * 0.1, cx, cy, R);
    sea.addColorStop(0, '#1f3f86'); sea.addColorStop(1, '#060c24');
    ctx.fillStyle = sea; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = 'rgba(170,200,255,0.14)'; ctx.lineWidth = dpr;
    const line = (fn) => { ctx.beginPath(); let pen = false; for (let i = 0; i <= 72; i++) { const [la, lo] = fn(i / 72), p = proj(Math.sin(la), Math.cos(la), lo, 1); if (p[2] > 0) { pen ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); pen = true; } else pen = false; } ctx.stroke(); };
    for (let la = -60; la <= 60; la += 30) line((t) => [la * D2R, (t * 360 - 180) * D2R]);
    for (let lo = -180; lo < 180; lo += 30) line((t) => [(t * 180 - 90) * D2R, lo * D2R]);
    const s = Math.max(1.5 * dpr, R * 0.014);
    ctx.fillStyle = '#9fd6ff';
    for (let i = 0; i < L.length; i += 3) {
      const dl = L[i + 2] - lc, cd = Math.cos(dl), cosc = sp * L[i] + cp * L[i + 1] * cd;
      if (cosc <= 0) continue;
      ctx.globalAlpha = 0.25 + 0.75 * cosc;
      ctx.fillRect(cx + R * L[i + 1] * Math.sin(dl) - s / 2, cy - R * (cp * L[i] - sp * L[i + 1] * cd) - s / 2, s, s);
    }
    ctx.globalAlpha = 1;
    ctx.lineWidth = 1.6 * dpr; ctx.setLineDash([5 * dpr, 6 * dpr]); ctx.lineDashOffset = reduce ? 0 : -now * 0.02 * dpr;
    arcs.forEach((a, j) => {
      ctx.strokeStyle = g.focus === j + 1 ? 'rgba(255,255,255,0.95)' : 'rgba(201,182,255,0.65)';
      ctx.beginPath(); let pen = false;
      for (let i = 0; i < a.length; i += 3) { const p = proj(Math.sin(a[i]), Math.cos(a[i]), a[i + 1], a[i + 2]); if (p[3]) { pen ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]); pen = true; } else pen = false; }
      ctx.stroke();
    });
    ctx.setLineDash([]);
    if (pulse) {
      const u = (now - pulse.t0) / PULSE_MS;
      if (u >= 1) pulse = null;
      else {
        const ease = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        const a = pulse.path, n = a.length / 3 - 1, head = ease * n, tail = Math.max(0, head - n * 0.35);
        const at = (k) => {  // interpolated point at fractional sample k
          const i0 = Math.min(n - 1, Math.floor(k)), f = k - i0, q = i0 * 3;
          const la = a[q] + (a[q + 3] - a[q]) * f, lo = a[q + 1] + (a[q + 4] - a[q + 1]) * f, h = a[q + 2] + (a[q + 5] - a[q + 2]) * f;
          return proj(Math.sin(la), Math.cos(la), lo, h);
        };
        // faint guide along the whole route
        ctx.strokeStyle = 'rgba(255,255,255,0.18)'; ctx.lineWidth = 1.2 * dpr; ctx.beginPath();
        let pen = false;
        for (let k = 0; k <= n; k++) { const q = at(k); if (q[3]) { pen ? ctx.lineTo(q[0], q[1]) : ctx.moveTo(q[0], q[1]); pen = true; } else pen = false; }
        ctx.stroke();
        // fading tail
        ctx.lineCap = 'round';
        const steps = 24;
        for (let s2 = 0; s2 < steps; s2++) {
          const k0 = tail + (head - tail) * s2 / steps, k1 = tail + (head - tail) * (s2 + 1) / steps, p0 = at(k0), p1 = at(k1);
          if (!p0[3] || !p1[3]) continue;
          const w = (s2 + 1) / steps;
          ctx.strokeStyle = 'rgba(214,200,255,' + w * 0.95 + ')'; ctx.lineWidth = (1 + 2.5 * w) * dpr;
          ctx.beginPath(); ctx.moveTo(p0[0], p0[1]); ctx.lineTo(p1[0], p1[1]); ctx.stroke();
        }
        ctx.lineCap = 'butt';
        // glowing head
        const hp = at(head);
        if (hp[3]) {
          const r = 14 * dpr, glowH = ctx.createRadialGradient(hp[0], hp[1], 0, hp[0], hp[1], r);
          glowH.addColorStop(0, 'rgba(255,255,255,1)'); glowH.addColorStop(0.3, 'rgba(214,200,255,0.75)'); glowH.addColorStop(1, 'rgba(214,200,255,0)');
          ctx.fillStyle = glowH; ctx.beginPath(); ctx.arc(hp[0], hp[1], r, 0, Math.PI * 2); ctx.fill();
        }
      }
    }
    CITIES.forEach((c, j) => {
      const la = c.lat * D2R, p = proj(Math.sin(la), Math.cos(la), c.lon * D2R, 1);
      if (p[2] <= 0) return;
      const focus = g.focus === j, home = j === 0;
      if (focus || home) {
        const f = reduce ? 0.5 : ((now / 1600) + j * 0.3) % 1;
        ctx.strokeStyle = 'rgba(255,255,255,' + (1 - f) * 0.8 + ')'; ctx.lineWidth = 1.5 * dpr;
        ctx.beginPath(); ctx.arc(p[0], p[1], (5 + f * 16) * dpr, 0, Math.PI * 2); ctx.stroke();
      }
      ctx.fillStyle = home || focus ? '#ffffff' : '#c9b6ff';
      ctx.beginPath(); ctx.arc(p[0], p[1], (home || focus ? 4.5 : 3) * dpr, 0, Math.PI * 2); ctx.fill();
      if (focus) {
        ctx.font = '600 ' + 14 * dpr + 'px "Public Sans", sans-serif';
        const tw = ctx.measureText(c.label).width, px = Math.min(W - tw - 12 * dpr, Math.max(12 * dpr, p[0] + 12 * dpr)), py = p[1] - 12 * dpr;
        ctx.fillStyle = 'rgba(5,8,22,0.85)'; ctx.fillRect(px - 8 * dpr, py - 17 * dpr, tw + 16 * dpr, 26 * dpr);
        ctx.fillStyle = '#ffffff'; ctx.fillText(c.label, px, py + dpr);
      }
    });
  };
  let last = performance.now(), visible = true;
  if ('IntersectionObserver' in window) new IntersectionObserver((es) => { visible = es[0].isIntersecting; }).observe(canvas);
  const loop = (now) => {
    const dt = Math.min(64, now - last); last = now;
    if (g.target) {
      const dl = ((g.target.lam - g.lam + 540) % 360) - 180, dp = g.target.phi - g.phi, k = reduce ? 1 : 0.08;
      g.lam += dl * k; g.phi += dp * k;
      if (Math.abs(dl) < 0.05 && Math.abs(dp) < 0.05) { g.target = null; g.idle = now + 3500; }
    } else if (!g.drag && now > g.idle && !reduce) g.lam -= 0.006 * dt;
    if (visible && !document.hidden) draw(now);
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
}
})();
