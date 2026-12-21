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
// v3: the hero board, and tile thumbnails inside a block with a pause button, run too.
document.querySelectorAll('.swrap .scene, .belt, .dep, [data-scene-wrap] .thumb .scene').forEach((el) => { if (io) io.observe(el); });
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

