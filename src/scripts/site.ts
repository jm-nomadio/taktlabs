/* Takt Labs site script, ported from reference/site-v2/js/site.js: runs the scenes only
   while visible, scales tile thumbnails, handles the pause button, the theme toggle and
   the audit form. Without scripting every scene shows its finished state. Under
   prefers-reduced-motion nothing moves.
   One change from site-v2: with no stored choice the theme follows the device setting. */

import { MESSAGES } from '../../functions/_lib/messages.ts';

const RM = matchMedia('(prefers-reduced-motion: reduce)');
const DARK = matchMedia('(prefers-color-scheme: dark)');

const io = 'IntersectionObserver' in window
  ? new IntersectionObserver((es) => {
      es.forEach((e) => {
        const el = e.target;
        if (e.isIntersecting) {
          if (!RM.matches && el.classList.contains('scene')) el.setAttribute('data-anim', '');
          el.removeAttribute('data-paused');
        } else el.setAttribute('data-paused', '');
      });
    }, { threshold: 0.12 })
  : null;
// v3: tile thumbnails inside a block with a pause button run too.
document.querySelectorAll('.swrap .scene, [data-scene-wrap] .thumb .scene').forEach((el) => { if (io) io.observe(el); });
RM.addEventListener?.('change', () => {
  if (RM.matches) document.querySelectorAll('.scene[data-anim]').forEach((s) => s.removeAttribute('data-anim'));
});

document.querySelectorAll<HTMLButtonElement>('.pz').forEach((b) => b.addEventListener('click', () => {
  const w = b.closest('[data-scene-wrap]');
  if (!w) return;
  const on = w.toggleAttribute('data-userpause');
  b.setAttribute('aria-pressed', on ? 'true' : 'false');
  b.textContent = on ? 'Play motion' : 'Pause motion';
}));

// v3 hero: the split-flap board (components/scenes/Board.astro). Every 12 seconds it moves up
// a row and, halfway round, the top job turns DONE. Each letter flips through a few others
// on its way, left to right and row by row. It runs only while on screen, not paused, and
// not under reduced motion; otherwise the board stays as the page drew it.
const brd = document.querySelector<HTMLElement>('.brd-rows');
if (brd) runBoard(brd);

function runBoard(el: HTMLElement) {
  const DRUM = ' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:-';
  const jobs = (el.dataset.jobs ?? '').split('|');
  const wrap = el.closest('[data-scene-wrap]');
  const rowEls = [...el.querySelectorAll<HTMLElement>('.brd-row')];
  // Same text as Board.astro's line().
  const line = (i: number, status: string) => {
    const mins = 9 * 60 + i * 15;
    const hh = String(Math.floor(mins / 60) % 24).padStart(2, '0');
    const mm = String(mins % 60).padStart(2, '0');
    return `${hh}:${mm} ${jobs[i % jobs.length].padEnd(11)} ${status.padEnd(7)}`;
  };
  const lines = (k: number, done: boolean) => rowEls.map((_, r) => line(k + r, r === 0 ? (done ? 'DONE' : 'NOW') : 'ON TIME'));
  type Cell = { el: HTMLElement; cur: string; q: string[]; wait: number; f: number; parts: HTMLElement[] | null; st: boolean };
  const cells: Cell[][] = rowEls.map((r) => [...r.querySelectorAll<HTMLElement>('.fl')].map((c) => (
    { el: c, cur: c.textContent || ' ', q: [], wait: 0, f: 0, parts: null, st: c.classList.contains('st') })));
  const paint = (c: Cell, prev: string, next: string, flip: boolean) => {
    if (!c.parts) {
      c.el.innerHTML = '<i class="t"><b></b></i><i class="b"><b></b></i><i class="ft"><b></b></i><i class="fb"><b></b></i>';
      c.parts = [...c.el.querySelectorAll<HTMLElement>('b')];
    }
    const [t, b, ft, fb] = c.parts;
    t.textContent = next; b.textContent = prev; ft.textContent = flip ? prev : next; fb.textContent = next;
    c.el.classList.remove('f0', 'f1');
    if (flip) { c.f ^= 1; c.el.classList.add(c.f ? 'f1' : 'f0'); }
    if (c.st) c.el.classList.toggle('sp', next === ' ');
  };
  const aim = (target: string[]) => target.forEach((text, r) => text.split('').forEach((ch, col) => {
    const c = cells[r][col];
    if (!c) return;
    const end = c.q.length ? c.q[c.q.length - 1] : c.cur;
    if (end === ch) return;
    const a = DRUM.indexOf(end), b = DRUM.indexOf(ch);
    if (b < 0) { c.q = [ch]; c.wait = col + r * 3; return; }
    const dist = (b - (a < 0 ? 0 : a) + DRUM.length) % DRUM.length || DRUM.length;
    const steps = Math.min(dist, 4 + ((r + col) % 3));
    c.q = Array.from({ length: steps }, (_, s) => DRUM[(b - (steps - 1 - s) + DRUM.length) % DRUM.length]);
    c.wait = col + r * 3;
  }));
  const settle = () => cells.flat().forEach((c) => {
    if (!c.q.length) return;
    const end = c.q[c.q.length - 1];
    c.q = []; c.wait = 0;
    paint(c, end, end, false); c.cur = end;
  });
  const STEP = 70, BEAT = 12000;
  let k = 0, t = 0, seen = false, timer = 0;
  const tick = () => {
    const before = t % BEAT;
    t += STEP;
    const now = t % BEAT;
    if (before < 1100 && now >= 1100) aim(lines(++k, false));
    if (before < 7600 && now >= 7600) aim(lines(k, true));
    for (const c of cells.flat()) {
      if (!c.q.length) continue;
      if (c.wait > 0) { c.wait--; continue; }
      const next = c.q.shift() as string;
      paint(c, c.cur, next, true);
      c.cur = next;
    }
  };
  const sync = () => {
    const go = seen && !RM.matches && !wrap?.hasAttribute('data-userpause');
    if (go && !timer) timer = window.setInterval(tick, STEP);
    if (!go && timer) { clearInterval(timer); timer = 0; }
    if (RM.matches) settle();
  };
  if ('IntersectionObserver' in window) {
    new IntersectionObserver((es) => { seen = es[es.length - 1].isIntersecting; sync(); }, { threshold: 0.2 }).observe(el);
  }
  RM.addEventListener?.('change', sync);
  wrap?.querySelector('.pz')?.addEventListener('click', sync);
}

// Theme: data-theme holds a stored choice; without one the device setting applies.
const root = document.documentElement;
const isDark = () => (root.getAttribute('data-theme') ?? (DARK.matches ? 'dark' : 'light')) === 'dark';
const toggles = document.querySelectorAll<HTMLButtonElement>('.tt');
const label = () => toggles.forEach((btn) => btn.setAttribute('aria-label', isDark() ? 'Switch to light mode' : 'Switch to dark mode'));
toggles.forEach((btn) => btn.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  root.setAttribute('data-theme', next);
  try { localStorage.setItem('takt-theme', next); } catch { /* storage blocked: choice lasts this page */ }
  label();
}));
DARK.addEventListener?.('change', label);
label();

const fit = () => document.querySelectorAll<HTMLElement>('.thumb').forEach((t) => {
  const w = t.clientWidth, narrow = innerWidth < 620;
  const sw = narrow ? 420 : (w < 460 ? 440 : (w < 720 ? 700 : 1000)), s = w / sw;
  t.style.setProperty('--sw', sw + 'px');
  t.style.setProperty('--s', s.toFixed(4));
  const sc = t.querySelector<HTMLElement>('.scene');
  if (!sc) return;
  const h = sc.offsetHeight * s;
  if (narrow) { t.style.height = '208px'; t.style.aspectRatio = 'auto'; t.style.setProperty('--ty', '0px'); }
  else { t.style.height = ''; t.style.aspectRatio = ''; t.style.setProperty('--ty', Math.max(0, (t.clientHeight - h) / 2).toFixed(1) + 'px'); }
});
fit();
addEventListener('resize', fit);
if ('ResizeObserver' in window) document.querySelectorAll('.thumb').forEach((t) => new ResizeObserver(fit).observe(t));

// The audit form posts to /api/audit (functions/api/audit.ts). Without JavaScript the
// browser posts it and comes back to #sent or #failed; with it, the answer shows in place.
const f = document.getElementById('audit-form') as HTMLFormElement | null;
if (f) {
  const msg = document.getElementById('audit-msg');
  f.noValidate = true; // the script shows its own message instead of the browser's
  let busy = false;
  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    if (!msg || busy) return;
    msg.hidden = false;
    if (!f.checkValidity()) {
      const bad = f.querySelector<HTMLElement>(':invalid');
      msg.textContent = MESSAGES.invalid;
      bad?.focus();
      return;
    }
    busy = true;
    try {
      const res = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { accept: 'application/json' } });
      const data = (await res.json()) as { ok?: boolean; message?: string };
      msg.textContent = data.message || (data.ok ? MESSAGES.sent : MESSAGES.unavailable);
      if (data.ok) f.reset();
    } catch {
      msg.textContent = MESSAGES.unavailable;
    } finally {
      busy = false;
    }
  });
}

